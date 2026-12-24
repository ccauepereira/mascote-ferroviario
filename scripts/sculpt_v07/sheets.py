"""Pranchas V6 × V7 em inspection/sculpt_v07/. Requer Pillow. Só usa renders do modelo.

python3 scripts/sculpt_v07/sheets.py <pasta da V6> <pasta da V7>

As duas pastas saem de render.py, com a mesma argila, luz e câmeras.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'inspection/sculpt_v07'
FOLDERS = (('V6', Path(sys.argv[1])), ('V7', Path(sys.argv[2])))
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


sheet('v6_v7_geral', ['01_frontal', '02_traseira', '03_lateral_esquerda', '04_lateral_direita'], 480, 540)
sheet('v6_v7_tres_quartos', ['05_tres_quartos', '30_tres_quartos_costas'], 640, 720)
sheet('v6_v7_bracos', ['31_ombros_e_bracos', '32_bracos_costas', '33_mao_frente', '34_mao_dentro'], 500, 500)
sheet('v6_v7_pernas', ['35_quadriceps_e_joelhos', '36_panturrilhas_e_meioes', '37_chuteiras'], 560, 560)
sheet('v6_v7_cauda_e_tronco', ['38_insercao_da_cauda', '39_cauda_perfil', '40_tronco_e_cintura', '41_cintura_costas'], 500, 500)
