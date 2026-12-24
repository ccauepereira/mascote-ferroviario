"""Mede a V7 contra a V6, as referências e o contrato; escreve reports/sculpt_v07_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07/validate.py

V07_IN troca o BLEND, V07_CONTRACT o contrato e V07_REPORT o destino (usados nas sabotagens).
Sai com erro se houver pendência. Aprovação técnica não é aprovação visual.
"""
import json
import math
import os
import pickle
import subprocess
import sys
import tempfile
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import interfaces  # noqa: E402
import measure as M  # noqa: E402
import validate_interfaces  # noqa: E402
from protected_blend import CONSTRAINTS, git_blob  # noqa: E402

V6 = ROOT/'blender/blockout/mascote_sculpt_v06.blend'
CANON = ROOT/interfaces.BLEND
V7 = Path(os.environ.get('V07_IN', CANON)).resolve()
CONTRACT = Path(os.environ.get('V07_CONTRACT', ROOT/interfaces.CONTRACT)).resolve()
REPORT = Path(os.environ.get('V07_REPORT', ROOT/'reports/sculpt_v07_validation.md'))
HEAD, SHIRT, SHORTS, BASE, TAIL = interfaces.HEAD, interfaces.SHIRT, interfaces.SHORTS, 'Escudo base', 'Cauda'
PAIRED = ('Braço', 'Perna', 'Meião', 'Chuteira')
CHANGED = [SHIRT, SHORTS, TAIL, *(f'{n} {s}' for n in PAIRED for s in 'DE')]
MERGED = {'Punho fechado D': 'Braço D', 'Punho fechado E': 'Braço E'}
# Faixas de modeling_constraints.json que continuam valendo. As duas da cauda descrevem o gancho lateral da
# V2; o próprio arquivo manda revê-las, e aqui a cauda é conferida pela REF-003 (tabela de marcos).
OLD_TAIL = {'Cauda, Z da ponta', 'Cauda, Z do arco inferior'}
limits_file = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))
LIMITS = {i['metric']: (i['min'], i['max']) for i in limits_file['limits'] if i['metric'] not in OLD_TAIL}
bad = []


def check(ok, text):
    if not ok:
        bad.append(text)
    return 'Sim' if ok else '**Não**'


def borrow(path, wanted, extra):
    """Definições escolhidas de outro validador, sem executá-lo."""
    import ast
    keep = [n for n in ast.parse(path.read_text(encoding='utf-8')).body if getattr(n, 'name', None) in wanted]
    space = {'__file__': str(path), **extra}
    exec(compile(ast.Module(keep, []), str(path), 'exec'), space)
    return space


V = borrow(ROOT/'scripts/sculpt_v04/validate.py', {'matrix', 'props', 'fingerprint', 'inside', 'islands', 'volume', 'edge_stats'},
           {'bpy': bpy, 'hashlib': __import__('hashlib'), 'math': math, 'Vector': Vector})


def load(path):
    bpy.ops.wm.open_mainfile(filepath=str(path))
    graph, out = bpy.context.evaluated_depsgraph_get(), {}
    for o in bpy.data.objects:
        if o.type == 'MESH':
            mesh = o.evaluated_get(graph).to_mesh()
            out[o.name] = [o.matrix_world @ v.co for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]
    look = {o.name: ([m and m.name for m in o.data.materials], [c.name for c in o.users_collection], len(o.modifiers))
            for o in bpy.data.objects if o.type == 'MESH'}
    return out, V['fingerprint'](), look


m6, fp6, look6 = load(V6)
m7, fp7, look7 = load(V7)
BASE = next(n for n in m6 if n.startswith('Escudo'))
trees = {n: BVHTree.FromPolygons(*m7[n]) for n in m7}
work = Path(tempfile.mkdtemp(prefix='v07_'))
for name, scene in (('v6', m6), ('v7', m7)):
    plain = {n: ([tuple(v) for v in vs], fs) for n, (vs, fs) in scene.items() if n != BASE}
    (work/f'{name}.pkl').write_bytes(pickle.dumps(plain))
    if name == 'v7':
        flat7 = plain
runner = subprocess.Popen(['python3', str(HERE/'compare.py'), str(work/'v6.pkl'), str(work/'v7.pkl'), str(work/'c.json')])


def gap(a, b, where=lambda v: True, step=1):
    """Menor distância vértice–superfície nos dois sentidos; zero se uma peça entra na outra."""
    if a not in m7 or b not in m7:
        return 0.0
    if trees[a].overlap(trees[b]) and where(None):
        return 0.0
    ds = [trees[y].find_nearest(v)[3] for x, y in ((a, b), (b, a)) for v in m7[x][0][::step] if where(v)]
    return min(ds, default=99.0)


