"""Pranchas V7.2 × V8 de cada fase, a partir dos PNG do sculpt_v07/render.py.

python3 scripts/sculpt_v08/sheets.py <renders V7.2> <renders V8> <fase A|B|C|D> [pasta de saída]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
CLOSES = {'A': ('maos', ('50', '51', '52', '53')), 'B': ('bracos', ('54', '55', '56', '57')),
          'C': ('pernas', ('58', '59')), 'D': ('tronco', ('60', '61'))}
VIEWS = ('01', '02', '03', '04', '05')


def font(size):
    for name in ('DejaVuSans.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def sheet(folders, codes, width, out):
    """Linha de cima a V7.2, linha de baixo a V8."""
    files = [[next(Path(d).glob(f'{c}_*.png')) for c in codes] for d in folders]
    first = Image.open(files[0][0])
    height = round(width*first.height/first.width)
    bar, head = 30, font(18)
    page = Image.new('RGB', (width*len(codes), (height+bar)*2), (32, 32, 32))
    draw = ImageDraw.Draw(page)
    for row, (label, line) in enumerate(zip(('V7.2', 'V8'), files)):
        for col, path in enumerate(line):
            x, y = col*width, row*(height+bar)
            draw.text((x+8, y+5), f'{label} · {path.stem[3:].replace("_", " ")}', font=head, fill=(235, 235, 235))
            page.paste(Image.open(path).convert('RGB').resize((width, height), Image.LANCZOS), (x, y+bar))
    page.save(out, optimize=True)


if __name__ == '__main__':
    before, after, phase = sys.argv[1:4]
    folder = Path(sys.argv[4]) if len(sys.argv) > 4 else ROOT/'inspection/sculpt_v08'
    folder.mkdir(parents=True, exist_ok=True)
    name, codes = CLOSES[phase]
    sheet((before, after), VIEWS, 360, folder/f'fase_{phase.lower()}_geral.png')
    sheet((before, after), codes, 500, folder/f'fase_{phase.lower()}_{name}.png')
