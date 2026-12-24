"""Pranchas V4 × V5 em inspection/sculpt_v05/. Requer Pillow. Só usa renders do modelo.

Os renders vêm de render_blockout_v02.py, com a mesma argila, luz e câmeras:
  blender -b <V5> -P scripts/render_blockout_v02.py -- inspection/sculpt_v05 01,02,03,04,05,06,07,08,12,13,14,15,16
  blender -b <V4> -P scripts/render_blockout_v02.py -- inspection/sculpt_v05/v4 15,16
As demais vistas da V4 são as de inspection/sculpt_v04/.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OLD, NEW = ROOT/'inspection/sculpt_v04', ROOT/'inspection/sculpt_v05'
try:
    font = ImageFont.truetype('DejaVuSans.ttf', 20)
except OSError:
    font = ImageFont.load_default()


def source(name):
    return NEW/'v4'/f'{name}.png' if name[:2] in ('15', '16') else OLD/f'{name}.png'


def sheet(target, names, w, h):
    img = Image.new('RGB', (w*len(names), 2*h+64), (32, 32, 32))
    draw = ImageDraw.Draw(img)
    for r, label in enumerate(('V4', 'V5')):
        for c, n in enumerate(names):
            y = r*(h+32)
            path = source(n) if label == 'V4' else NEW/f'{n}.png'
            draw.text((c*w+8, y+4), f'{label} · {n[3:].replace("_", " ")}', fill=(235, 235, 235), font=font)
            img.paste(Image.open(path).convert('RGB').resize((w, h), Image.LANCZOS), (c*w, y+32))
    img.save(NEW/target, optimize=True)


sheet('comparacao_geral.png', ['01_frontal', '02_traseira', '03_lateral_esquerda', '04_lateral_direita',
                               '05_tres_quartos'], 400, 450)
sheet('comparacao_cabeca.png', ['06_cabeca_frontal', '07_cabeca_lateral', '16_cabeca_lateral_direita',
                                '08_cabeca_tres_quartos', '15_cabeca_costas'], 440, 440)
sheet('comparacao_boca.png', ['12_boca_frontal', '13_boca_perfil', '14_boca_tres_quartos'], 560, 560)