def outside(tree, p):
    """Fora da peça pelo raio e também pelo lado da face mais próxima: o raio sozinho erra ao raspar uma aresta."""
    if V['inside'](tree, p):
        return False
    at, normal, _, _ = tree.find_nearest(p)
    return (p-at).dot(normal) > 0


def dims(scene):
    size = lambda names, i: (lambda vs: max(vs)-min(vs))([v[i] for n in names if n in scene for v in scene[n][0]])
    head, tail = scene[HEAD][0], scene[TAIL][0]
    upper = [v for v in head if v.z > 163]
    arms = [n for n in scene if n.startswith(('Braço', 'Punho'))]
    skull = [v for v in head if abs(v.x) > 5.5 or v.z < 170]
    row = [v.x for v in scene[SHIRT][0] if abs(v.z-143) < .35]
    return {
        'Altura total': size(scene, 2), 'Base': size([BASE], 2), 'Personagem': size([n for n in scene if n != BASE], 2),
        'Cabeça, altura queixo–crista': max(v.z for v in head)-min(v.z for v in head if v.y > 12),
        'Cabeça, largura acima de Z 163': max(v.x for v in upper)-min(v.x for v in upper),
        'Cabeça, profundidade do focinho à nuca sem a nadadeira': max(v.y for v in head)-min(v.y for v in skull),
        'Ombros com mangas': size([SHIRT], 0), 'Deltoides em Z 143': max(row)-min(row), 'Braços com punhos': size(arms, 0),
        'Focinho, Y máximo': max(v.y for v in head), 'Cauda, Z da ponta': max(v.z for v in tail if v.y < min(w.y for w in tail)+13),
        'Cauda, Z do arco inferior': min(v.z for v in tail), 'Cauda, Y posterior': min(v.y for v in tail),
        'Chuteira, extensão em X': size(['Chuteira D'], 0), 'Chuteira, extensão em Y': size(['Chuteira D'], 1)}


d6, d7 = dims(m6), dims(m7)
legs = [f'{n} {s}' for n in ('Perna', 'Meião', 'Chuteira') for s in 'DE']
low = lambda v: v is None or v.z < 99
d7['Folga cauda–membro inferior'] = min(gap(TAIL, n, step=2) for n in legs)
d7['Folga mãos–shorts'] = min(gap(f'Braço {s}', SHORTS, low, 2) for s in 'DE')
free = {'Cauda–base': gap(TAIL, BASE), 'Coxa–coxa': gap('Perna D', 'Perna E', step=3),
        'Queixo–camisa': min(trees[SHIRT].find_nearest(v)[3] for v in m7[HEAD][0] if v.y > 13 and v.z < 156)}
out = ['# Validação da V7 (contorno do corpo e interfaces)', '',
       f'Medições em mm, com `{V7.name}` salvo e reaberto em Blender {bpy.app.version_string}; a V6 foi medida na mesma execução. '
       '**Aprovação técnica não significa aprovação visual.**', '',
       '## Dimensões', '', '| Grandeza | V6 | V7 | Diferença | Faixa | Resultado |', '| --- | ---: | ---: | ---: | --- | --- |']
for k, v in d7.items():
    lim, old = LIMITS.get(k), d6.get(k)
    ok = lim is None or lim[0] <= v <= lim[1]
    if not ok:
        bad.append(f'{k}: {v:.2f}')
    band = '—' if lim is None else f'≥ {lim[0]:g}' if lim[1] == 99 else f'{lim[0]:g}–{lim[1]:g}'
    out.append(f'| {k} | {"—" if old is None else f"{old:.2f}"} | {v:.2f} | {"—" if old is None else f"{v-old:+.2f}"} | {band} | '
               f'{"—" if lim is None else "Dentro" if ok else "**Revisar**"} |')
if set(LIMITS)-set(d7):
    bad.append(f'limites sem medida: {sorted(set(LIMITS)-set(d7))}')
out += ['', 'As faixas antigas da ponta (66–73) e do arco (28–39) da cauda não se aplicam: descrevem o gancho lateral da V2 e '
        '`modeling_constraints.json` manda revê-las antes de refazer a cauda. A conferência usa a REF-003, abaixo.', '',
        '| Folga | V7 (mm) | Mínimo | Resultado |', '| --- | ---: | ---: | --- |']
