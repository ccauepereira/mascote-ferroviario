"""Contornos do corpo lidos da REF-002 e da REF-003 → engineering/measurements/body_contours_2d.csv

python3 scripts/sculpt_v07/contours.py      (precisa de Pillow e das imagens em references/private/)

Cada ponto foi lido à mão em recorte com grade e depois levado à borda mais forte da imagem, na
normal do contorno. O lado oposto parte do espelho da leitura e é ajustado na própria imagem. Pontos
encobertos (`o`) ou nas travas (`t`, UD-008) fecham o polígono, mas não entram nas medidas. As
imagens são privadas; só as coordenadas são publicadas, como estimativa (`reference_estimate`).
"""
import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME = 'engineering/measurements/body_contours_2d.csv'
HEADER = ['point_id', 'group', 'region_id', 'ref_id', 'view', 'order', 'x_px', 'y_px', 'image_width', 'image_height',
          'source_type', 'method', 'confidence', 'status', 'landmark_id', 'notes']
REGION = {'camisa': 'CLOTH-SHIRT', 'braco': 'ARM-UPPER', 'short': 'CLOTH-SHORTS', 'perna': 'LEG-KNEE',
          'meiao': 'CLOTH-SOCKS', 'chuteira': 'CLEAT', 'cauda': 'TAIL'}

