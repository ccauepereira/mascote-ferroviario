"""Cupons de folga (G3-06a): uma régua por máquina com 12 furos e três pinos. Roda dentro do Blender.

    ... -P scripts/g3/coupons.py

Linhas: pinos de 5, 8 e 10 mm. Colunas: folga de 0,2 / 0,3 / 0,4 / 0,5 mm no diâmetro, gravada ao lado de cada furo.
Os furos atravessam a régua: dá para empurrar o pino de volta. A máquina vai gravada no topo.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import build as B  # noqa: E402
import solid as K  # noqa: E402

MACHINES = {'Ender-3_V3': 'ENDER-3 V3', 'SPARKX_i7': 'SPARKX I7', 'AD5X': 'AD5X'}
SIZES, GAPS = (5, 8, 10), (.2, .3, .4, .5)
THICK, DEEP, PIN = 2.8, .5, 10.0
X = [7.5+15*k for k in range(4)]
ROWS = {10: 7.5, 8: 21.6, 5: 33.2}
WIDE, TALL = 60.0, 47.0


GLYPHS = {                                               # letras de 3 × 5 pontos, uma linha por algarismo octal
    '0': '75557', '2': '71747', '3': '71717', '4': '55711', '5': '74717', '7': '71111', ',': '00012', '-': '00700', ' ': '00000',
    'A': '75755', 'D': '65556', 'E': '74647', 'I': '72227', 'K': '55655', 'N': '75555', 'P': '75744', 'R': '75655', 'S': '74717',
    'V': '55552', 'X': '55255'}


def engrave(plate, body, x, y, dot):
    """Letras em baixo-relevo, feitas de traços com a largura de um ponto (`dot` ≥ 0,55 mm sai com bico 0,4)."""
    x -= (4*len(body)-1)*dot/2
    for n, letter in enumerate(body):
        rows = [[int(r) >> (2-k) & 1 for k in range(3)] for r in GLYPHS[letter]]
        strokes = []
        for r in range(5):                                 # traços deitados e em pé; os que se cruzam somam no vazado
            for k in range(3):
                if rows[r][k]:
                    e = k
                    while e < 2 and rows[r][e+1]:
                        e += 1
                    if e > k and (k == 0 or not rows[r][k-1]):
                        strokes.append((k, e, r, r))
                    d = r
                    while d < 4 and rows[d+1][k]:
                        d += 1
                    if d > r and (r == 0 or not rows[r-1][k]):
                        strokes.append((k, k, r, d))
                    if not any(0 <= a < 5 and 0 <= b < 3 and rows[a][b] for a, b in ((r-1, k), (r+1, k), (r, k-1), (r, k+1))):
                        strokes.append((k, k, r, r))
        for a, b, c, d in strokes:
            box = ((b-a+1.06)*dot, (d-c+1.02)*dot, 2*DEEP)        # medidas diferentes: nenhuma face coplanar no cruzamento
            plate = K.minus(plate, K.box((x+(4*n+(a+b+1)/2)*dot, y+(2.5-(c+d+1)/2)*dot, THICK), box))
    return plate


def main():
    plate = K.box((WIDE/2, TALL/2, THICK/2), (WIDE, TALL, THICK))
    for size in SIZES:
        for x, gap in zip(X, GAPS):
            s = size+gap
            plate = K.minus(plate, K.box((x, ROWS[size], THICK/2), (s, s, THICK+2)))
            plate = engrave(plate, f'{gap:.1f}'.replace('.', ','), x, ROWS[size]+size/2+2.4, .6)
    for name, label in MACHINES.items():
        solids = [engrave(plate, label, WIDE/2, 43, .75)]
        at = 0
        for size in SIZES:                                 # pinos deitados, ao lado
            solids.append(K.box((at+size/2, TALL+4+PIN/2, size/2), (size, PIN, size)))
            at += size+4
        B.keep('cupom_'+name, K.merge(*solids), 'qualquer')


if __name__ == '__main__':
    main()
