"""Mede a V5 contra a V4 e escreve reports/sculpt_v05_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v05/validate.py

A cabeça pode mudar inteira; o corpo, a camisa e a gola têm de ser idênticos aos
da V4. Os limites dimensionais vêm de modeling_constraints.json (com os dois
aprovados em 24/12/2026). As medidas são tiradas das malhas salvas, sem usar o
código que as construiu. Sai com erro se houver pendência.
"""
import ast
import json
import math
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from protected_blend import CONSTRAINTS, git_blob

V4 = ROOT/'blender/blockout/mascote_sculpt_v04.blend'
V5 = Path(os.environ.get('V05_IN', ROOT/'blender/blockout/mascote_sculpt_v05.blend')).resolve()
REPORT = Path(os.environ.get('V05_REPORT', ROOT/'reports/sculpt_v05_validation.md'))

GUMS = {'superior': 'Gengiva superior', 'inferior': 'Gengiva inferior'}
TEETH = {'superior': ('Dentes superiores', 16), 'inferior': ('Dentes inferiores', 14)}
TONGUE = 'Língua'
EYES = ('Olho D', 'Olho E')
MOUTH = [*GUMS.values(), *(n for n, _ in TEETH.values()), TONGUE]
MIN_WIDTH, MIN_ROOT, MIN_EXPOSED = .9, .8, 1.2
EYE_WIDTH, EYE_HEIGHT = (6, 7), (4, 5)
CHEEK_RATIO = 1.2
TOOTH_RATIO = (.25, 1/3)     # altura do dente da frente sobre a abertura da boca
DEPTH = 'Cabeça, profundidade do focinho à nuca sem a nadadeira'


def borrow(path, wanted, extra=None):
    """Importações e definições escolhidas de outro validador, sem executá-lo."""
    keep = []
    for node in ast.parse(path.read_text(encoding='utf-8')).body:
        names = {getattr(node, 'name', None)}
        if isinstance(node, ast.Assign):
            for t in node.targets:
                names |= {e.id for e in ast.walk(t) if isinstance(e, ast.Name)}
        if isinstance(node, (ast.Import, ast.ImportFrom)) and path.name == 'validate_blockout_v02.py':
            keep.append(node)
        elif names & wanted:
            keep.append(node)
    space = {'__file__': str(path), **(extra or {})}
    exec(compile(ast.Module(keep, []), str(path), 'exec'), space)
    return space


R = borrow(ROOT/'scripts/validate_blockout_v02.py', {'HEAD', 'topology', 'load', 'size', 'gap', 'measure'})
V = borrow(ROOT/'scripts/sculpt_v04/validate.py',
           {'matrix', 'props', 'fingerprint', 'inside', 'islands', 'volume', 'edge_stats', 'caliper',
            'section_width', 'first_hit'},
           {'bpy': bpy, 'hashlib': __import__('hashlib'), 'math': math, 'Vector': Vector})
HEAD, SHIRT = R['HEAD'], R['SHIRT']
CHANGEABLE = [HEAD, *EYES, *MOUTH]
limits_file = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))
LIMITS = {i['metric']: (i['min'], i['max']) for i in limits_file['limits']}
bad = []


def check(ok, text):
    if not ok:
        bad.append(text)
    return 'Sim' if ok else '**Não**'


rec4, ctrl4 = R['load'](V4)
fp4 = V['fingerprint']()
rec5, ctrl5 = R['load'](V5)
fp5 = V['fingerprint']()
meta = {w: json.loads(bpy.data.objects[n]['dentes']) for w, (n, _) in TEETH.items()}


def measures(rec):
    m = R['measure'](rec)
    del m['Cabeça, profundidade acima de Z 163']
    skull = [v for v in rec[HEAD][0] if abs(v.x) > 5.5 or v.z < 170]      # tira a lâmina da nadadeira
    m[DEPTH] = max(v.y for v in rec[HEAD][0])-min(v.y for v in skull)
    return m


