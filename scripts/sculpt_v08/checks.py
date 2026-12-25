"""Conferências da V8 sobre as malhas (rodam dentro do Blender); o validador e as sabotagens usam as mesmas.

Cada conferência devolve (linhas, pendências). `scene` é {objeto: (vértices, faces)}.
"""
import ast
import hashlib
import json
import math
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from details import ROOT
import body
import hands_check
import interfaces
import measures
import pieces

V72 = ROOT/'blender/blockout/mascote_sculpt_v07_2.blend'
CANON = ROOT/'blender/blockout/mascote_sculpt_v08.blend'
CONTRACT = ROOT/'engineering/interfaces/body_interfaces_v1_0_0.json'
CONTRACT_BLOB = 'd04186fa6eaad68ef55260943d839ef75dcd8e17'     # o congelado na main 5f73cc4
SHIRT, SHORTS = interfaces.SHIRT, interfaces.SHORTS
CHANGED = [SHIRT, 'Braço D', 'Braço E', 'Perna D', 'Perna E']
NEW = ['Mão D', 'Mão E']


def borrow(path, wanted, extra):
    """Definições escolhidas de outro validador, sem executá-lo."""
    keep = [n for n in ast.parse(path.read_text(encoding='utf-8')).body if getattr(n, 'name', None) in wanted]
    space = {'__file__': str(path), **extra}
    exec(compile(ast.Module(keep, []), str(path), 'exec'), space)
    return space


V = borrow(ROOT/'scripts/sculpt_v04/validate.py', {'matrix', 'props', 'fingerprint', 'inside', 'islands', 'volume', 'edge_stats'},
           {'bpy': bpy, 'hashlib': hashlib, 'math': math, 'Vector': Vector})


def load(path):
    bpy.ops.wm.open_mainfile(filepath=str(path))
    graph, scene = bpy.context.evaluated_depsgraph_get(), {}
    for o in bpy.data.objects:
        if o.type == 'MESH':
            mesh = o.evaluated_get(graph).to_mesh()
            scene[o.name] = [o.matrix_world @ v.co for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]
    look = {o.name: ([m and m.name for m in o.data.materials], [c.name for c in o.users_collection], len(o.modifiers))
            for o in bpy.data.objects if o.type == 'MESH'}
    return scene, V['fingerprint'](), look


def tree(mesh):
    return BVHTree.FromPolygons(*mesh)


def git_blob(path):
    data = Path(path).read_bytes()
    return hashlib.sha1(b'blob %d\0' % len(data)+data).hexdigest()


class Result:
    def __init__(self):
        self.rows, self.bad = [], []

    def check(self, ok, row, message):
        self.rows.append((*row, ok))
        if not ok:
            self.bad.append(message)


def protected(fp_old, fp_new, contract=CONTRACT):
    r = Result()
    changed = sorted(n for n in fp_old if n in fp_new and fp_old[n] != fp_new[n])
    gone, new = sorted(set(fp_old)-set(fp_new)), sorted(set(fp_new)-set(fp_old))
    same = sorted(n for n in fp_old if fp_old[n] == fp_new.get(n))
    r.check(not set(changed)-set(CHANGED), ('objetos alterados em relação à V7.2', ', '.join(changed)),
            f'objeto protegido mudou: {sorted(set(changed)-set(CHANGED))}')
    r.check(not gone and new == sorted(NEW), ('objetos novos', ', '.join(new) or 'nenhum'), f'objetos ausentes {gone} ou novos {new}')
    r.check(len(same) > 10, ('objetos idênticos à V7.2 (SHA-256)', f'{len(same)}: '+', '.join(same)), 'quase nada ficou idêntico')
    limits = json.loads((ROOT/'engineering/specifications/modeling_constraints.json').read_text(encoding='utf-8'))
    for item in limits['protected_files']:
        ok = git_blob(ROOT/item['path']) == item['git_blob']
        r.check(ok, (item['path'], 'hash do git igual ao aprovado'), f'{item["path"]} mudou')
    ok = git_blob(contract) == CONTRACT_BLOB and json.loads(Path(contract).read_text(encoding='utf-8'))['status'] == 'frozen'
    r.check(ok, ('body_interfaces.json', 'congelado e igual ao da main'), 'contrato de interfaces mudou')
    return r


