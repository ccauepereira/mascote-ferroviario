"""Junta renders em pranchas. python3 scripts/parts_01/sheets.py <saída.png> <colunas> <altura em px> <imagens...>"""
import sys

from PIL import Image

out, cols, h, files = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
ims = [Image.open(f).convert('RGB') for f in files]
ims = [i.resize((round(i.width*h/i.height), h), Image.LANCZOS) for i in ims]
rows = [ims[i:i+cols] for i in range(0, len(ims), cols)]
sheet = Image.new('RGB', (max(sum(i.width for i in r) for r in rows), h*len(rows)), 'white')
for n, r in enumerate(rows):
    x = 0
    for i in r:
        sheet.paste(i, (x, n*h))
        x += i.width
sheet.save(out, optimize=True)
