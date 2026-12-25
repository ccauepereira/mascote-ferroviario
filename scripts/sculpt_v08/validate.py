"""Mede a V8 contra a V7.2, as referências e o contrato; escreve reports/sculpt_v08_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v08/validate.py

V08_IN troca o BLEND e V08_REPORT o destino. Sai com erro se houver pendência.
Aprovação técnica não é aprovação visual.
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

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import checks as C  # noqa: E402
import details  # noqa: E402

V8 = Path(os.environ.get('V08_IN', C.CANON)).resolve()
REPORT = Path(os.environ.get('V08_REPORT', ROOT/'reports/sculpt_v08_validation.md'))
cat = details.Catalog()
bad = []
out = []


def table(title, header, result, note=None, cells=None):
    """Seção com tabela; a última coluna de cada linha é o passou/não passou."""
    bad.extend(result.bad)
    out.extend(['', f'## {title}', ''])
    if note:
        out.extend([note, ''])
    out.append('| '+' | '.join([*header, 'Resultado'])+' |')
    out.append('|'+' --- |'*(len(header)+1))
    for row in result.rows:
        values = [str(v).replace('|', '/') for v in (cells(row[:-1]) if cells else row[:-1])]
        out.append('| '+' | '.join([*values, 'Sim' if row[-1] else '**Não**'])+' |')


old, fp_old, look_old = C.load(C.V72)
new, fp_new, look_new = C.load(V8)
work = Path(tempfile.mkdtemp(prefix='v08_'))
base = next(n for n in new if n.startswith('Escudo'))
for name, scene in (('v72', old), ('v8', new)):
    (work/f'{name}.pkl').write_bytes(pickle.dumps({n: ([tuple(v) for v in vs], fs) for n, (vs, fs) in scene.items() if n != base}))
runner = subprocess.Popen(['python3', str(HERE/'compare.py'), str(work/'v72.pkl'), str(work/'v8.pkl'), str(work/'c.json')])

out += ['# Validação da V8 (musculatura e mãos, G2-14)', '',
        f'Medições em mm, com `{V8.name}` salvo e reaberto em Blender {bpy.app.version_string}; a V7.2 foi medida na mesma execução. '
        '**Aprovação técnica não significa aprovação visual.** O usuário aprovou a V8 em 25/12/2026.']

table('Mãos', ['Grandeza', 'Medido', 'Exigido'], C.hands(new, cat))
table('Objetos protegidos', ['Item', 'Situação'], C.protected(fp_old, fp_new))
table('Interfaces congeladas, medidas de novo na V8', ['Interface', 'Posição (mm)', 'Normal (°)', 'Seção (mm)'], C.contract(new),
      'Diferença para o contrato. Limites: 0,1 mm, 0,5° e 0,1 mm.')
table('Topologia', ['Objeto', 'Vértices', 'Sólidos', 'Bordas abertas', 'Arestas com 3+ faces', 'Faces degeneradas', 'Túneis', 'Volume (mm³)'],
      C.topology(new, [*C.CHANGED, *C.NEW]))
table('Simetria', ['Peça', 'Desvio ao espelho (mm)'], C.symmetry(new))
table('Listras (ondulação periódica)', ['Peça', 'Janelas de 6 mm', 'Com ondulação', 'Limite'], C.ripple(new),
      'Raio em torno do eixo do membro, sem a tendência local; conta a janela em que um seno de 0,8 a 1,5 mm de período passa de 0,01 mm.')
table('Nadadeira do antebraço (B4)', ['Medida', 'mm', 'Exigido'], C.fin(new, cat))
table('Encaixes e folgas', ['Conferência', 'Situação'], C.clearance(new))

measured = C.reliefs(new, cat)
table('Relevo e largura medidos na malha', ['Detalhe', 'Curvas medidas', 'Pedido (mm)', 'Medido (mm)', 'Largura pedida (mm)', 'Largura medida (mm)'],
      C.judge_reliefs(measured, cat),
      'Cortes atravessados em cinco pontos de cada curva; vale a mediana. Curvas junto de uma interface congelada ou que a medida não '
      'separa de uma quina ficam de fora da contagem.')

# ------------------------------------------------------------ envelopes de modeling_constraints.json
limits_file = json.loads((ROOT/'engineering/specifications/modeling_constraints.json').read_text(encoding='utf-8'))
old_tail = {'Cauda, Z da ponta', 'Cauda, Z do arco inferior'}          # gancho lateral da V2, já superado
limits = {i['metric']: (i['min'], i['max']) for i in limits_file['limits'] if i['metric'] not in old_tail}
env = C.borrow(ROOT/'scripts/sculpt_v07/validate.py', {'dims'}, {'HEAD': C.interfaces.HEAD, 'SHIRT': C.SHIRT, 'BASE': base, 'TAIL': 'Cauda'})


def with_hands(scene):
    """Braço e mão como uma peça só, para as medidas que já existiam."""
    joined = dict(scene)
    for s in 'DE':
        if f'Mão {s}' in joined:
            arm, hand = joined[f'Braço {s}'], joined.pop(f'Mão {s}')
            joined[f'Braço {s}'] = arm[0]+hand[0], arm[1]+[tuple(i+len(arm[0]) for i in f) for f in hand[1]]
    return joined


d_old, d_new = env['dims'](old), env['dims'](with_hands(new))
trees = {n: C.tree(new[n]) for n in ('Mão D', 'Mão E', 'Braço D', 'Braço E', C.SHORTS) if n in new}
d_new['Folga mãos–shorts'] = min(trees[C.SHORTS].find_nearest(v)[3] for s in 'DE' for n in (f'Braço {s}', f'Mão {s}') if n in new
                                 for v in new[n][0][::5] if v.z < 99)
dims = C.Result()
for key, value in d_new.items():
    low_high = limits.get(key)
    band = '—' if low_high is None else f'≥ {low_high[0]:g}' if low_high[1] == 99 else f'{low_high[0]:g}–{low_high[1]:g}'
    before = d_old.get(key)
    dims.check(low_high is None or low_high[0] <= value <= low_high[1],
               (key, '—' if before is None else f'{before:.2f}', f'{value:.2f}', band), f'{key}: {value:.2f} fora de {band}')
table('Dimensões', ['Grandeza', 'V7.2', 'V8', 'Faixa'], dims)

out += ['', '## Quanto a superfície saiu da V7.2', '', '| Peça | Percentil 95 (mm) | Máximo (mm) |', '| --- | ---: | ---: |']
out += [f'| {name} | {p95:.2f} | {top:.2f} |' for name, p95, top in C.deviation(old, new)]

# ------------------------------------------------------------ contorno
if runner.wait():
    raise SystemExit('compare.py falhou')
result = json.loads((work/'c.json').read_text(encoding='utf-8'))
out += ['', '## Contorno contra as referências', '',
        'Mesmo método e mesmas tolerâncias da G2-13 (média: 1,00 mm na REF-002 e 1,97 mm na REF-003, ponderada pelos pontos; P95: o '
        'dobro). Referências são estimativas em perspectiva. Onde a V7.2 já estava fora, a V8 não pode piorar.', '',
        '| Região | V7.2 média / P95 / máx. | V8 média / P95 / máx. | Tolerância média / P95 | Dentro | Contra a V7.2 |',
        '| --- | ---: | ---: | ---: | --- | --- |']
for row in result['contour']:
    zone, view, a, b, c, d, e, f, _, t1, t2, ok, trend = row
    was = a <= t1 and b <= t2
    if not ok and (was or trend == 'piorou'):
        bad.append(f'contorno de {zone}, {view}: média {d:.2f}, P95 {e:.2f} ({trend})')
    if view == 'todas':
        out.append(f'| {zone} | {a:.2f} / {b:.2f} / {c:.1f} | {d:.2f} / {e:.2f} / {f:.1f} | {t1:.2f} / {t2:.2f} | {"Sim" if ok else "**Não**"} | {trend} |')

out += ['', '## Pendências', '', *([f'- {b}' for b in bad] or ['Nenhuma pendência técnica.']), '',
        'Fabricação, espessuras finais, divisão, conectores e folgas de impressão não foram aprovados nem avaliados aqui.', '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
for b in bad:
    print('PENDÊNCIA:', b)
print('PENDÊNCIAS:', len(bad))
sys.exit(bool(bad))