def contract(scene, path=CONTRACT):
    """As interfaces medidas de novo na V8 contra o contrato congelado."""
    r = Result()
    doc = json.loads(Path(path).read_text(encoding='utf-8'))
    flat = {n: ([tuple(v) for v in vs], fs) for n, (vs, fs) in scene.items() if not n.startswith('Escudo')}
    now = {i['interface_id']: i for i in interfaces.measure(flat)}
    for item in doc['interfaces']:
        got = now.get(item['interface_id'])
        if 'source_geometry_file' in item or got is None:          # as de revisão são do validador da V7.2
            continue
        move = math.dist(item['position_mm'], got['position_mm'])
        turn = math.degrees(math.acos(max(-1, min(1, sum(a*b for a, b in zip(item['normal_vector'], got['normal_vector']))))))
        size = max(abs(item['nominal_dimensions_mm'][k]-got['nominal_dimensions_mm'][k]) for k in ('width_u', 'width_v'))
        r.check(move <= .1 and turn <= .5 and size <= .1, (item['interface_id'], f'{move:.3f}', f'{turn:.2f}', f'{size:.3f}'),
                f'interface {item["interface_id"]}: posição {move:.2f} mm, normal {turn:.1f}°, seção {size:.2f} mm')
    return r


def hands(scene, cat, joined=True):
    r = Result()
    if not set(NEW) <= set(scene):
        r.check(False, ('mãos como peças próprias', 'ausentes'), 'mãos ausentes')
        return r
    rows, bad = hands_check.measure(*scene['Mão D'], cat.p('R-HAND'))
    r.rows += rows
    r.bad += bad
    if joined:
        for side in 'DE':
            open_edges, parts = hands_check.union_closed(scene[f'Braço {side}'], scene[f'Mão {side}'])
            r.check(open_edges == 0 and parts == 1, (f'união Braço {side} + Mão {side}', f'{open_edges} arestas abertas, {parts} sólido(s)',
                    'fechada, 1 sólido'), f'união da mão {side}: {open_edges} arestas abertas, {parts} sólidos')
    return r


def topology(scene, names):
    r = Result()
    for n in names:
        if n not in scene:
            r.check(False, (n, '—', '—', '—', '—', '—', '—', '—'), f'objeto ausente: {n}')
            continue
        verts, faces = scene[n]
        holes, multi, flat, parts, genus = V['edge_stats'](verts, faces)
        vol = V['volume'](verts, faces)
        r.check(not (holes or multi or flat or genus) and parts == 1 and vol > 0,
                (n, len(verts), parts, holes, multi, flat, f'{genus:g}', f'{vol:.0f}'),
                f'topologia de {n}: bordas {holes}, 3+ faces {multi}, degeneradas {flat}, sólidos {parts}, túneis {genus}, volume {vol:.0f}')
    return r


def symmetry(scene):
    r = Result()
    for n, limit in (('Braço', .06), ('Mão', .06), ('Perna', .06)):
        if {f'{n} D', f'{n} E'} <= set(scene):
            other = tree(scene[f'{n} E'])
            d = max(other.find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in scene[f'{n} D'][0][::5])
            r.check(d < limit, (n, f'{d:.3f}'), f'assimetria em {n}: {d:.2f} mm')
    shirt = tree(scene[SHIRT])
    d = max(shirt.find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in scene[SHIRT][0][::7])
    r.check(d < .2, ('Camisa', f'{d:.3f}'), f'assimetria na camisa: {d:.2f} mm')
    return r


def ripple(scene):
    """Listras: ondulação periódica no braço e na perna."""
    r = Result()
    for name, rows, z0, z1 in (('Braço D', pieces.ARM, 103, 124), ('Perna D', body.LEG, 54, 66)):
        share, count = measures.stripes(*scene[name], pieces.axis(rows), z0, z1)
        r.check(share <= measures.RIPPLE_SHARE and count > 60, (name, count, f'{100*share:.1f} %', f'≤ {100*measures.RIPPLE_SHARE:.0f} %'),
                f'listra em {name}: {100*share:.1f} % das janelas com ondulação periódica')
    return r


PIECES = (('Mão D', 'hand', None, []), ('Braço D', 'arm', pieces.ARM, ['right_arm']),
          ('Perna D', 'leg', body.LEG, ['right_sock_top', 'right_shorts_hem']),
          (SHIRT, 'shirt', pieces.ARM, ['shirt_hem', 'neck', 'right_arm', 'left_arm']))


def reliefs(scene, cat):
    """Altura/fundura e largura a meia altura de cada curva, medidas na malha."""
    out = []
    for name, piece, rows, names in PIECES:
        if list(cat.operations(piece, True)):
            out += measures.reliefs(cat, piece, *scene[name], rows and pieces.axis(rows), names)
    return out


