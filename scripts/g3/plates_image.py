"""Desenho das mesas do 3MF mestre, vistas de cima, lido do próprio 3MF (Pillow). As peças que levam o escudo do clube
(topo da base e plaquinhas) saem só como silhueta, porque a imagem é pública.

    G3_CACHE=<pasta> python3 scripts/g3/plates_image.py inspection/g3_v02/mesas.jpg
"""
import json
import re
import sys
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image, ImageDraw, ImageFont

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import project as P  # noqa: E402

PX = 3
font = lambda n: ImageFont.truetype('DejaVuSans-Bold.ttf', n)


def draw(k):
    plate = json.loads(P.LIST.read_text(encoding='utf-8'))['mesas'][k]
    tone = {n: tuple(int(P.HEX[c][i:i+2], 16) for i in (1, 3, 5)) for c, n in P.SLOTS.items()}
    faces = []
    with zipfile.ZipFile(P.OUT) as z:
        root = ElementTree.fromstring(z.read('3D/3dmodel.model'))
        config = ElementTree.fromstring(z.read('Metadata/model_settings.config'))
        own = {m.get('value') for i in config.findall('plate')[k].findall('model_instance') for m in i if m.get('key') == 'object_id'}
        slot = {p.get('id'): int(next(m.get('value') for m in p if m.get('key') == 'extruder')) for p in config.iter('part')}
        names = {o.get('id'): o.find('metadata').get('value') for o in config.findall('object')}
        place = {i.get('objectid'): list(map(float, i.get('transform').split()))[9:] for i in root.iter(P.CORE+'item')}
        for o in root.iter(P.CORE+'object'):
            if o.get('id') not in own:
                continue
            dx, dy, _ = place[o.get('id')]
            crest = names[o.get('id')].startswith(('base_topo', 'plaquinha'))
            dx, dy = dx % P.STRIDE, dy % P.STRIDE
            raw = z.read(next(o.iter(P.CORE+'component')).get(P.PROD+'path').lstrip('/'))
            for block in raw.split(b'<object id="')[1:]:
                color = (120, 128, 132) if crest else tone[slot[block[:block.index(b'"')].decode()]]
                v = [tuple(map(float, m.groups())) for m in P.VERTEX.finditer(block)]
                for m in P.TRIANGLE.finditer(block):
                    a, b, c = (v[int(i)] for i in m.groups())
                    e, f = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
                    n = e[1]*f[2]-e[2]*f[1], e[2]*f[0]-e[0]*f[2], e[0]*f[1]-e[1]*f[0]
                    if n[2] <= 0:
                        continue
                    size = (n[0]**2+n[1]**2+n[2]**2)**.5
                    light = .45+.55*max(0, (.35*n[0]+.3*n[1]+.89*n[2])/size)
                    faces.append((a[2]+b[2]+c[2], [((p[0]+dx)*PX, (P.BED-p[1]-dy)*PX) for p in (a, b, c)],
                                  tuple(min(255, int(28+t*light)) for t in color)))
    im = Image.new('RGB', (P.BED*PX, P.BED*PX+46), 'white')
    bed = Image.new('RGB', (P.BED*PX, P.BED*PX), (176, 196, 206))
    pen = ImageDraw.Draw(bed)
    for g in range(0, P.BED, 20):
        pen.line([(g*PX, 0), (g*PX, P.BED*PX)], (164, 184, 194))
        pen.line([(0, g*PX), (P.BED*PX, g*PX)], (164, 184, 194))
    for _, pts, c in sorted(faces, key=lambda f: f[0]):
        pen.polygon(pts, c)
    im.paste(bed, (0, 46))
    title = re.sub(' - ', ' · ', plate['nome'])
    size = 22
    while font(size).getlength(title) > P.BED*PX-12:
        size -= 1
    ImageDraw.Draw(im).text((6, 10), title, 'black', font(size))
    return im


if __name__ == '__main__':
    with ProcessPoolExecutor(3) as pool:
        tiles = list(pool.map(draw, range(len(P.PLATES))))
    cols = 4
    w, h = tiles[0].size
    rows = -(-len(tiles)//cols)
    sheet = Image.new('RGB', ((w+14)*cols, (h+14)*rows), 'white')
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols)*(w+14)+7, (i//cols)*(h+14)+7))
    out = Path(sys.argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.resize((sheet.width*2//3, sheet.height*2//3), Image.LANCZOS).save(out, quality=88)
    print(out, sheet.size)