FRONT = {
 'camisa': '345,300 345,307 347,321 356,348 375,375 402,400 438,416 475,426 505,430 | 505,810 460,808 400,803 326,792 327,785 '
           '321,770 326,740 321,730 317,700 305,670 290,645 280,620 278,617 240,605 200,590 160,575 127,557 129,546 138,530 '
           '147,516 157,503 155,485 155,462 161,439 170,421 184,398 202,380 220,370 252,360 279,350 302,337 329,319',
 'braco': '127,557 160,575 200,590 240,605 278,617 270,640 257,660 245,680 247,705 242,740 230,770 202,797 194,820 191,832 '
          '210,845 225,857 232,875 242,892 246,907 242,925 237,942 225,950 216,947 212,962 205,977 187,987 170,996 145,990 '
          '120,977 107,960 100,925 92,880 85,850 84,820 81,790 76,760 76,740 82,710 88,675 91,655 102,635 119,617 125,585',
 'short': '326,792 400,803 460,808 505,810 | 505,970 502,972 494,1019 483,1058 475,1092 458,1097 413,1099 352,1097 302,1087 263,1074 '
          '251,1060 258,1013 272,947 286,899 308,861 319,822 326,811',
 'perna': '272,1077 302,1087 352,1097 413,1099 441,1098 433,1110 422,1124 411,1147 412,1163 414,1186 397,1199 363,1209 '
          '324,1210 286,1201 263,1188 251,1172 260,1158 274,1130 274,1102',
 'meiao': '251,1172 263,1188 286,1201 324,1210 363,1209 397,1199 414,1186 419,1194 420,1219 413,1249 402,1274 383,1299 366,1324 '
          '359,1358 358,1371 357,1380 353,1398 347,1407 337,1405 323,1397 310,1388 310,1378 305,1368 290,1363 270,1362 257,1361 '
          '255,1319 249,1280 244,1236 242,1202 247,1177',
 'chuteira': '257,1361 270,1362 290,1363 305,1368 310,1378 310,1388 323,1397 337,1405 347,1407 353,1398 357,1380 358,1371 363,1378 '
             '367,1407 370,1433 372,1460 368,1477 362,1485 360,1503t 323,1507t 300,1503t 293,1518t 240,1526t 182,1523t 175,1507t '
             '165,1497 164,1480 167,1470 177,1457 193,1447 210,1430 227,1410 233,1390 245,1383 248,1370',
}
BACK = {
 'camisa': '250,167 322,167 | 322,410 236,409 235,405 235,395 240,380 237,365 232,352 222,342 217,331 192,320 165,307 139,297 139,295 '
           '145,282 152,267 153,255 157,237 167,222 185,207 205,201 220,195 235,185 247,170',
 'braco': '140,297 165,307 192,320 218,331 207,342 198,355 197,370 194,390 185,405 174,420 171,432 180,440 190,450 195,470 191,486 '
          '182,486 180,492 172,504 160,509 145,505 132,497 122,485 120,460 119,440 116,415 113,390 115,370 120,350 130,332 137,315',
 'short': '236,409 322,410 | 322,556o 289,556 270,556 240,554 207,547 200,541 201,525 206,500 212,470 222,445 235,422',
 'perna': '208,548 240,554 270,556 289,556o 289,570o 282,585 279,600 279,613 250,611 225,608 196,601 202,592 209,575 211,560',
 'meiao': '196,601 225,608 250,611 279,613 282,620 281,635 275,650 262,665 252,680 248,695 246,716 235,712 220,715 207,725 200,725 '
          '197,710 200,700 198,680 192,655 190,635 191,615',
 'chuteira': '197,707 200,725 207,725 220,715 235,712 247,716 252,725 254,745 254,765 250,781t 162,779t 160,770 154,762 155,752 '
             '162,740 177,730 190,717',
 'cauda': '325,419 312,425 304,440 300,460 299,490 295,520 290,550 289,570 295,595 305,612 325,621 |',
}
SIDE = {
 'camisa': '735,220 745,207 775,187 815,170 840,164 875,166 885,190 895,215 900,245 900,270 897,300 890,317 880,335 872,355 863,380 '
           '867,395 865,402 840,403 755,408 704,417 702,410 700,397 697,377 693,350 690,325 688,300 689,285 695,265 702,250 715,235',
 'short': '704,417 755,408 840,403 865,402 871,417 870,422 872,435 870,455 862,475 851,485 850,500 845,535 840,550 800,546 750,548 '
          '715,552 711,525 707,500 702,470 702,450 706,435',
 'braco': '756,317 775,305 800,300 825,296 850,300 872,312 867,325 857,340 850,350 848,370 842,390 832,410 815,435 800,460 795,480 '
          '787,500 777,512 760,512 745,508 731,501 721,490 720,470 725,450 735,437 750,430 755,415 757,400 758,380 761,360 767,350 '
          '762,342 760,330',
 'perna': '727,552 750,548 800,546 832,552 824,565 822,577 832,590 840,604 800,606 775,610 750,615 742,595 735,575',
 'meiao': '750,615 775,610 800,606 840,604 845,610 848,625 846,640 840,655 831,675 826,695 826,712 822,717 815,725 800,727 785,720 '
          '775,707 765,701 765,690 760,670 752,650 748,635 748,622',
 'chuteira': '765,701 775,707 785,720 800,727 815,725 822,717 826,712 831,715 835,730 837,750 834,767 830,781t 695,781t 692,777 682,767 '
             '681,757 687,745 700,737 717,732 735,725 750,715 757,705',
 'cauda': '871,421 882,432 895,455 900,475 902,500 907,520 915,530 925,534 937,527 947,515 954,500 956,485 959,472 964,470 972,480 '
          '980,500 984,520 984,540 977,565 965,587 947,602 925,611 900,611 877,602 860,587 845,565 840,550o 850,500o 862,475o 872,435o',
}
# Vista: (referência, leituras, eixo do espelho em px, sufixo do lado lido e do espelhado)
VIEWS = {'front': ('REF-002', FRONT, 505.5, ('D', 'E')), 'back': ('REF-003', BACK, 322.5, ('E', 'D')),
         'side_left': ('REF-003', SIDE, None, ('E', None)), 'side_right': ('REF-003', SIDE, 1025.5, (None, 'D'))}
CENTRAL = {'camisa', 'short', 'cauda'}
NOTES = {('front', 'chuteira'): 'pé aberto para fora, em perspectiva', ('back', 'cauda'): 'gancho projetado para o observador',
         ('side_left', 'braco'): 'vista de perfil; parte da camisa e do short fica encoberta'}


def parse(text):
    return [(float(p.rstrip('ot').split(',')[0]), float(p.rstrip('ot').split(',')[1]),
             {'o': 'encoberto', 't': 'trava'}.get(p[-1], 'visivel')) for p in text.replace('|', ' ').split()]