m4, m5 = measures(rec4), measures(rec5)
out = ['# Validação da V5 (revisão integrada da cabeça)', '',
       f'Medições em mm, com `{V5.name}` salvo e reaberto em Blender {bpy.app.version_string}. A V4 foi medida na '
       'mesma execução. Faixas de `engineering/specifications/modeling_constraints.json`. '
       '**Aprovação dimensional não significa aprovação visual.**', '',
       '## Dimensões', '', '| Grandeza | V4 | V5 | Diferença | Faixa | Resultado |',
       '| --- | ---: | ---: | ---: | --- | --- |']
for k in m5:
    r = LIMITS.get(k)
    ok = r is None or r[0] <= m5[k] <= r[1]
    if not ok:
        bad.append(f'{k}: {m5[k]:.2f}')
    band = '—' if r is None else f'≥ {r[0]:g}' if r[1] == 99 else f'{r[0]:g}–{r[1]:g}'
    out.append(f'| {k} | {m4[k]:.2f} | {m5[k]:.2f} | {m5[k]-m4[k]:+.2f} | {band} | '
               f'{"—" if r is None else "Dentro" if ok else "**Revisar**"} |')
missing = [k for k in LIMITS if k not in m5]
if missing:
    bad.append(f'limites sem medida: {missing}')
out += ['', 'A profundidade sem a nadadeira vai do ponto mais à frente ao mais atrás da cabeça, ignorando os '
        'vértices com |X| ≤ 5,5 e Z ≥ 170, onde fica a lâmina.']


# ------------------------------------------------------------ silhueta
def width(rec, lo, hi):
    band = [v for v in rec[HEAD][0] if lo <= v.z <= hi]
    return max(v.x for v in band)-min(v.x for v in band)


out += ['', '## Silhueta frontal', '', '| Medida | V4 | V5 | Alvo | Resultado |', '| --- | ---: | ---: | --- | --- |']
cheek = [width(r, 154, 174) for r in (rec4, rec5)]
brow = [width(r, 181, 184) for r in (rec4, rec5)]
out += [f'| Largura nas bochechas (Z 154–174) | {cheek[0]:.2f} | {cheek[1]:.2f} | — | — |',
        f'| Largura nos supercílios (Z 181–184) | {brow[0]:.2f} | {brow[1]:.2f} | — | — |',
        f'| Bochechas ÷ supercílios | {cheek[0]/brow[0]:.2f} | {cheek[1]/brow[1]:.2f} | ≥ 1,2 | '
        f'{check(cheek[1]/brow[1] >= CHEEK_RATIO, "bochechas estreitas")} |']
out += ['', '| Z | 188 | 185 | 182 | 178 | 172 | 166 | 160 | 154 |', '| --- |'+' ---: |'*8,
        '| Largura V5 | '+' | '.join(f'{width(rec5, z-.5, z+.5):.1f}' for z in (188, 185, 182, 178, 172, 166, 160, 154))+' |']

# ------------------------------------------------------------ mandíbula
def front(rec):
    return max(v.y for v in rec[HEAD][0] if 148 <= v.z <= 156)


def chin(rec):
    return min(v.z for v in rec[HEAD][0] if v.y > 12)


out += ['', '## Mandíbula', '', '| Medida | V4 | V5 | Alvo | Resultado |', '| --- | ---: | ---: | --- | --- |',
        f'| Frente da mandíbula, Y máximo entre Z 148 e 156 | {front(rec4):.2f} | {front(rec5):.2f} | 20–24 | '
        f'{check(20 <= front(rec5) <= 24, "frente da mandíbula")} |',
        f'| Recuo em relação à ponta do focinho | {m4["Focinho, Y máximo"]-front(rec4):.2f} | '
        f'{m5["Focinho, Y máximo"]-front(rec5):.2f} | 12–16 | '
        f'{check(12 <= m5["Focinho, Y máximo"]-front(rec5) <= 16, "recuo da mandíbula")} |',
        f'| Queixo, Z mínimo | {chin(rec4):.2f} | {chin(rec5):.2f} | ≈149 | {check(148.4 <= chin(rec5) <= 149.5, "queixo")} |']