for (k, v), least in zip(free.items(), (20, 5, .5)):
    out.append(f'| {k} | {v:.2f} | {least} | {check(v >= least, f"folga {k}: {v:.2f}")} |')

# ------------------------------------------------------------ cabeça e demais protegidos
same = sorted(n for n in fp6 if fp6[n] == fp7.get(n))
changed = sorted(n for n in fp6 if n in fp7 and fp6[n] != fp7[n])
gone, new = sorted(set(fp6)-set(fp7)), sorted(set(fp7)-set(fp6))
if changed != sorted(CHANGED) or gone != sorted(MERGED) or new:
    bad.append(f'objetos alterados fora do previsto: {sorted(set(changed) ^ set(CHANGED))}, ausentes {gone}, novos {new}')
face = [n for n in same if n == HEAD or n.startswith(('Olho', 'Gengiva', 'Dentes', 'Língua'))]
out += ['', '## Preservação da cabeça e dos demais objetos protegidos', '',
        'Cada objeto é comparado por SHA-256 de transformação, coordenadas de todos os vértices, faces, materiais, modificadores e, '
        'em câmeras e luzes, propriedades.', '', '| Objeto protegido | Vértices | Faces | Idêntico à V6 |', '| --- | ---: | ---: | --- |']
for n in [HEAD, 'Olho D', 'Olho E', 'Gengiva superior', 'Gengiva inferior', 'Dentes superiores', 'Dentes inferiores', 'Língua', BASE]:
    out.append(f'| {n} | {len(m6[n][0])} | {len(m6[n][1])} | {check(n in same, f"objeto protegido mudou: {n}")} |')
others = [n for n in same if n not in face and n != BASE]
out += ['', f'- Também idênticos: {", ".join(others)}.', f'- Alterados, todos do corpo: {", ".join(changed)}.',
        '- Absorvidos: '+'; '.join(f'{a} → {b}' for a, b in MERGED.items())+'. A mão passou a fazer parte da malha do braço (F-013). Nenhum outro nome mudou.',
        f'- Materiais e coleções dos objetos alterados iguais aos da V6: '
        f'{check(all(look6[n][:2] == look7[n][:2] for n in changed if n in look7), "material ou coleção mudou")}.']
pose = [M.Scene({HEAD: m[HEAD], SHIRT: m[SHIRT]}) for m in (m6, m7)]
neck = [min(M.visible_neck(p, s, SHIRT) for s in (1, -1)) for p in pose]
jaw = [M.jaw_neck_angle(p)[0] for p in pose]
out += [f'- Olhos, supercílios, boca, focinho e inclinação de 8° (PC-002 e PC-003) não mudam, porque malha e transformação são as mesmas. '
        'Só duas medidas de expressão dependem da camisa, e foram refeitas:',
        f'  - pescoço visível de lado: {neck[0]:.1f} → {neck[1]:.1f} mm: {check(abs(neck[1]-neck[0]) < 1, f"pescoço visível {neck[1]:.1f}")};',
        f'  - ângulo entre mandíbula e pescoço: {jaw[0]:.1f}° → {jaw[1]:.1f}°: {check(abs(jaw[1]-jaw[0]) < 5, f"ângulo da mandíbula {jaw[1]:.1f}")}.']
for item in limits_file['protected_files']:
    out.append(f'- `{item["path"]}` igual ao aprovado (hash do git): {check(git_blob(ROOT/item["path"]) == item["git_blob"], item["path"]+" mudou")}.')

