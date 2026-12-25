"""Pranchas V7 × V7.2 em inspection/sculpt_v07_2/. Requer Pillow. Só usa renders do modelo.

python3 scripts/sculpt_v07_2/sheets.py <pasta da V7> <pasta da V7.2>

As duas pastas saem de sculpt_v07/render.py, com a mesma argila, luz e câmeras.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'inspection/sculpt_v07_2'
FOLDERS = (('V7', Path(sys.argv[1])), ('V7.2', Path(sys.argv[2])))
OUT.mkdir(parents=True, exist_ok=True)
try:
    font = ImageFont.truetype('DejaVuSans.ttf', 20)
except OSError:
    font = ImageFont.load_default()


def sheet(target, names, w, h):
    img = Image.new('RGB', (w*len(names), 2*h+64), (32, 32, 32))
    draw = ImageDraw.Draw(img)
    for r, (label, folder) in enumerate(FOLDERS):
        for c, n in enumerate(names):
            y = r*(h+32)
            draw.text((c*w+8, y+4), f'{label} · {n[3:].replace("_", " ")}', fill=(235, 235, 235), font=font)
            img.paste(Image.open(folder/f'{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (c*w, y+32))
    img.save(OUT/f'{target}.png', optimize=True)


sheet('v7_v7_2_geral', ['01_frontal', '02_traseira', '03_lateral_esquerda', '04_lateral_direita'], 480, 540)
sheet('v7_v7_2_tres_quartos', ['05_tres_quartos', '30_tres_quartos_costas'], 640, 720)
sheet('v7_v7_2_cauda', ['38_insercao_da_cauda', '42_cauda_tres_quartos', '43_cauda_perfil_inteira'], 560, 560)
sheet('v7_v7_2_raiz', ['44_raiz_perfil', '45_raiz_costas'], 560, 560)
