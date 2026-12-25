"""Pranchas do G3 (Pillow, fora do Blender): V9.1 ao lado da montagem, e a explodida.

    python3 scripts/g3/sheets.py <renders da V9.1> <renders do G3> <saída>
"""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

old, new, out = map(Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
font = ImageFont.truetype('DejaVuSans-Bold.ttf', 22)
PAIRS = {'montada_frente_e_costas': ['01_frente', '02_costas'], 'montada_tres_quartos': ['05_tres_quartos'], 'montada_boca_e_escudo': ['75_gola', '70_escudo_do_peito']}
for name, views in PAIRS.items():
    tiles = [(f'{who} · {v[3:].replace("_", " ")}', Image.open(folder/(v+'.png')).convert('RGB')) for v in views for who, folder in (('V9.1', old), ('G3 montado', new))]
    w, h = tiles[0][1].size
    sheet = Image.new('RGB', (w*len(tiles), h+44), 'white')
    draw = ImageDraw.Draw(sheet)
    for i, (label, im) in enumerate(tiles):
        sheet.paste(im, (w*i, 44))
        draw.text((w*i+12, 9), label, 'black', font)
    sheet.save(out/(name+'.jpg'), quality=88)
    for v in views:
        a, b = (Image.open(f/(v+'.png')).convert('L') for f in (old, new))
        d = ImageChops.difference(a, b).histogram()
        print(v, 'pixels com diferença > 40:', sum(d[41:]), 'de', w*h)