def judge_reliefs(measured, cat):
    """Por detalhe: mediana das curvas medidas ≥ 0,5 mm de relevo e ≥ 0,8 mm de largura; veias de 0,6–0,9 × 1,0–1,4."""
    r = Result()
    low = cat.doc['print_limits']
    keys = list(dict.fromkeys(row[0] for row in measured))
    for key in keys:
        own = [row for row in measured if row[0] == key and row[4] is not None]
        total = sum(row[0] == key for row in measured)
        if not own:
            r.check(False, (key, f'0/{total}', '—', '—', '—', '—'), f'{key}: nenhuma curva medida')
            continue
        median = lambda v: sorted(v)[len(v)//2]
        depth, width = median([row[4] for row in own]), median([row[6] for row in own])
        need_d, need_w = (.55, .9) if key == 'B1' else (low['relief_mm']-.05, low['width_mm']-.05)
        r.check(depth >= need_d and width >= need_w,
                (key, f'{len(own)}/{total}', f'{min(row[3] for row in own):g}–{max(row[3] for row in own):g}', f'{depth:.2f}',
                 f'{median([row[5] for row in own]):g}', f'{width:.2f}'),
                f'{key}: relevo medido {depth:.2f} mm, largura {width:.2f} mm')
    return r


def fin(scene, cat):
    r = Result()
    if not cat.t('B4'):
        return r
    base, edge, stick = measures.fin(cat, *scene['Braço D'])
    low = cat.doc['print_limits']
    r.check(base >= low['fin_base_mm'], ('espessura na base', f'{base:.2f}', f'≥ {low["fin_base_mm"]:g}'), f'nadadeira: base {base:.2f} mm')
    r.check(edge >= low['fin_edge_mm'], ('espessura perto da borda', f'{edge:.2f}', f'≥ {low["fin_edge_mm"]:g}'), f'nadadeira: borda {edge:.2f} mm')
    r.check(stick >= 2.0, ('saliência além do braço', f'{stick:.2f}', '≥ 2 (marcante)'), f'nadadeira: só {stick:.2f} mm para fora')
    p = cat.p('B4')
    center, angle = pieces.axis(pieces.ARM), math.radians(p['angle_deg'])
    cloth = [tree(scene[SHIRT]), tree(scene[SHORTS])]
    near = 99.0
    for v in scene['Braço D'][0]:
        if not p['base_z'][0]-2 <= v.z <= p['tip']['z']+1:
            continue
        cx, cy = center(v.z)
        turn = math.atan2(v.y-cy, v.x-cx)-angle
        if abs(math.atan2(math.sin(turn), math.cos(turn))) < math.radians(25):
            near = min(near, *(t.find_nearest(v)[3] for t in cloth))
    r.check(near >= .8, ('folga até a camisa e o short', f'{near:.2f}', '≥ 0,8'), f'nadadeira encosta na roupa: {near:.2f} mm')
    return r


def clearance(scene):
    """Encaixes que têm de continuar e peças que não podem se tocar."""
    r = Result()
    trees = {n: tree(scene[n]) for n in scene}

    def outside(t, p):
        if V['inside'](t, p):
            return False
        at, normal, _, _ = t.find_nearest(p)
        return (p-at).dot(normal) > 0

    apart = [(f'{a} {s}', b) for s in 'DE' for a in ('Braço', 'Mão') for b in (SHORTS, f'Perna {s}')]+[('Perna D', 'Perna E'), ('Mão D', SHIRT), ('Mão E', SHIRT)]
    wrong = [f'{a} × {b}' for a, b in apart if trees[a].overlap(trees[b])]
    r.check(not wrong, (f'{len(apart)} pares que não podem se tocar', ', '.join(wrong) or 'todos separados'), f'interseção proibida: {wrong}')
    fits = [(f'{a} {s}', b) for s in 'DE' for a, b in (('Braço', SHIRT), ('Perna', SHORTS), ('Perna', f'Meião {s}'), ('Mão', f'Braço {s}'))]
    loose = [f'{a} × {b}' for a, b in fits if not trees[a].overlap(trees[b])]
    r.check(not loose, (f'{len(fits)} encaixes', 'soltos: '+', '.join(loose) if loose else 'todos sobrepostos'), f'encaixe solto: {loose}')
    covered = [('perna dentro do short acima de Z 69,5', 'Perna', SHORTS, lambda v: v.z > 69.5),
               ('perna dentro do meião abaixo de Z 51', 'Perna', 'Meião', lambda v: 27 < v.z < 51),
               ('braço dentro da manga acima de Z 133', 'Braço', SHIRT, lambda v: v.z > 133)]
    for text, a, b, where in covered:
        count = sum(outside(trees[b if b in trees else f'{b} {s}'], v) for s in 'DE' for v in scene[f'{a} {s}'][0][::7] if where(v))
        r.check(count == 0, (text, f'{count} pontos para fora'), f'{text}: {count} pontos para fora')
    return r


def deviation(old, new):
    """Quanto cada peça saiu da superfície da V7.2 (e a V7.2 dela): máximo e percentil 95, mm."""
    out = []
    groups = [('Braço e mão D', ['Braço D'], ['Braço D', 'Mão D']), ('Perna D', ['Perna D'], ['Perna D']), ('Camisa', [SHIRT], [SHIRT])]
    for name, a, b in groups:
        then = [tree(old[n]) for n in a]
        ds = sorted(min(t.find_nearest(v)[3] for t in then) for n in b for v in new[n][0][::3])
        out.append((name, ds[int(.95*(len(ds)-1))], ds[-1]))
    return out