# ------------------------------------------------------------ topologia
out += ['', '## Topologia', '', '| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis ou pinças | '
        'Volume (mm³) | Parede mínima (mm) |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
for n in CHANGED:
    if n not in m7:
        bad.append(f'objeto ausente: {n}')
        continue
    verts, faces = m7[n]
    holes, multi, flat, k, genus = V['edge_stats'](verts, faces)
    vol, tree, wall = V['volume'](verts, faces), trees[n], 99.0
    if holes or multi or flat or genus or k != 1 or vol <= 0:
        bad.append(f'topologia de {n}: {(holes, multi, flat, k, genus, round(vol))}')
    for f in faces[::5]:
        a, b, c = verts[f[0]], verts[f[1]], verts[f[2]]
        nn = (b-a).cross(c-a)
        if nn.length:
            nn.normalize()
            at, back, _, d = tree.ray_cast(sum((verts[i] for i in f), Vector())/len(f)-nn*.02, -nn)
            if at is not None and back.dot(nn) < -.8:
                wall = min(wall, d+.02)
    out.append(f'| {n} | {len(verts)} | {k} | {holes} | {multi} | {flat} | {genus:g} | {vol:.0f} | {wall:.2f} |')
out += ['', 'As normais apontam para fora (volume positivo). A parede é medida entre faces opostas; as peças são sólidas, então o menor valor '
        'aparece em bordas e pontas. Paredes ocas, divisão e encaixes ficam para o G3.']

# ------------------------------------------------------------ simetria, encaixe das roupas e apoio
out += ['', '## Simetria, roupas e apoio', '']
for n in PAIRED:
    if {f'{n} D', f'{n} E'} <= set(m7):
        d = max(trees[f'{n} E'].find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in m7[f'{n} D'][0][::3])
        out.append(f'- {n}: desvio ao espelho {d:.3f} mm: {check(d < .05, f"assimetria em {n}: {d:.2f}")}.')
for n in (SHIRT, SHORTS, TAIL):
    d = max(trees[n].find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in m7[n][0][::5])
    out.append(f'- {n}: desvio ao espelho {d:.3f} mm: {check(d < .15, f"assimetria em {n}: {d:.2f}")}.')
covered = [('perna dentro do short acima de Z 69,5', 'Perna', SHORTS, lambda v: v.z > 69.5),
           ('perna dentro do meião abaixo de Z 51', 'Perna', 'Meião', lambda v: 27 < v.z < 51),
           ('meião dentro da chuteira abaixo de Z 24,8', 'Meião', 'Chuteira', lambda v: v.z < 24.8),
           ('braço dentro da manga acima de Z 133', 'Braço', SHIRT, lambda v: v.z > 133)]
for text, a, b, where in covered:
    count = sum(outside(trees[b if b in trees else f'{b} {s}'], v) for s in 'DE' if f'{a} {s}' in m7 for v in m7[f'{a} {s}'][0][::4] if where(v))
    out.append(f'- {text}: {count} pontos para fora: {check(count == 0, text+f": {count} pontos para fora")}.')
top = max(v.z for v in m7[BASE][0])
for s in 'DE':
    sole = [v for v in m7[f'Chuteira {s}'][0] if v.z < 12.02]
    on = sum(trees[BASE].ray_cast(Vector((v.x, v.y, 30)), Vector((0, 0, -1)))[0] is not None for v in sole)
    out.append(f'- Sola {s}: Z {min(v.z for v in m7[f"Chuteira {s}"][0]):.3f}, plana e sem travas (UD-008), {on}/{len(sole)} pontos sobre a base: '
               f'{check(len(sole) > 800 and on == len(sole) and abs(min(v.z for v in sole)-12) < .01, f"apoio da sola {s}")}.')

out += ['', '| Par de peças | Situação esperada | V7 | Resultado |', '| --- | --- | --- | --- |']
apart = [(TAIL, n) for n in [*legs, BASE]]+[('Braço D', SHORTS), ('Braço E', SHORTS), ('Perna D', 'Perna E'), ('Braço D', 'Perna D'), ('Braço E', 'Perna E'),
                                            (SHIRT, TAIL), ('Meião D', 'Meião E'), ('Chuteira D', 'Chuteira E')]
fits = [(HEAD, SHIRT), ('Braço D', SHIRT), ('Braço E', SHIRT), (SHIRT, SHORTS), (TAIL, SHORTS), ('Perna D', SHORTS), ('Perna D', 'Meião D'), ('Meião D', 'Chuteira D')]
hit = lambda a, b: a in trees and b in trees and bool(trees[a].overlap(trees[b]))
wrong = [f'{a} × {b}' for a, b in apart if hit(a, b) and (a, b) != (SHIRT, TAIL)]
out.append(f'| {len(apart)-1} pares que não podem se tocar | separados | {"; ".join(wrong) or "todos separados"} | {check(not wrong, f"interseção proibida: {wrong}")} |')
loose = [f'{a} × {b}' for a, b in fits if not hit(a, b)]
out.append(f'| {len(fits)} pares de encaixe | sobrepostos até o G3 | {"soltos: "+"; ".join(loose) if loose else "todos sobrepostos"} | {check(not loose, f"encaixe solto: {loose}")} |')
out.append(f'| {SHIRT} × {TAIL} | a raiz da cauda nasce sob a camisa, dentro do short | {"sobrepostas dentro do short" if hit(SHIRT, TAIL) else "separadas"} | informativo |')

# ------------------------------------------------------------ contorno
if runner.wait():
    raise SystemExit('compare.py falhou')
result = json.loads((work/'c.json').read_text(encoding='utf-8'))
out += ['', '## Contorno contra as referências', '',
        'Distância simétrica entre o contorno visível da malha e o da referência, nas quatro vistas ortográficas. Referências são '
        'estimativas em perspectiva (`reference_estimate`). Tolerância da média: erro de leitura da ES-03 (1,00 mm na REF-002; 1,97 mm na '
        'REF-003), ponderado pelos pontos; P95: o dobro. Por vista em `engineering/measurements/v07_contour_comparison.csv`.', '',
        '| Região | V6 média / P95 / máx. | V7 média / P95 / máx. | Tolerância média / P95 | Dentro | Avaliação |', '| --- | ---: | ---: | ---: | --- | --- |']
for row in result['contour']:
    zone, view, a, b, c, d, e, f, _, t1, t2, ok, trend = row
    if not ok or trend == 'piorou':
        bad.append(f'contorno de {zone}, {view}: média {d:.2f}, P95 {e:.2f} ({trend})')
    if view == 'todas':
        out.append(f'| {zone} | {a:.2f} / {b:.2f} / {c:.1f} | {d:.2f} / {e:.2f} / {f:.1f} | {t1:.2f} / {t2:.2f} | {"Sim" if ok else "**Não**"} | {trend} |')
views = [r for r in result['contour'] if r[1] != 'todas']
out += ['', f'Por vista: {sum(r[11] for r in views)} de {len(views)} combinações dentro da tolerância; '
        f'{sum(r[12] == "melhorou" for r in views)} melhoraram, {sum(r[12] == "igual" for r in views)} ficaram iguais e {sum(r[12] == "piorou" for r in views)} pioraram.', '',
        '## Marcos e proporções', '', 'Tolerância: o dobro do erro de leitura, porque cada medida combina dois pontos.', '',
        '| Medida | Referência | V6 | V7 | Desvio da V7 | Tolerância | Dentro |', '| --- | ---: | ---: | ---: | ---: | ---: | --- |']
for key, name, view, ref, a, b, dev, tol, ok, note in result['landmark']:
    out.append(f'| {name} | {ref:.2f} | {a:.2f} | {b:.2f} | {dev:+.2f} | ±{tol:.2f} | {check(ok, f"marco {key}: {b:.2f} (referência {ref:.2f})")} |')

# ------------------------------------------------------------ contrato
out += ['', '## Contrato de interfaces', '']
if CONTRACT.is_file():
    doc = json.loads(CONTRACT.read_text(encoding='utf-8'))
    if V7 == CANON:
        found = validate_interfaces.check(ROOT, CONTRACT)
        bad += [f'contrato {c}: {t}' for c, t in found]
        out.append(f'- Estrutura e semântica (`scripts/sculpt_v07/validate_interfaces.py`): {"válidas" if not found else "**inválidas**"}.')
    now, far = {i['interface_id']: i for i in interfaces.measure(flat7)}, []
    mine = [i for i in doc['interfaces'] if 'source_geometry_file' not in i]     # as de revisão são de outro validador
    for i in mine:
        j = now.get(i['interface_id'])
        if j is None:
            continue
        move = math.dist(i['position_mm'], j['position_mm'])
        turn = math.degrees(math.acos(max(-1, min(1, sum(a*b for a, b in zip(i['normal_vector'], j['normal_vector']))))))
        size = max(abs(i['nominal_dimensions_mm'][k]-j['nominal_dimensions_mm'][k]) for k in ('width_u', 'width_v'))
        if move > .1 or turn > .5 or size > .1:
            far.append(f'{i["interface_id"]} (posição {move:.2f} mm, normal {turn:.1f}°, seção {size:.2f} mm)')
    out.append(f'- Medidas refeitas na malha: {len(mine)-len(far)} de {len(mine)} interfaces iguais ao contrato '
               f'(0,1 mm e 0,5°): {check(not far, "contrato difere da malha: "+"; ".join(far))}.')
    out.append(f'- Situação: `{doc["status"]}`. Folgas de fabricação e tolerâncias de projeto seguem pendentes.')
else:
    bad.append('contrato ausente')

out += ['', '## Pendências', '', *([f'- {b}' for b in bad] or ['Nenhuma pendência técnica.']), '',
        'Fabricação, espessuras finais, divisão, conectores e folgas não foram aprovados nem avaliados aqui.', '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
for b in bad:
    print('PENDÊNCIA:', b)
print('PENDÊNCIAS:', len(bad))
sys.exit(bool(bad))
