"""Pranchas V1 × V2. Requer Pillow. python3 scripts/compare_v01_v02.py <renders V1>

Os renders da V1 vêm de render_blockout_v02.py aplicado ao BLEND da V1, para
que argila, luz, câmera e enquadramento sejam os mesmos nas duas versões.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
old, new = Path(sys.argv[1]), ROOT/'inspection/blockout_v02'
try:
    font = ImageFont.truetype('DejaVuSans.ttf', 20)
except OSError:
    font = ImageFont.load_default()


def sheet(target, names, w, h):
    img = Image.new('RGB', (w*len(names), 2*h+64), (32, 32, 32))
    draw = ImageDraw.Draw(img)
    for r, (label, folder) in enumerate((('V1', old), ('V2', new))):
        for c, n in enumerate(names):
            y = r*(h+32)
            draw.text((c*w+8, y+4), f'{label} · {n[3:].replace("_", " ")}', fill=(235, 235, 235), font=font)
            img.paste(Image.open(folder/f'{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (c*w, y+32))
    img.save(new/target, optimize=True)


names = sorted(p.stem for p in new.glob('[01][0-9]_*.png') if 'comparacao' not in p.stem)
sheet('comparacao_geral.png', names[:5], 400, 450)
sheet('comparacao_cabeca.png', names[5:8], 560, 560)
sheet('comparacao_anatomia.png', names[8:11], 560, 560)
