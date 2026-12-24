"""Pranchas V5 × V6 de cada fase em inspection/sculpt_v06/. Requer Pillow. Só usa renders do modelo.

python3 scripts/sculpt_v06/sheets.py <pasta da V5> <pasta da V6> <fase>

As duas pastas saem de render_blockout_v02.py, com a mesma argila, luz e câmeras.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OLD, NEW, PHASE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
OUT = ROOT/'inspection/sculpt_v06'
try:
    font = ImageFont.truetype('DejaVuSans.ttf', 20)
except OSError:
    font = ImageFont.load_default()


def sheet(target, names, w, h):
    img = Image.new('RGB', (w*len(names), 2*h+64), (32, 32, 32))
    draw = ImageDraw.Draw(img)
    for r, (label, folder) in enumerate((('V5', OLD), (f'V6 fase {PHASE}', NEW))):
        for c, n in enumerate(names):
            y = r*(h+32)
            draw.text((c*w+8, y+4), f'{label} · {n[3:].replace("_", " ")}', fill=(235, 235, 235), font=font)
            img.paste(Image.open(folder/f'{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (c*w, y+32))
    img.save(OUT/f'fase_{PHASE}_{target}.png', optimize=True)


sheet('geral', ['01_frontal', '02_traseira', '03_lateral_esquerda', '04_lateral_direita', '05_tres_quartos'], 400, 450)
sheet('cabeca', ['06_cabeca_frontal', '07_cabeca_lateral', '16_cabeca_lateral_direita', '08_cabeca_tres_quartos',
                 '23_cabeca_tres_quartos_direita', '15_cabeca_costas'], 440, 440)
sheet('olhos_e_focinho', ['17_olhos', '18_olho_tres_quartos', '19_focinho', '22_nadadeira'], 520, 520)
sheet('boca_e_pescoco', ['12_boca_frontal', '14_boca_tres_quartos', '20_pescoco_perfil', '21_pescoco_tres_quartos'], 520, 520)