def polygons():
    """(vista, grupo, lado, pontos, janela de ajuste em px, espelhado)."""
    for view, (_, table, axis, (side, mirror)) in VIEWS.items():
        for group, text in table.items():
            flip = lambda pts: [(2*axis-x, y, s) for x, y, s in pts][::-1]
            if view.startswith('side'):
                pts = parse(text)
                yield view, group, 'C' if group in CENTRAL else side or mirror, (flip(pts) if mirror else pts), 5, bool(mirror)
            elif group in CENTRAL:
                a, _, b = text.partition('|')
                a, b = parse(a), parse(b)
                # Metade lida e metade espelhada, unidas pelo eixo.
                half = b+a if b else a
                ax = 325.0 if group == 'cauda' else axis
                other = [(2*ax-x, y, s) for x, y, s in half][::-1]
                yield view, group, 'C', half+[p for p in other if abs(p[0]-ax) > 1.5], 6, False
            else:
                pts = parse(text)
                yield view, group, side, pts, 5, False
                yield view, group, mirror, flip(pts), 5, True


def snap(px, size, pts, window):
    """Leva cada ponto visível à borda mais forte na normal, a até `window` px."""
    w, h = size

    def at(x, y):
        i, j = min(max(int(x), 0), w-2), min(max(int(y), 0), h-2)
        a, b = min(max(x-i, 0), 1), min(max(y-j, 0), 1)
        return [(px[i, j][c]*(1-a)+px[i+1, j][c]*a)*(1-b)+(px[i, j+1][c]*(1-a)+px[i+1, j+1][c]*a)*b for c in range(3)]
    out = []
    for n, (x, y, status) in enumerate(pts):
        p, q = pts[n-1], pts[(n+1) % len(pts)]
        tx, ty = q[0]-p[0], q[1]-p[1]
        length = math.hypot(tx, ty) or 1
        nx, ny = ty/length, -tx/length
        best = (0, 0.0)
        if status == 'visivel':
            for k in range(-2*window, 2*window+1):
                s = k/2
                force = 0
                for along in (-1.5, 0, 1.5):
                    cx, cy = x+s*nx+along*tx/length, y+s*ny+along*ty/length
                    force += max(abs(u-v) for u, v in zip(at(cx+1.5*nx, cy+1.5*ny), at(cx-1.5*nx, cy-1.5*ny)))
                force *= 1-.5*(abs(s)/window)**2
                if force > best[0]+1e-6:
                    best = (force, s)
        out.append((x+best[1]*nx, y+best[1]*ny, status, best[0]/3, best[1]))
    return out


def main():
    from PIL import Image
    with open(ROOT/'engineering/measurements/landmarks_2d.csv', newline='', encoding='utf-8') as f:
        marks = [r for r in csv.DictReader(f)]
    rows, shifts = [], []
    images = {r: Image.open(ROOT/f'references/private/{r}.jpeg').convert('RGB') for r in ('REF-002', 'REF-003')}
    for view, group, side, pts, window, mirrored in polygons():
        ref = VIEWS[view][0]
        im = images[ref]
        for n, (x, y, status, force, shift) in enumerate(snap(im.load(), im.size, pts, window)):
            near = [m['landmark_id'] for m in marks if m['ref_id'] == ref and m['view'] == view and m['confidence'] != 'low'
                    and math.hypot(float(m['x_px'])-x, float(m['y_px'])-y) < 5]
            conf = 'low' if status != 'visivel' or force < 8 else 'medium' if mirrored or force < 25 else 'high'
            shifts.append(abs(shift))
            rows.append([f'{view.upper().replace("_", "-")}-{group.upper()}-{side}-{n:02d}', f'{group}_{side}', REGION[group], ref, view, n,
                         f'{x:.1f}', f'{y:.1f}', *im.size, 'reference_estimate',
                         ('espelho da leitura' if mirrored else 'leitura manual em grade')+' + ajuste à borda da imagem', conf, status,
                         near[0] if near else '', NOTES.get((view, group), '')])
    with open(ROOT/NAME, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerows([HEADER, *rows])
    print(f'{NAME}: {len(rows)} pontos; ajuste médio {sum(shifts)/len(shifts):.1f} px, máximo {max(shifts):.1f} px')


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    main()
