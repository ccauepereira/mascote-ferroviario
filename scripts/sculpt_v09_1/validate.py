"""Valida a V9.1: roda o validador da V9 sobre ela e prova que só mudaram a cauda e o escudo do peito.

python3 scripts/sculpt_v09_1/validate.py               escreve reports/sculpt_v09_1_validation.md
python3 scripts/sculpt_v09_1/validate.py --sabotage    a comparação com a V9 tem de reprovar cada estrago
V091_IN troca o BLEND.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V9, V91 = ROOT/'blender/blockout/mascote_sculpt_v09.blend', Path(os.environ.get('V091_IN', ROOT/'blender/blockout/mascote_sculpt_v09_1.blend')).resolve()
REPORT = ROOT/'reports/sculpt_v09_1_validation.md'
V9_BLOB = 'f4568e777cfd3b6b61e40affd10aba17e8259180'
CHEST = ('escudo_peito', 'estrela_peito')


def compare(C, cmap, old, new, frames_old, frames_new, paint_old, paint_new):
    from mathutils import Vector
    r = C.Result()
    chest = lambda n: n.startswith(CHEST)
    r.check('Cauda' in old and 'Cauda' not in new, ('Cauda', 'retirada (UD-034)'), 'a cauda ainda está na V9.1')
    names = [n for n in old if n not in ('Cauda', C.SHIRT) and not chest(n)]
    moved = [n for n in names if old[n] != new.get(n)]
    r.check(not moved, (f'Demais objetos ({len(names)}), short e escudo do short incluídos', '0,000 mm: malhas idênticas, vértice a vértice'), f'mudou em relação à V9: {moved}')
    r.check(paint_old[C.SHORTS] == paint_new[C.SHORTS], ('Cores do short', 'iguais, face a face'), 'as cores do short mudaram')
    extra = {n for n in new if n not in old}
    r.check(not extra, ('Objetos novos', 'nenhum'), f'objetos novos: {extra}')
    # camisa: só pode diferir em volta do escudo antigo e do novo
    marks = []
    for e in cmap['emblems']:
        if chest(e['emblem_id']):
            k = e['scaled_from_reference']
            was = {**e, 'scale_mm_per_unit': e['scale_mm_per_unit']/k}
            marks += [(C.emblems.Emblem(s, f[e['emblem_id']], C.emblems.paths()), e['blend_mm']+.6) for s, f in ((e, frames_new), (was, frames_old))]

    def edited(p):
        if p[1] < 0 or abs(p[0]) > 25 or not 100 < p[2] < 150:
            return False
        for m, reach in marks:
            u, v, _ = m.local(p)
            if m.inside(u, v) or C.emblems.distance((u, v), m.outer) < reach:
                return True
        return False
    worst = 0.0
    for a, b in ((old[C.SHIRT], new[C.SHIRT]), (new[C.SHIRT], old[C.SHIRT])):
        t = C.tree(b)
        for v in a[0]:
            d = t.find_nearest(Vector(v))[3]
            if d > 2e-5 and d > worst and not edited(v):
                worst = d
    r.check(worst < 5e-4, ('Camisa, fora do escudo e das estrelas do peito', f'{worst:.3f} mm'), f'camisa mudou {worst:.3f} mm fora do escudo')
    # o escudo: 80% do tamanho e o mesmo centro
    box = lambda s, n: [f(v[k] for v in s[n+'_preto' if 'escudo' in n else n+'_dourado'][0]) for k in (0, 2) for f in (min, max)]
    a, b = box(old, 'escudo_peito'), box(new, 'escudo_peito')
    k = (b[1]-b[0])/(a[1]-a[0])
    r.check(abs(k-.8) < .01, ('Largura do escudo do peito', f'{a[1]-a[0]:.1f} → {b[1]-b[0]:.1f} mm ({k:.0%})'), f'escudo do peito com {k:.0%} da largura')
    r.check(abs((b[3]-b[2])/(a[3]-a[2])-.8) < .01, ('Altura do escudo do peito', f'{a[3]-a[2]:.1f} → {b[3]-b[2]:.1f} mm'), 'altura do escudo do peito fora de 80%')
    center = lambda q, s: ((q[0]+q[1])/2, (q[2]+q[3])/2)
    ca, cb = center(a, 0), center(b, 0)
    off = ((ca[0]-cb[0])**2+(ca[1]-cb[1])**2)**.5
    r.check(off < .3, ('Centro do escudo do peito', f'({ca[0]:.2f}; {ca[1]:.2f}) → ({cb[0]:.2f}; {cb[1]:.2f}), {off:.2f} mm'), f'centro do escudo andou {off:.2f} mm')
    for s in 'DE':
        q, w = box(old, 'estrela_peito_'+s), box(new, 'estrela_peito_'+s)
        r.check(abs((w[1]-w[0])/(q[1]-q[0])-.8) < .02, (f'Estrela {s}', f'{q[1]-q[0]:.1f} → {w[1]-w[0]:.1f} mm de largura'), f'estrela {s} fora de 80%')
    r.check(C.git_blob(V9) == V9_BLOB, ('Arquivo da V9', 'mesmo hash: não foi sobrescrito'), 'o arquivo da V9 mudou')
    return r


def inside(out, sabotage):
    sys.path.insert(0, str(HERE.parent/'sculpt_v09'))
    import checks as C
    cmap = C.generator.load()
    old, po, fo = C.load(V9)
    new, pn, fn = C.load(V91)
    r = compare(C, cmap, old, new, fo, fn, po, pn)
    if not sabotage:
        Path(out).write_text(json.dumps([r.rows, r.bad]), encoding='utf-8')
        return
    lines = []

    def expect(name, scene, paint=pn):
        got = compare(C, cmap, old, scene, fo, fn, po, paint)
        ok = bool(got.bad) and not r.bad
        lines.append(ok)
        print(f'SABOTAGEM {name}: {"reprovada · "+got.bad[0] if ok else "PASSOU SEM SER VISTA"}')

    def nudge(name, test, d):
        v, f = new[name]
        return {**new, name: ([(p[0], p[1]+d, p[2]) if test(p) else p for p in v], f)}
    expect('cauda de volta', {**new, 'Cauda': old['Cauda']})
    expect('escudo do short 0,01 mm fora', nudge('escudo_short_preto', lambda p: True, .01))
    expect('costas da camisa 0,01 mm fora', nudge(C.SHIRT, lambda p: p[1] < -15, .01))
    expect('escudo do peito no tamanho antigo', {**new, 'escudo_peito_preto': old['escudo_peito_preto']})
    print(f'SABOTAGENS: {sum(lines)} de {len(lines)} reprovadas')
    sys.exit(not all(lines))


def blender(*args):
    return subprocess.run(['blender', '-b', '--factory-startup', '--python-exit-code', '1', '-P', __file__, '--', *args], capture_output=True, text=True)


def main():
    if '--sabotage' in sys.argv:
        run = blender('-', 'sabotage')
        print('\n'.join(x for x in run.stdout.splitlines() if x.startswith('SABOTAGE')) or run.stdout[-1500:]+run.stderr[-1500:])
        sys.exit(run.returncode)
    work = Path(tempfile.mkdtemp(prefix='v091_'))
    run = blender(str(work/'c.json'))
    if run.returncode:
        sys.exit(run.stdout[-1500:]+run.stderr[-1500:])
    rows, bad = json.loads((work/'c.json').read_text(encoding='utf-8'))
    base = subprocess.run([sys.executable, str(HERE.parent/'sculpt_v09/validate.py')], env={**os.environ, 'V09_IN': str(V91), 'V09_REPORT': str(work/'v9.md')})
    text = (work/'v9.md').read_text(encoding='utf-8').split('\n', 2)[2]
    out = ['# Validação da V9.1 (sem cauda, escudo do peito 20% menor)', '', '## V9.1 contra a V9', '', f'**{len(bad)} falha(s) nesta comparação.**', '',
           '| Item | Medida | Passou |', '| --- | --- | --- |', *('| '+' | '.join([*x[:-1], 'Sim' if x[-1] == 'ok' else '**Não**'])+' |' for x in rows),
           '', '# Validador da V9, rodado sobre a V9.1', '', text]
    REPORT.write_text('\n'.join(out), encoding='utf-8')
    for b in bad:
        print('FALHA V9.1 × V9:', b)
    print('V9.1 × V9:', len(bad), 'falha(s)')
    sys.exit(bool(bad) or base.returncode)


if __name__ == '__main__':
    if '--' in sys.argv:
        rest = sys.argv[sys.argv.index('--')+1:]
        inside(rest[0], len(rest) > 1)
    else:
        main()
