"""Sobreposição privada V9 × REF-002/003: grava só em references/private/ (UD-014), nunca no repositório público.

python3 scripts/sculpt_v09/overlay.py [pasta dos renders]      usa os renders 01 a 04 de inspection/sculpt_v09
Cada folha traz a referência, a mistura meio a meio e a V9, na mesma escala.
"""
import sys
from pathlib import Path

from PIL import Image

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'scripts/sculpt_v07'))
import project as P  # noqa: E402

OUT = ROOT/'references/private/sculpt_v09'
# vista: (render, centro horizontal em mm, lado para onde u cresce na imagem do render)
VIEWS = {'front': ('01_frente', 0, -1), 'back': ('02_costas', 0, 1), 'side_left': ('03_perfil_esquerdo', 6, -1), 'side_right': ('04_perfil_direito', 6, 1)}
SPAN, MIDDLE = 172, 100                                    # largura do render em mm e altura do centro (render.py)

if __name__ == '__main__':
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/'inspection/sculpt_v09'
    OUT.mkdir(parents=True, exist_ok=True)
    for view, (name, center, side) in VIEWS.items():
        ours = Image.open(folder/(name+'.png')).convert('RGB')
        w, h = ours.size
        mm = SPAN/w
        ref = Image.open(ROOT/'references/private'/('REF-002.jpeg' if view == 'front' else 'REF-003.jpeg')).convert('RGB')
        k, sole, x0, m0, sg = P.FRAME[view]
        # pixel do render → pixel da referência
        a = side*mm*k/sg
        c = x0+(center-side*w/2*mm-m0)*k/sg
        e, f = mm*k, sole-(MIDDLE+h/2*mm-12)*k
        same = ref.transform(ours.size, Image.AFFINE, (a, 0, c, 0, e, f), Image.BICUBIC)
        sheet = Image.new('RGB', (w*3, h))
        for i, part in enumerate((same, Image.blend(same, ours, .5), ours)):
            sheet.paste(part, (i*w, 0))
        sheet.save(OUT/f'sobreposicao_{view}.png')
        print(OUT/f'sobreposicao_{view}.png', 'espelhado' if a < 0 else '')
