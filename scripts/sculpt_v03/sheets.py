"""Pranchas V2 × V3 em inspection/sculpt_v03/. Requer Pillow.

Os renders vêm de render_blockout_v02.py aplicado à V3, com a argila, a luz e as
câmeras da V2: blender -b <V3> -P scripts/render_blockout_v02.py -- inspection/sculpt_v03
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OLD, NEW = ROOT/'inspection/blockout_v02', ROOT/'inspection/sculpt_v03'
try:
    font = ImageFont.truetype('DejaVuSans.ttf', 20)
except OSError:
    font = ImageFont.load_default()


def sheet(target, names, w, h):
    img = Image.new('RGB', (w*len(names), 2*h+64), (32, 32, 32))
    draw = ImageDraw.Draw(img)
    for r, (label, folder) in enumerate((('V2', OLD), ('V3', NEW))):
        for c, n in enumerate(names):
            y = r*(h+32)
            draw.text((c*w+8, y+4), f'{label} · {n[3:].replace("_", " ")}', fill=(235, 235, 235), font=font)
            img.paste(Image.open(folder/f'{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (c*w, y+32))
    img.save(NEW/target, optimize=True)


sheet('comparacao_geral.png', ['01_frontal', '02_traseira', '03_lateral_esquerda', '04_lateral_direita',
                               '05_tres_quartos'], 400, 450)
sheet('comparacao_cabeca.png', ['06_cabeca_frontal', '07_cabeca_lateral', '08_cabeca_tres_quartos'], 560, 560)