# ------------------------------------------------------------ o corpo não mudou
changed = sorted(n for n in set(fp4) | set(fp5) if fp4.get(n) != fp5.get(n))
if changed != sorted(CHANGEABLE):
    bad.append(f'objetos alterados: {changed}')
out += ['', '## Prova de que o corpo não mudou', '',
        f'- Objetos no arquivo: {len(fp4)} na V4, {len(fp5)} na V5, câmeras e luzes incluídas. Cada um é comparado '
        'por SHA-256 de transformação, vértices, faces, materiais e modificadores.',
        f'- Objetos com diferença, todos da cabeça: {", ".join(changed)}.',
        f'- Objetos idênticos aos da V4: {sum(fp4[n] == fp5.get(n) for n in fp4)}, entre eles a camisa com a gola, '
        'os braços, as mãos, o short, as pernas, as chuteiras, a cauda e o escudo.']
for item in limits_file['protected_files']:
    ok = git_blob(ROOT/item['path']) == item['git_blob']
    out.append(f'- `{item["path"]}` igual ao aprovado (hash do git): {check(ok, item["path"]+" mudou")}.')

# ------------------------------------------------------------ malhas
trees = {n: BVHTree.FromPolygons(*ctrl5[n]) for n in CHANGEABLE}
head = trees[HEAD]
out += ['', '## Topologia', '', '| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces '
        'degeneradas | Túneis ou pinças | Volume (mm³) |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
solids = {HEAD: 1, TONGUE: 1, **{n: 1 for n in EYES}, **{n: 1 for n in GUMS.values()},
          **{n: k for n, k in TEETH.values()}}
for name, count in solids.items():
    verts, faces = ctrl5[name]
    holes, multi, flat, k, genus = V['edge_stats'](verts, faces)
    volumes = [V['volume'](verts, part) for part in V['islands'](verts, faces)]
    if holes or multi or flat or genus or k != count or min(volumes) <= 0:
        bad.append(f'topologia de {name}: {(holes, multi, flat, k, genus, min(volumes))}')
    out.append(f'| {name} | {len(verts)} | {k} | {holes} | {multi} | {flat} | {genus:g} | {sum(volumes):.0f} |')
mirror = max(head.find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in ctrl5[HEAD][0])
if mirror > .05:
    bad.append(f'simetria da cabeça: {mirror:.3f}')
out += ['', f'Desvio máximo da cabeça ao espelho: {mirror:.4f} mm.']


# ------------------------------------------------------------ olhos
def visible_eye(eye_tree, head_tree, sign):
    """Extensão, vista de frente, dos raios que acertam o globo antes da cabeça."""
    seen, step = [], .1
    for i in range(int(12/step)):
        for k in range(int(10/step)):
            x, z = sign*(4.5+i*step), 173+k*step
            o, d = Vector((x, 80, z)), Vector((0, -1, 0))
            e, h = eye_tree.ray_cast(o, d)[0], head_tree.ray_cast(o, d)[0]
            if e is not None and (h is None or e.y > h.y):
                seen.append((x, z))
    if not seen:
        return 0, 0
    return max(p[0] for p in seen)-min(p[0] for p in seen)+step, max(p[1] for p in seen)-min(p[1] for p in seen)+step


old_eyes = {n: BVHTree.FromPolygons(*ctrl4[n]) for n in (*EYES, HEAD)}
out += ['', '## Olhos', '', 'Área do globo visível de frente (largura × altura do retângulo que a contém).', '',
        '| Olho | V4 | V5 | Faixa | Resultado |', '| --- | ---: | ---: | --- | --- |']
for name, sign in zip(EYES, (1, -1)):
    w4, h4 = visible_eye(old_eyes[name], old_eyes[HEAD], sign)
    w5, h5 = visible_eye(trees[name], head, sign)
    ok = EYE_WIDTH[0] <= w5 <= EYE_WIDTH[1] and EYE_HEIGHT[0] <= h5 <= EYE_HEIGHT[1]
    out.append(f'| {name} | {w4:.1f} × {h4:.1f} | {w5:.1f} × {h5:.1f} | 6–7 × 4–5 | {check(ok, f"{name}: {w5:.1f} × {h5:.1f}")} |')

# ------------------------------------------------------------ dentes
rows = []
for which, (name, count) in TEETH.items():
    verts, faces = ctrl5[name]
    gum = trees[GUMS[which]]
    if len(meta[which]) != count:
        bad.append(f'{name}: {len(meta[which])} dentes')
    for tooth in meta[which]:
        lo, hi = tooth['primeiro'], tooth['primeiro']+tooth['vertices']
        own = [f for f in faces if lo <= f[0] < hi]
        axis = (Vector(tooth['ponta'])-Vector(tooth['raiz'])).normalized()
        apex = max((verts[i] for i in range(lo, hi)), key=lambda p: p.dot(axis))
        base = verts[hi-1]                                  # centro da tampa da raiz
        length = (apex-base).dot(axis)
        to_gum = V['first_hit'](gum, apex-axis*.01, -axis)+.01
        to_head = V['first_hit'](head, apex-axis*.01, -axis)+.01
        u = axis.orthogonal().normalized()
        v = axis.cross(u)
        rows.append({
            'dente': tooth['dente'], 'arcada': which, 'ordem': int(tooth['dente'][2:]),
            'largura': V['section_width'](verts, own, apex, axis),
            'base': max(V['caliper']([(verts[i].dot(u), verts[i].dot(v)) for i in range(lo, hi)]), 0),
            'exposto': min(to_gum, to_head, length),
            'raiz': length-to_gum,
            'dentro': V['inside'](gum, base),
        })
for r in rows:
    if r['largura'] < MIN_WIDTH:
        bad.append(f'{r["dente"]}: largura {r["largura"]:.2f}')
    if r['raiz'] < MIN_ROOT or not r['dentro']:
        bad.append(f'{r["dente"]}: raiz {r["raiz"]:.2f}, dentro={r["dentro"]}')
    if r['exposto'] < MIN_EXPOSED:
        bad.append(f'{r["dente"]}: só {r["exposto"]:.2f} mm expostos')
out += ['', '## Dentes', '',
        'Largura: menor largura da seção num plano a 1 mm da ponta. Exposto: do ápice até a primeira superfície de '
        'gengiva ou cabeça, pelo eixo. Raiz: comprimento do eixo depois de entrar na gengiva.', '',
        '| Arcada | Dentes | Menor largura a 1 mm (mínimo 0,9) | Menor raiz na gengiva | Menor parte exposta | '
        'Maior parte exposta | Raízes com a ponta dentro da gengiva |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
for which, (name, count) in TEETH.items():
    group = [r for r in rows if r['arcada'] == which]
    out.append(f'| {which} | {len(group)} | {min(r["largura"] for r in group):.2f} | '
               f'{min(r["raiz"] for r in group):.2f} | {min(r["exposto"] for r in group):.2f} | '
               f'{max(r["exposto"] for r in group):.2f} | {sum(r["dentro"] for r in group)} |')
thinnest = min(rows, key=lambda r: r['largura'])
shallow = min(rows, key=lambda r: r['raiz'])
out += ['', f'**Menor largura encontrada: {thinnest["largura"]:.2f} mm** ({thinnest["dente"]}). '
        f'**Menor penetração da raiz na gengiva: {shallow["raiz"]:.2f} mm** ({shallow["dente"]}).']


def opening():
    """Altura da abertura no meio, de frente: raios que só param no fundo da boca."""
    step, n = .05, 0
    for i in range(int(22/step)):
        hit = head.ray_cast(Vector((.011, 80, 148+i*step)), Vector((0, -1, 0)))[0]
        n += hit is not None and hit.y < 17 and 150 < hit.z < 168
    return n*step


gap_mm = opening()
right = {(r['arcada'], r['ordem']): r for r in rows if r['dente'][1] == 'D'}
out += ['', f'Abertura da boca no meio, de frente: {gap_mm:.2f} mm.', '',
        '| Dente da frente | Parte exposta | ÷ abertura | Faixa | Resultado |', '| --- | ---: | ---: | --- | --- |']
for which in TEETH:
    r = right[which, 1]
    ratio = r['exposto']/gap_mm
    out.append(f'| {which} central | {r["exposto"]:.2f} | {ratio:.2f} | 0,25–0,33 | '
               f'{check(TOOTH_RATIO[0] <= ratio <= TOOTH_RATIO[1], f"dente {which} central: razão {ratio:.2f}")} |')
upper = [right['superior', i] for i in range(1, 9)]
ok = all(a['base'] > b['base'] and a['exposto'] > b['exposto'] for a, b in zip(upper, upper[1:]))
out += ['', f'- Par central de cima é o maior, e os de cima diminuem até o canto: {check(ok, "ordem dos dentes de cima")}. '
        f'Parte exposta, do meio ao canto: {", ".join(f"{r["exposto"]:.2f}" for r in upper)} mm.']
lower = [right['inferior', i] for i in range(1, 8)]
ok = all(a['base'] >= b['base']-.02 for a, b in zip(lower, lower[1:]))
out += [f'- Os de baixo diminuem até o canto: {check(ok, "ordem dos dentes de baixo")}.']
for which, (name, count) in TEETH.items():
    verts = ctrl5[name][0]
    solid = {}
    for t in meta[which]:
        ids = set(range(t['primeiro'], t['primeiro']+t['vertices']))
        solid[t['dente']] = [f for f in ctrl5[name][1] if f[0] in ids]
    order = [f'{which[0].upper()}{s}{i}' for s, seq in (('E', range(count//2, 0, -1)), ('D', range(1, count//2+1)))
             for i in seq]
    gaps = []
    for a, b in zip(order, order[1:]):
        tree = BVHTree.FromPolygons(verts, solid[b])
        near = min(tree.find_nearest(verts[i])[3] for f in solid[a] for i in f)
        gaps.append(0 if BVHTree.FromPolygons(verts, solid[a]).overlap(tree) else near)
    out.append(f'- Folga entre dentes vizinhos ({which}): de {min(gaps):.2f} a {max(gaps):.2f} mm; '
               '0 significa bases encostadas.')

# ------------------------------------------------------------ contatos
out += ['', '## Contatos', '', '| Verificação | Resultado |', '| --- | --- |']
for a, b in (('Dentes superiores', 'Dentes inferiores'), ('Dentes superiores', 'Gengiva inferior'),
             ('Dentes inferiores', 'Gengiva superior'), ('Dentes superiores', TONGUE),
             ('Dentes inferiores', TONGUE), ('Gengiva superior', 'Gengiva inferior')):
    n = len(trees[a].overlap(trees[b]))
    out.append(f'| {a} sem cruzar {b} | {check(n == 0, f"{a} cruza {b} ({n} pares)")} |')
for name in (*GUMS.values(), TONGUE, *EYES):
    n = len(trees[name].overlap(head))
    out.append(f'| {name} apoiado na cabeça (malhas se cruzam) | {check(n > 0, name+" solto")} |')

shirt = BVHTree.FromPolygons(rec5[SHIRT][0], rec5[SHIRT][1])
loose = [sum(not V['inside'](shirt, v) for v in verts if v.z < 148 and v.y < 0)
         for verts in (ctrl4[HEAD][0], ctrl5[HEAD][0])]
out += [f'| Vértices do pescoço (Z < 148, Y < 0) para fora da camisa, V4 → V5 | {loose[0]} → {loose[1]} |']

out += ['', '## Alcance', '',
        'Não foram verificados espessura de parede entre a boca e o exterior, união das malhas, centro de massa, '
        'conectores, fatiamento ou ensaio físico. A largura de 0,9 mm é geométrica: a imprimibilidade depende do '
        'cupom do G3/G4. Semelhança com a referência é julgamento visual. Nenhum STL ou 3MF foi gerado.', '',
        f'**Pendências numéricas: {len(bad)}**' + (' — '+'; '.join(bad) if bad else ''), '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))
if bad:
    raise SystemExit('PENDÊNCIAS: '+'; '.join(bad))
