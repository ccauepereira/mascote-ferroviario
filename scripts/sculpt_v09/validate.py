"""Valida a V9 contra a V8, a referência, o contrato e a PARTS-01; escreve reports/sculpt_v09_validation.md.

python3 scripts/sculpt_v09/validate.py            as partes rodam três a três; V09_PARTS escolhe quais
V09_IN troca o BLEND e V09_REPORT o destino. Sai com erro se houver falha. "Marcado" não é falha: é decisão do usuário.
Aprovação técnica não é aprovação visual.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPORT = Path(os.environ.get('V09_REPORT', ROOT/'reports/sculpt_v09_validation.md'))
PARTS = ('protegido', 'solidos', 'pintura', 'referencia', 'desvio_camisa', 'desvio_short')


def part(name, out):
    """Uma parte, dentro do Blender: grava as tabelas em JSON."""
    sys.path.insert(0, str(HERE))
    import checks as C
    source = Path(os.environ.get('V09_IN', C.CANON)).resolve()
    cmap, tables = C.generator.load(), []

    def table(title, header, result, note=None):
        tables.append({'title': title, 'header': header, 'rows': result.rows, 'bad': result.bad, 'marked': result.marked, 'note': note})
    garment = {'desvio_camisa': C.SHIRT, 'desvio_short': C.SHORTS}
    if name == 'protegido':
        old, _, _ = C.load(C.V8)
        new, _, _ = C.load(source)
        extra = {r['object_id'] for r in cmap['regions'] if r['region_id'].startswith(('escudo_', 'estrela_'))}
        table('Geometria protegida', ['Item', 'Situação'], C.protected(old, new, extra, changed=[g['object_id'] for g in cmap.get('geometry_changes', [])]))
        table('Interfaces congeladas, medidas de novo na V9', ['Interface', 'Posição (mm)', 'Normal (°)', 'Seção (mm)'], C.contract(new, old),
              'Diferença para o contrato. Limites: 0,1 mm, 0,5° e 0,1 mm. O plano dos braços é medido nos pontos da V8 levados à superfície da V9: '
              'ele é um ajuste por vértices, e o corte de cor acrescenta 65 vértices na barra da manga sem mover a superfície (na malha direta o ajuste gira 0,6°).')
    elif name in garment:
        only = garment[name]
        old, _, _ = C.load(C.V8, lambda n: n in (C.SHIRT, C.SHORTS))
        new, _, frames = C.load(source, lambda n: n in (C.SHIRT, C.SHORTS) or n.startswith(('escudo_', 'estrela_')))
        table('Desvio da V8', ['Peça', 'Zona', 'Máximo (mm)'], C.drift(only, cmap, old[only], new[only], frames),
              'Distância entre as superfícies, nos dois sentidos. Nos assentos o máximo é o próprio rebaixo de 0,8 mm mais o ajuste à curva.')
        table('Bordas da roupa', ['Borda', 'Relevo (mm)', 'Largura (mm)', 'Mínimo'], C.reliefs(cmap, old, new, frames, only))
    else:
        new, paint, frames = C.load(source, lambda n: n in (C.SHIRT, C.SHORTS) or n.startswith(('escudo_', 'estrela_')))
        if name == 'referencia':
            colors = paint[C.SHIRT]
            table('Divisas contra a REF-002/003', ['Peça', 'Divisa', 'Vista', 'Pontos', 'Média (mm)', 'P95 (mm)', 'P95 até a barra (mm)', 'Incerteza da leitura (mm)'],
                  C.against_reference(new[C.SHIRT], colors, cmap)[0],
                  'Altura da divisa na malha menos a da referência, na mesma coluna da imagem. Tolerância de 1,5 mm no P95; de 1,5 a 2,2 mm fica marcado; acima disso é falha. '
                  'Nos punhos vale a distância da listra até a barra da manga, porque a barra é interface congelada e a forma dela já vem da V8.')
            table('Escudos contra a REF-002', ['Escudo', 'Ponto', 'Referência (X; Z)', 'V9 (X; Z)', 'Distância (mm)'], C.emblem_marks(new, cmap)[0],
                  'No short, a referência é a posição medida mais os 4,5 mm que o usuário mandou subir (UD-033); o centro é o do par de estrelas.')
            table('Divisa atravessando escudo', ['Escudo', 'Situação', 'Trechos à vista'], C.crossing(new, colors, cmap, frames),
                  'As faixas param no contorno do rebaixo. Por baixo da plaquinha elas continuam, escondidas, para não somar trocas de cor em cada camada.')
            table('Rebaixos e plaquinhas', ['Escudo', 'Medida', 'Valor (mm)', 'Exigido'], C.under(new, cmap, frames))
            table('Topologia', ['Peça', 'Corpos', 'Arestas abertas', 'Volume (mm³)'], C.topology(new))
        elif name == 'pintura':
            table('Toda face tem cor', ['Peça', 'Situação'], C.painted(new, paint, cmap))
        else:
            header = ['Peça', 'Cor', 'Vértices', 'Corpos', 'Arestas abertas ou faces soltas', 'Volume (mm³)']
            note = 'Cada face de cada sólido é da superfície da peça, de um sólido só, ou é divisa, de dois sólidos em sentidos opostos: por isso não há lacuna nem sobreposição.'
            for piece in (C.SHIRT, C.SHORTS):
                table('Sólidos de cor', header, C.solids(piece, *C.recolor(new, cmap, piece)[:2])[0], note)
            for e in cmap['emblems']:
                own = {n.rsplit('_', 1)[1]: m for n, m in new.items() if n.rsplit('_', 1)[0] == e['emblem_id']}
                table('Sólidos de cor', header, C.solids(e['emblem_id'], own)[0], note)
    Path(out).write_text(json.dumps(tables, ensure_ascii=False), encoding='utf-8')


def main():
    work = Path(tempfile.mkdtemp(prefix='v09_'))
    log = lambda n: work/(n+'.log')

    def start(n):
        with log(n).open('w') as f:
            began = time.time()
            code = subprocess.run(['blender', '-b', '--factory-startup', '--python-exit-code', '1', '-P', __file__, '--', n, str(work/(n+'.json'))],
                                  stdout=f, stderr=subprocess.STDOUT).returncode
            print(f'{n}: {time.time()-began:.0f} s', flush=True)
            return code
    chosen = [n for n in os.environ.get('V09_PARTS', ','.join(PARTS)).split(',') if n]
    with ThreadPoolExecutor(int(os.environ.get('V09_WORKERS', 3))) as pool:      # cada processo chega perto de 1 GB
        codes = dict(zip(chosen, pool.map(start, chosen)))
    tables, crashed = {}, [f'{n} (não pedida)' for n in PARTS if n not in chosen]
    for n, code in codes.items():
        if code:
            crashed.append(n)
            print(n, 'parou:', log(n).read_text()[-1500:])
            continue
        for t in json.loads((work/(n+'.json')).read_text(encoding='utf-8')):
            if t['title'] in tables:
                for k in ('rows', 'bad', 'marked'):
                    tables[t['title']][k] += t[k]
            else:
                tables[t['title']] = t
    bad, marked = ([b for t in tables.values() for b in t[k]] for k in ('bad', 'marked'))
    bad += [f'a parte "{n}" do validador não terminou' for n in crashed]
    cmap = json.loads(Path(os.environ.get('V09_MAP', ROOT/'engineering/specifications/color_map.json')).read_text(encoding='utf-8'))
    out = ['# Validação da V9 (cores, short e escudos, G2-15)', '',
           'Medições em mm no BLEND salvo e reaberto; a V8 foi medida na mesma execução. **Aprovação técnica não significa aprovação visual.**', '',
           f'**{len(bad)} falha(s) e {len(marked)} ponto(s) marcado(s) para o usuário decidir.**']
    if bad:
        out += ['', '## Falhas', '', *(f'- {b}' for b in bad)]
    out += ['', '## Marcado para decisão', '', *([f'- {m}' for m in marked] or ['Nada marcado.'])]
    out += ['', '## Divergências conscientes da referência', '', 'Decididas pelo usuário. Não são erro e nenhum agente deve "corrigir".', '',
            *(f'- {d["decision"]}: {d["what"]}.' for d in cmap['conscious_deviations'])]
    word = {'ok': 'Sim', 'marcado': '**Marcado**', 'falha': '**Não**'}
    for t in tables.values():
        out += ['', f'## {t["title"]}', '', *([t['note'], ''] if t['note'] else []), '| '+' | '.join([*t['header'], 'Passou'])+' |', '|'+' --- |'*(len(t['header'])+1)]
        out += ['| '+' | '.join([*row[:-1], word[row[-1]]])+' |' for row in t['rows']]
    out += ['', 'Fatiamento, impressão, conectores, folgas e resistência não foram avaliados aqui.', '']
    REPORT.write_text('\n'.join(out), encoding='utf-8')
    for b in bad:
        print('FALHA:', b)
    for m in marked:
        print('MARCADO:', m)
    print('FALHAS:', len(bad), 'MARCADOS:', len(marked))
    sys.exit(bool(bad))


if __name__ == '__main__':
    if '--' in sys.argv:
        part(*sys.argv[sys.argv.index('--')+1:])
    else:
        main()
