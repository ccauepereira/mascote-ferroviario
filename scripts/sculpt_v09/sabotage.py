"""Estraga a V9 de propósito, uma coisa por vez: cada conferência tem de reprovar o seu caso e passar sem ele.

python3 scripts/sculpt_v09/sabotage.py            os casos rodam em três processos do Blender
V09_IN troca o BLEND. Nada é salvo no repositório. Sai com erro se alguma sabotagem passar.
"""
import copy
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
results = []


def expect(name, result, clean):
    """Vale quando reprova e, sem a sabotagem, a mesma conferência passava."""
    ok = bool(result.bad) and not clean.bad
    results.append(ok)
    print(f'SABOTAGEM {name}: {"reprovada" if ok else "PASSOU SEM SER VISTA"}'
          f'{" · "+result.bad[0] if result.bad else ""}{" · sem sabotagem já reprovava: "+clean.bad[0] if clean.bad else ""}')


def stripe():
    """1. faixa vermelha 3 mm acima: repinta a malha salva com o color_map mexido."""
    import checks as C
    cmap = C.generator.load()
    source = Path(os.environ.get('V09_IN', C.CANON)).resolve()
    new, paint, frames = C.load(source, lambda n: n in (C.SHIRT, C.SHORTS) or n.startswith(('escudo_', 'estrela_')))
    moved = copy.deepcopy(cmap)
    for b in moved['boundaries']:
        if b['boundary_id'] in ('camisa.vermelha_topo', 'camisa.vermelha_base'):
            b['geometry']['z0'] += 3
    _, skin_moved, tint_moved = C.recolor(new, moved, C.SHIRT)
    expect('faixa vermelha movida 3 mm', C.against_reference(skin_moved, tint_moved, cmap)[0], C.against_reference(new[C.SHIRT], paint[C.SHIRT], cmap)[0])


def colors():
    import checks as C
    cmap = C.generator.load()
    source = Path(os.environ.get('V09_IN', C.CANON)).resolve()
    new, paint, frames = C.load(source, lambda n: n in (C.SHIRT, C.SHORTS) or n.startswith(('escudo_', 'estrela_')))

    # 2. uma face sem cor
    blank = {**paint, C.SHIRT: [None, *paint[C.SHIRT][1:]]}
    expect('uma face sem cor', C.painted(new, blank, cmap), C.painted(new, paint, cmap))

    # 3. dois sólidos de cor sobrepostos: o vermelho desce 0,2 mm
    parts, skin, _ = C.recolor(new, cmap, C.SHIRT)
    clean = C.solids(C.SHIRT, parts, skin)[0]
    v, f = parts['vermelho']
    expect('sólido vermelho invadindo o vizinho', C.solids(C.SHIRT, {**parts, 'vermelho': ([(x, y, z-.2) for x, y, z in v], f)}, skin)[0], clean)

    # 4. divisa por cima do escudo: pinta de vermelho metade das faces à vista da plaquinha, na pele da camisa
    mark = C.emblems.Emblem(cmap['emblems'][0], frames['escudo_peito'], C.emblems.paths())
    verts, faces = new[C.SHIRT]
    lid = [mark.o+mark.right*u+mark.up*w+mark.n*(mark.height(u, w)+1) for u, w in ((-3, -3), (3, -3), (0, 3))]
    crossed = {**new, C.SHIRT: ([*verts, *map(tuple, lid)], [*faces, (len(verts), len(verts)+1, len(verts)+2), (len(verts)+1, len(verts), len(verts)+2)])}
    expect('divisa por cima do escudo do peito', C.crossing(crossed, [*paint[C.SHIRT], 'vermelho', 'branco'], cmap, frames), C.crossing(new, paint[C.SHIRT], cmap, frames))


def protected():
    import checks as C
    cmap = C.generator.load()
    source = Path(os.environ.get('V09_IN', C.CANON)).resolve()
    old, _, _ = C.load(C.V8)
    new, _, _ = C.load(source)
    extra = {r['object_id'] for r in cmap['regions'] if r['region_id'].startswith(('escudo_', 'estrela_'))}
    changed = [g['object_id'] for g in cmap.get('geometry_changes', [])]
    clean = C.protected(old, new, extra, changed=changed)

    # 5. um vértice da cabeça 0,01 mm fora
    verts, faces = new[C.HEAD[0]]
    x, y, z = verts[100]
    expect('um vértice da cabeça 0,01 mm fora', C.protected(old, {**new, C.HEAD[0]: ([*verts[:100], (x+.01, y, z), *verts[101:]], faces)}, extra, changed=changed), clean)

    # 6. interfaces: o contrato editado, o contrato deslocado e a barra da manga deslocada na malha
    doc = json.loads(C.CONTRACT.read_text(encoding='utf-8'))
    next(i for i in doc['interfaces'] if i['interface_id'] == 'right_arm')['position_mm'][2] += .5
    path = Path(tempfile.mkdtemp(prefix='v09s_'))/'body_interfaces.json'
    path.write_text(json.dumps(doc, ensure_ascii=False), encoding='utf-8')
    same = C.contract(new, old)
    expect('contrato de interfaces editado', C.protected(old, new, extra, path, changed), clean)
    expect('interface do braço 0,5 mm fora no contrato', C.contract(new, old, path), same)
    arm = C.edges.plane('right_arm')
    v, f = new[C.SHIRT]
    lower = [(x, y, z-.3) if x > 30 and z < 136 and arm((x, y, z)) < 1 else (x, y, z) for x, y, z in v]
    expect('barra da manga 0,3 mm mais baixa na malha', C.contract({**new, C.SHIRT: (lower, f)}, old), same)


def main():
    def start(name):
        return subprocess.run(['blender', '-b', '--factory-startup', '--python-exit-code', '1', '-P', __file__, '--', name], capture_output=True, text=True)
    with ThreadPoolExecutor(int(os.environ.get('V09_WORKERS', 3))) as pool:
        runs = list(pool.map(start, ('stripe', 'colors', 'protected')))
    lines = [line for r in runs for line in r.stdout.splitlines() if line.startswith('SABOTAGEM')]
    print('\n'.join(lines))
    for r in runs:
        if r.returncode:
            print((r.stdout+r.stderr)[-1500:])
    print(f'SABOTAGENS: {sum(": reprovada" in x for x in lines)} de {len(lines)} reprovadas')
    sys.exit(any(r.returncode for r in runs))


if __name__ == '__main__':
    if '--' in sys.argv:
        globals()[sys.argv[sys.argv.index('--')+1]]()
        sys.exit(not all(results))
    main()
