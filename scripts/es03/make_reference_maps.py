"""Gera mapas anotados das referências, para uso PRIVADO (fora do repositório).

python3 scripts/es03/make_reference_maps.py --refs <pasta com as referências> --out <pasta fora do repo>

As referências são localizadas pelo SHA-256 registrado em master_spec.json.
Só recorta, amplia e desenha marcações; não altera o conteúdo das imagens.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
BOX, MARK = (0, 110, 200), (230, 0, 190)
# mapa: (referência, recorte, escala, regiões)
MAPS = {
    'cabeca_frontal': ('REF-002', (330, 0, 700, 450), 3, ['HEAD-CRANIUM', 'HEAD-FIN', 'HEAD-BROW', 'HEAD-EYE', 'HEAD-SNOUT', 'NECK']),
    'mandibula_dentes': ('REF-002', (330, 180, 700, 450), 3, ['HEAD-JAW', 'HEAD-MOUTH', 'HEAD-TEETH']),
    'cabeca_perfil': ('REF-003', (590, 0, 910, 240), 4, ['HEAD-FIN', 'HEAD-SNOUT', 'HEAD-JAW', 'HEAD-TEETH', 'NECK']),
    'bracos': ('REF-002', (60, 420, 330, 840), 2, ['ARM-SHOULDER', 'ARM-UPPER', 'ARM-FOREARM']),
    'maos': ('REF-002', (60, 780, 300, 1010), 3, ['HAND']),
    'pernas': ('REF-002', (200, 1040, 460, 1390), 3, ['LEG-THIGH', 'LEG-KNEE', 'LEG-CALF']),
    'roupas': ('REF-002', (130, 400, 880, 1400), 1, ['CLOTH-SHIRT', 'CLOTH-SHORTS', 'CLOTH-SOCKS', 'EMBLEM']),
    'chuteiras': ('REF-002', (140, 1340, 400, 1536), 4, ['CLEAT']),
    'cauda_frontal': ('REF-002', (680, 950, 960, 1360), 2, ['TAIL']),
    'perfil_corpo': ('REF-003', (600, 260, 1000, 800), 2, ['ARM-UPPER', 'ARM-FOREARM', 'HAND', 'LEG-KNEE', 'LEG-CALF', 'CLEAT', 'TAIL']),
    'traseira': ('REF-003', (90, 0, 550, 800), 2, ['HEAD-FIN', 'ARM-UPPER', 'TAIL', 'LEG-CALF']),
    'prancha_identidade': ('REF-001', (0, 0, 546, 450), 2, ['BASE', 'EMBLEM', 'TAIL']),
}


def read(name):
    with open(ROOT/'engineering/measurements'/name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


# comparação: (referência, recorte da figura inteira, render da V2)
COMPARE = {
    'frontal': ('REF-002', (40, 0, 985, 1536), '01_frontal'),
    'perfil': ('REF-003', (590, 0, 1000, 800), '03_lateral_esquerda'),
    'traseira': ('REF-003', (90, 0, 550, 800), '02_traseira'),
}


def compare(out, found, font):
    """Referência e render da V2 lado a lado, na mesma altura; sem sobreposição."""
    for name, (ref, crop, render) in COMPARE.items():
        if ref not in found:
            continue
        left = Image.open(found[ref]).convert('RGB').crop(crop)
        left = left.resize((round(left.width*1000/left.height), 1000), Image.LANCZOS)
        right = Image.open(ROOT/f'inspection/blockout_v02/{render}.png').convert('RGB')
        right = right.resize((round(right.width*1000/right.height), 1000), Image.LANCZOS)
        sheet = Image.new('RGB', (left.width+right.width+10, 1030), (255, 255, 255))
        sheet.paste(left, (0, 30))
        sheet.paste(right, (left.width+10, 30))
        d = ImageDraw.Draw(sheet)
        d.text((6, 6), ref, font=font, fill=(0, 0, 0))
        d.text((left.width+16, 6), 'V2 atual', font=font, fill=(0, 0, 0))
        sheet.save(out/f'comparacao_{name}.png')
        print('comparação', name, sheet.size)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--refs', required=True, type=Path)
    ap.add_argument('--out', required=True, type=Path)
    args = ap.parse_args()
    out = args.out.resolve()
    if out == ROOT or ROOT in out.parents:
        raise SystemExit('Os mapas contêm referências privadas: use uma pasta fora do repositório.')
    spec = json.loads((ROOT/'engineering/specifications/master_spec.json').read_text(encoding='utf-8'))
    wanted = {r['sha256']: r['id'] for r in spec['references'] if r['sha256']}
    found = {}
    for p in sorted(args.refs.iterdir()):
        if p.is_file():
            ref = wanted.get(hashlib.sha256(p.read_bytes()).hexdigest())
            if ref:
                found[ref] = p
    marks, boxes = read('landmarks_2d.csv'), read('region_boxes_2d.csv')
    out.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default(size=15)
    for name, (ref, crop, scale, regions) in MAPS.items():
        if ref not in found:
            print('PENDENTE', name, ': referência', ref, 'não encontrada')
            continue
        im = Image.open(found[ref]).convert('RGB').crop(crop)
        im = im.resize((im.width*scale, im.height*scale), Image.LANCZOS)
        d = ImageDraw.Draw(im)

        def to(x, y):
            return (float(x)-crop[0])*scale, (float(y)-crop[1])*scale

        def label(pos, text, color):
            x = min(max(pos[0], 0), im.width-d.textlength(text, font=font)-4)
            y = min(max(pos[1], 0), im.height-18)
            d.rectangle(d.textbbox((x+2, y+1), text, font=font), fill=(255, 255, 255))
            d.text((x+2, y+1), text, font=font, fill=color)

        for b in boxes:
            if b['ref_id'] == ref and b['region_id'] in regions:
                a, z = to(b['x0_px'], b['y0_px']), to(b['x1_px'], b['y1_px'])
                if z[0] > 0 and a[0] < im.width and z[1] > 0 and a[1] < im.height:
                    d.rectangle([a, z], outline=BOX, width=2)
                    label(a, b['region_id'], BOX)
        for m in marks:
            x, y = to(m['x_px'], m['y_px'])
            if m['ref_id'] == ref and m['region_id'] in regions and 0 <= x < im.width and 0 <= y < im.height:
                d.ellipse([x-4, y-4, x+4, y+4], outline=MARK, width=2)
                label((x+5, y-8), m['landmark_id'], MARK)
        im.save(out/f'mapa_{name}.png')
        print('mapa', name, im.size)
    compare(out, found, font)


if __name__ == '__main__':
    main()
