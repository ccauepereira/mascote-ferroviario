"""Projeções ortográficas das malhas e comparação com os contornos das referências (Pillow, sem Blender).

A malha e a referência viram o mesmo tipo de dado: uma máscara com a região visível em cada pixel,
em mm. O contorno de cada região sai dessas máscaras, então a oclusão vale igual para as duas.
Alinhamento, sem deformar nada: escala única por referência (figura de 188 mm da sola à nadadeira),
eixo sagital na frente e nas costas, e no perfil o focinho e a nuca aprovados na V5.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTOURS = 'engineering/measurements/body_contours_2d.csv'
# px por mm, linha da sola, coluna de referência, coordenada nessa coluna, sinal
FRAME = {'front': (1510/188, 1522, 505.5, 0, -1), 'back': (763/188, 781, 322.5, 0, 1),
         'side_left': (763/188, 781, 612, 39.7, -1), 'side_right': (763/188, 781, 1439, 39.7, 1)}
S = 4                                        # pixels da máscara por mm
W, H, U0, Z1 = 128*S, 196*S, 64, 202         # janela em mm: u de -64 a 64, z de 6 a 202
GROUPS = ['camisa_C', 'braco_D', 'braco_E', 'short_C', 'perna_D', 'perna_E', 'meiao_D', 'meiao_E', 'chuteira_D', 'chuteira_E', 'cauda_C']
CODE = {g: i+1 for i, g in enumerate(GROUPS)}
OTHER = 100
OBJECTS = {'Camisa • caixa torácica': 'camisa_C', 'Shorts • pelve e coxas': 'short_C', 'Cauda': 'cauda_C',
           **{f'{o} {s}': f'{g}_{s}' for s in 'DE' for o, g in (('Braço', 'braco'), ('Punho fechado', 'braco'), ('Perna', 'perna'),
                                                               ('Meião', 'meiao'), ('Chuteira', 'chuteira'))}}
ORDER = {'front': ['perna', 'meiao', 'chuteira', 'short', 'camisa', 'braco'],
         'back': ['perna', 'meiao', 'chuteira', 'short', 'camisa', 'braco', 'cauda'],
         'side_left': ['cauda', 'perna', 'meiao', 'chuteira', 'short', 'camisa', 'braco'],
         'side_right': ['cauda', 'perna', 'meiao', 'chuteira', 'short', 'camisa', 'braco']}
# Bordas que pertencem a quem passa na frente e não medem a região de trás.
HIDDEN = {'side': {('camisa', 'braco'), ('short', 'braco'), ('cauda', 'short')}, 'back': {('short', 'cauda')}, 'front': set()}
SIDE_SEEN = {'side_left': 'E', 'side_right': 'D'}
# (região da tabela, grupo, filtro em mm, vistas). u = horizontal da vista, z = altura.
ZONES = [
    ('Ombros e mangas', 'camisa', lambda v, u, z: v in ('front', 'back') and abs(u) > 27, 1.5),
    ('Tronco', 'camisa', lambda v, u, z: v.startswith('side') or abs(u) <= 27, 1.5),
    ('Braços', 'braco', lambda v, u, z: z >= 116, 1.5),
    ('Antebraços', 'braco', lambda v, u, z: 97 <= z < 116, 1.5),
    ('Mãos', 'braco', lambda v, u, z: z < 97, 1.5),
    ('Short', 'short', lambda v, u, z: True, 1.5),
    ('Coxas e joelhos', 'perna', lambda v, u, z: True, 1.5),
    ('Panturrilhas (meião)', 'meiao', lambda v, u, z: z >= 36, 1.5),
    ('Tornozelos (meião)', 'meiao', lambda v, u, z: z < 36, 1.5),
    ('Chuteiras', 'chuteira', lambda v, u, z: z > 15.8, 1.5),
    ('Cauda', 'cauda', lambda v, u, z: v != 'front', 1.5)]


def to_mm(view, x, y):
    k, sole, x0, m0, sign = FRAME[view]
    return m0+sign*(x-x0)/k, 12+(sole-y)/k


def pixel(view, u, z):
    """Frente: X+ à esquerda. Costas: X+ à direita. Perfil esquerdo: Y+ à esquerda. Direito: à direita."""
    return ((u if view in ('back', 'side_right') else -u)+U0)*S, (Z1-z)*S


def reference(root=ROOT):
    """{vista: {grupo: [(u, z, estado)]}} em mm."""
    out = {}
    with open(Path(root)/CONTOURS, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            u, z = to_mm(r['view'], float(r['x_px']), float(r['y_px']))
            out.setdefault(r['view'], {}).setdefault(r['group'], []).append((u, z, r['status']))
    return out


def reference_mask(view, polygons):
    from PIL import Image, ImageDraw
    im = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(im)
    for name in ORDER[view]:
        for g, pts in polygons.items():
            if g.split('_')[0] == name:
                d.polygon([pixel(view, u, z) for u, z, _ in pts], fill=CODE[g])
    return im


def project(view, meshes, shade=None):
    """Máscara de regiões da malha: pinta do fundo para a frente. `shade` pinta luz em vez de região."""
    from PIL import Image, ImageDraw
    todo = []
    for name, (verts, faces) in meshes.items():
        code = CODE.get(OBJECTS.get(name), OTHER)
        near = {'front': 1, 'back': -1, 'side_left': -1, 'side_right': 1}[view]
        axis, other = (1, 0) if view in ('front', 'back') else (0, 1)
        flat = [pixel(view, v[other], v[2]) for v in verts]
        for f in faces:
            a, b, c = flat[f[0]], flat[f[1]], flat[f[2]]
            if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) > 0 and len(f) == 3:
                continue
            todo.append((near*sum(verts[i][axis] for i in f)/len(f), code if shade is None else shade(verts, f, view), f, flat))
    todo.sort(key=lambda t: t[0])
    im = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(im)
    for _, value, f, flat in todo:
        d.polygon([flat[i] for i in f], fill=value, outline=value)
    return im


def outline(im, view):
    """{grupo: [(u, z)]}: borda visível de cada região, sem as bordas que pertencem a quem está na frente."""
    px, out = im.load(), {}
    names = {c: g for g, c in CODE.items()}
    for y in range(1, H-1):
        for x in range(1, W-1):
            c = px[x, y]
            if not c or c == OTHER:
                continue
            g = names[c]
            if view in SIDE_SEEN and g[-1] in 'DE' and g[-1] != SIDE_SEEN[view]:
                continue
            for q in (px[x+1, y], px[x-1, y], px[x, y+1], px[x, y-1]):
                if q == c:
                    continue
                if q in names and (g.split('_')[0], names[q].split('_')[0]) in HIDDEN[view.split('_')[0]]:
                    continue
                u = ((x+.5)/S-U0)*(1 if view in ('back', 'side_right') else -1)
                out.setdefault(g, []).append((u, Z1-(y+.5)/S))
                break
    return out


def skipped(polygons):
    """Trechos da referência fechados por ponto encoberto ou trava, por grupo."""
    out = {}
    for g, pts in polygons.items():
        for p, q in zip(pts, pts[1:]+pts[:1]):
            if p[2] != 'visivel' or q[2] != 'visivel':
                out.setdefault(g, []).append((p, q))
    return out


def to_segment(p, a, b):
    vx, vy = b[0]-a[0], b[1]-a[1]
    t = max(0, min(1, ((p[0]-a[0])*vx+(p[1]-a[1])*vy)/(vx*vx+vy*vy or 1e-9)))
    return math.hypot(p[0]-a[0]-t*vx, p[1]-a[1]-t*vy)


def nearest(points, cloud, cell=2.0):
    grid = {}
    for p in cloud:
        grid.setdefault((int(p[0]//cell), int(p[1]//cell)), []).append(p)
    out = []
    for p in points:
        i, j, best, r = int(p[0]//cell), int(p[1]//cell), 1e9, 0
        while best > (r-1)*cell and r < 40:
            for a in range(i-r, i+r+1):
                for b in range(j-r, j+r+1) if a in (i-r, i+r) else (j-r, j+r):
                    for q in grid.get((a, b), ()):
                        d = math.hypot(p[0]-q[0], p[1]-q[1])
                        best = d if d < best else best
            r += 1
        out.append((best, p))
    return out


def compare(view, meshes, polygons):
    """{região: [(distância, u, z, vista)]} nas duas direções, e a máscara da malha."""
    mask = project(view, meshes)
    model, ref = outline(mask, view), outline(reference_mask(view, polygons), view)
    skip, out = skipped(polygons), {}
    for g, pts in ref.items():
        got = model.get(g, [])
        if not got:
            continue
        pts = [p for p in pts if not any(to_segment(p, a, b) < .5 for a, b in skip.get(g, ()))]
        pairs = [('ref', x) for x in nearest(pts[::2], got)]+[('malha', x) for x in nearest(got[::2], pts)]
        for zone, name, keep, _ in ZONES:
            if g.split('_')[0] == name:
                out.setdefault(zone, []).extend((d, p[0], p[1], view, g, who) for who, (d, p) in pairs if keep(view, *p))
    return out, mask


def _one(args):
    import pickle
    view, source, polygons = args
    meshes = pickle.loads(Path(source).read_bytes())
    return view, compare(view, meshes, polygons)


def compare_all(source, root=ROOT, workers=4):
    """Compara as quatro vistas em paralelo. `source` é um pickle {objeto: (vértices, faces)}."""
    import multiprocessing as mp
    ref = reference(root)
    with mp.get_context('fork').Pool(workers) as pool:
        got = dict(pool.map(_one, [(v, str(source), ref[v]) for v in FRAME]))
    zones = {}
    for view in FRAME:
        for zone, rows in got[view][0].items():
            zones.setdefault(zone, []).extend(rows)
    return zones, {v: got[v][1] for v in FRAME}


def summary(rows):
    ds = sorted(r[0] for r in rows)
    return sum(ds)/len(ds), ds[int(.95*(len(ds)-1))], ds[-1]
