"""3MF mestre do G3 (G3-08), no formato de projeto do OrcaSlicer/Bambu Studio. Python puro.

    G3_CACHE=<pasta> python3 scripts/g3/project.py gravar       references/private/g3/mascote_g3_mestre.3mf e a lista de mesas
    G3_CACHE=<pasta> python3 scripts/g3/project.py conferir     reabre o 3MF e confere peças, cores, mesas e malhas

O 3MF leva o escudo do clube e fica fora do git; para o GitHub vai só engineering/specifications/g3_plates.json.
"""
import json
import math
import os
import pickle
import re
import sys
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from xml.etree import ElementTree
from xml.sax.saxutils import quoteattr

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import ad5x  # noqa: E402

ROOT = HERE.parents[1]
CACHE = Path(os.environ['G3_CACHE'])
OUT = ROOT/'references/private/g3/mascote_g3_mestre.3mf'
LIST = ROOT/'engineering/specifications/g3_plates.json'
BED, EDGE, GAP, STRIDE = 220, 6, 7, 264                    # o Orca põe as mesas em grade, a 1,2 × o tamanho da mesa
SLOTS = {'branco': 1, 'preto': 2, 'vermelho': 3, 'cinza': 4, 'dourado': 5, 'vermelho_escuro': 6}
HEX = {'branco': '#F0EEF1', 'preto': '#0D0D0B', 'vermelho': '#DF181F', 'cinza': '#4E4E50', 'dourado': '#EEB00F', 'vermelho_escuro': '#781C1C'}
TOWER = (150, 150, BED, BED)                               # canto reservado à torre nas mesas de várias cores
ENDER, I7, AD5X = 'Ender-3 V3', 'SPARKX i7', 'AD5X'
PINS = ['pino_central', 'pino_pescoco', *[f'pino_{k}_{t}' for k in ('ombro', 'perna', 'tornozelo') for t in 'DE'],
        *[f'pino_base_{t}_{k}' for t in 'DE' for k in ('calcanhar', 'antepé')]]
PLATES = [
    ('cupom de folga', ENDER, ['cupom_Ender-3_V3']), ('cupom de folga', I7, ['cupom_SPARKX_i7']), ('cupom de folga', AD5X, ['cupom_AD5X']),
    ('cinza', ENDER, ['cabeca', 'braco_D', 'braco_E', 'perna_D', 'perna_E']),
    ('branco', ENDER, ['tronco_5_peito', 'short']),
    ('preto', ENDER, ['base_corpo', *PINS]),
    ('branco', I7, ['tronco_1_barra', 'tronco_3_meio']),
    ('preto', I7, ['tronco_2_faixa_preta', 'chuteira_D', 'chuteira_E']),
    ('vermelho', I7, ['tronco_4_faixa_vermelha']),
    ('branco, preto e vermelho', AD5X, ['base_topo']),
    ('branco, preto e vermelho', AD5X, ['meiao_D', 'meiao_E', 'punho_D', 'punho_E']),
    ('branco, preto, vermelho e dourado', AD5X, [f'plaquinha_{w}/{p}' for w in ('peito', 'short') for p in ('escudo', 'estrela_D', 'estrela_E')]),
    ('branco e vermelho-escuro', AD5X, ['arcada_superior', 'arcada_inferior', 'olho_D', 'olho_E', 'garganta', 'lingua']),
]
ANY = 'preto'                                              # cor dos cupons e dos pinos no arquivo; na prática, qualquer uma
NO_SUPPORT = ('cupom', 'pino', 'plaquinha', 'base', 'garganta', 'tronco_1', 'tronco_2')
TWO_WALLS = ('cupom', 'plaquinha', 'lingua', 'olho', 'arcada')  # as demais têm furo de pino: 3 paredes
JOINTS = json.loads((ROOT/'engineering/specifications/g3_joints.json').read_text(encoding='utf-8'))


# ------------------------------------------------------------------ peças e orientação
def unit(v):
    n = math.sqrt(sum(c*c for c in v))
    return tuple(c/n for c in v)


def upward(name):
    """Direção da peça que fica para cima na mesa (medida em reports/g3_07_08.md)."""
    pins = {p['id']: p for p in JOINTS['pins']}
    along = lambda n, s: unit([s*(b-a) for a, b in zip(pins[n]['from_mm'], pins[n]['to_mm'])])
    side = name[-1]
    if name.startswith('pino'):
        return None
    if name.startswith('braco'):
        return along('pino_ombro_'+side, 1)
    if name.startswith('punho'):
        return along('pino_ombro_'+side, -1)
    if name.startswith(('perna', 'meiao')):
        faces = json.loads((ROOT/'engineering/interfaces/body_interfaces.json').read_text(encoding='utf-8'))['interfaces']
        n = next(f for f in faces if f['interface_id'] == {'D': 'right', 'E': 'left'}[side]+'_sock_top')['normal_vector']
        return unit([c*(1 if name.startswith('perna') else -1) for c in n])
    if name.startswith('plaquinha'):
        where, part = name.split('_', 1)[1].split('/')
        key = f'escudo_{where}' if part == 'escudo' else f'estrela_{where}_{part[-1]}'
        seats = json.loads((CACHE/'meta.json').read_text(encoding='utf-8'))['assento']
        seats.update(json.loads((CACHE/'malhas_g3/assento.json').read_text(encoding='utf-8')))
        return unit(seats[key]['n'])
    if name.startswith('olho'):
        return unit((-.117 if side == 'D' else .117, .992, -.051))
    if name.startswith('garganta'):
        return 0, 1, 0
    return 0, 0, -1 if name.startswith(('arcada_superior', 'base_corpo', 'short', 'tronco_1', 'tronco_4')) else 1


def pieces_of(solid):
    v, f = solid
    root = list(range(len(v)))

    def find(i):
        while root[i] != i:
            root[i] = root[root[i]]
            i = root[i]
        return i
    for a, b, c in f:
        root[find(a)] = find(b)
        root[find(b)] = find(c)
    groups = {}
    for t in f:
        groups.setdefault(find(t[0]), []).append(t)
    out = []
    for tris in groups.values():
        index = {}
        tris = [tuple(index.setdefault(i, len(index)) for i in t) for t in tris]
        out.append(([v[i] for i in index], tris))
    return out


def volume(s):
    v, f = s
    o = v[0]
    total = 0
    for a, b, c in f:
        (x, y, z), (p, q, r), (l, m, n) = ([c1-c0 for c1, c0 in zip(v[i], o)] for i in (a, b, c))
        total += x*(q*n-r*m)-y*(p*n-r*l)+z*(p*m-q*l)
    return total/6


def solids(name):
    """{cor: sólido} de uma peça; as plaquinhas saem separadas em escudo e duas estrelas, cada uma com o próprio plano."""
    part, _, piece = name.partition('/')
    out = {}
    for path in sorted((CACHE/'pecas').glob(part+'@*.pkl')):
        color, s = path.stem.split('@')[1], pickle.loads(path.read_bytes())
        if piece:
            if (color == 'dourado') != piece.startswith('estrela'):
                continue
            if color == 'dourado':                         # a D fica do lado +X
                stars = sorted(pieces_of(s), key=lambda k: sum(p[0] for p in k[0])/len(k[0]))
                if len(stars) != 2:
                    raise SystemExit(f'{part}: {len(stars)} estrelas')
                s = stars[1 if piece[-1] == 'D' else 0]
        out[ANY if color == 'qualquer' else color] = s
    if not out:
        raise SystemExit(f'peça ausente: {name}')
    return out


def laid(name):
    """A peça girada para a mesa: menor retângulo em planta, base em z = 0, centro na origem. (nome, {cor: sólido}, tamanho)"""
    colors, up = solids(name), upward(name)
    if up is None:                                         # pino: deitado, com uma face na mesa
        p = next(q for q in JOINTS['pins'] if q['id'] == name)
        w = unit([b-a for a, b in zip(p['from_mm'], p['to_mm'])])
        h = p['hint']
        k = sum(a*b for a, b in zip(w, h))
        up = unit([a-k*b for a, b in zip(h, w)])
    ref = (1, 0, 0) if abs(up[0]) < .8 else (0, 1, 0)
    k = sum(a*b for a, b in zip(ref, up))
    u = unit([a-k*b for a, b in zip(ref, up)])
    v = up[1]*u[2]-up[2]*u[1], up[2]*u[0]-up[0]*u[2], up[0]*u[1]-up[1]*u[0]
    turned = {c: ([tuple(sum(a*b for a, b in zip(p, e)) for e in (u, v, up)) for p in s[0]], s[1]) for c, s in colors.items()}
    pts = [p[:2] for s in turned.values() for p in s[0]]
    rim = hull(pts)
    best = None
    for step in range(36):
        a = math.radians(2.5*step)
        ca, sa = math.cos(a), math.sin(a)
        xs, ys = [x*ca-y*sa for x, y in rim], [x*sa+y*ca for x, y in rim]
        size = max(xs)-min(xs), max(ys)-min(ys)
        if best is None or size[0]*size[1] < best[0]-1e-6:
            best = size[0]*size[1], ca, sa, (min(xs)+max(xs))/2, (min(ys)+max(ys))/2, size
    _, ca, sa, cx, cy, size = best
    if size[0] < size[1]:                                  # lado comprido em X
        ca, sa, cx, cy, size = -sa, ca, -cy, cx, size[::-1]
    low = min(p[2] for s in turned.values() for p in s[0])
    high = max(p[2] for s in turned.values() for p in s[0])
    out = {c: ([(x*ca-y*sa-cx, x*sa+y*ca-cy, z-low) for x, y, z in s[0]], s[1]) for c, s in turned.items()}
    return name, out, (size[0], size[1], high-low)


def hull(pts):
    pts, out = sorted(set(pts)), []
    for run in (pts, pts[::-1]):
        part = []
        for p in run:
            while len(part) > 1 and (part[-1][0]-part[-2][0])*(p[1]-part[-2][1])-(part[-1][1]-part[-2][1])*(p[0]-part[-2][0]) <= 0:
                part.pop()
            part.append(p)
        out += part[:-1]
    return out


def pack(sizes, tower):
    """Prateleiras, da peça mais funda para a mais rasa; devolve o centro de cada uma, em mm na mesa."""
    order, spots = sorted(sizes, key=lambda n: -sizes[n][1]), {}
    x, y, deep = EDGE, EDGE, 0
    for n in order:
        w, h = sizes[n][:2]
        while True:
            limit = TOWER[0]-GAP if tower and y+h > TOWER[1]-GAP else BED-EDGE
            if x+w <= limit:
                break
            if x == EDGE:
                raise SystemExit(f'{n} não coube na mesa')
            x, y, deep = EDGE, y+deep+GAP, 0
        if y+h > BED-EDGE:
            raise SystemExit(f'{n} não coube na mesa')
        spots[n] = x+w/2, y+h/2
        x, deep = x+w+GAP, max(deep, h)
    lo = [min(spots[n][k]-sizes[n][k]/2 for n in spots) for k in (0, 1)]
    hi = [max(spots[n][k]+sizes[n][k]/2 for n in spots) for k in (0, 1)]
    room = BED, TOWER[1]-GAP if tower and hi[1] <= TOWER[1]-GAP else BED      # centraliza o conjunto, sem invadir o canto da torre
    if not tower or room[1] < BED:
        spots = {n: tuple(p[k]+room[k]/2-(lo[k]+hi[k])/2 for k in (0, 1)) for n, p in spots.items()}
    return spots


# ------------------------------------------------------------------ gravação
HEAD = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
        'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n'
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n')


def mesh_file(job):
    """Um arquivo de malha (uma peça, uma malha por cor), já comprimido."""
    number, name, first = job
    _, colors, _ = laid(name)
    out = [HEAD, ' <resources>\n']
    for k, (color, (v, f)) in enumerate(sorted(colors.items(), key=lambda c: SLOTS[c[0]])):
        out.append(f'  <object id="{first+k}" p:UUID="{first+k:04x}0000-81cb-4c03-9d28-80fed5dfa1dc" type="model">\n   <mesh>\n    <vertices>\n')
        out += [f'     <vertex x="{x:.6g}" y="{y:.6g}" z="{z:.6g}"/>\n' for x, y, z in v]
        out.append('    </vertices>\n    <triangles>\n')
        out += [f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>\n' for a, b, c in f]
        out.append('    </triangles>\n   </mesh>\n  </object>\n')
    out.append(' </resources>\n <build/>\n</model>\n')
    raw = ''.join(out).encode()
    path = CACHE/'3mf'/f'object_{number}.model'
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(raw)
    return number


def measure(name):
    _, colors, size = laid(name)
    return name, size, {c: volume(s) for c, s in colors.items()}, sum(len(s[1]) for s in colors.values())


def label(name, colors):
    """Nome da peça no fatiador, com a cor: "braco_E_cinza"."""
    if name.startswith(('pino', 'cupom')):
        return name.replace('é', 'e')+'_qualquer_cor'
    return name.replace('/', '_')+'_'+'-'.join(sorted(colors, key=SLOTS.get))


def write():
    names = [n for _, _, ns in PLATES for n in ns]
    have = {p.stem.split('@')[0] for p in (CACHE/'pecas').glob('*.pkl')}
    if {n.split('/')[0] for n in names} != have or len(set(names)) != len(names):
        raise SystemExit(f'lista de mesas não bate com as peças: {have ^ {n.split("/")[0] for n in names}}')
    with ProcessPoolExecutor(3) as pool:
        info = {n: (s, v, t) for n, s, v, t in pool.map(measure, names)}
    jobs, number, objects = [], 0, {}
    ident = 1
    for n in names:
        number += 1
        jobs.append((number, n, ident))
        objects[n] = number, ident, ident+len(info[n][1])      # arquivo, primeira malha, objeto que junta as cores
        ident += len(info[n][1])+1
    with ProcessPoolExecutor(3) as pool:
        list(pool.map(mesh_file, jobs))
    cols = math.ceil(math.sqrt(len(PLATES))-1e-9)
    root, items, config, plates, listing = [], [], [], [], []
    for i, (what, machine, own) in enumerate(PLATES):
        used = sorted({c for n in own for c in info[n][1]}, key=SLOTS.get)
        title = f'Mesa {i+1} - {what} - {machine}'
        spots = pack({n: info[n][0] for n in own}, len(used) > 1)
        rows = []
        for n in own:
            file, first, top = objects[n]
            colors = sorted(info[n][1], key=SLOTS.get)
            x, y = spots[n]
            at = x+(i % cols)*STRIDE, y-(i//cols)*STRIDE
            root.append(f'  <object id="{top}" p:UUID="{top:08x}-61cb-4c03-9d28-80fed5dfa1dc" type="model">\n   <components>\n'+''.join(
                f'    <component p:path="/3D/Objects/object_{file}.model" objectid="{first+k}" p:UUID="{first+k:04x}0000-b206-40ff-9872-83e8017abed1" '
                f'transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for k in range(len(colors)))+'   </components>\n  </object>\n')
            items.append(f'  <item objectid="{top}" p:UUID="{top:08x}-b1ec-4553-aec9-835e5b724bb4" transform="1 0 0 0 1 0 0 0 1 {at[0]:.4f} {at[1]:.4f} 0" printable="1"/>\n')
            walls = 2 if n.startswith(TWO_WALLS) else 3
            extra = {'extruder': SLOTS[colors[0]], 'wall_loops': walls, 'enable_support': int(not n.startswith(NO_SUPPORT))}
            if n.startswith('plaquinha'):                  # letras de um traço só: largura variável
                extra['wall_generator'] = 'arachne'
            name = label(n, colors)
            config.append(f'  <object id="{top}">\n    <metadata key="name" value={quoteattr(name)}/>\n'+''.join(
                f'    <metadata key="{k}" value="{v}"/>\n' for k, v in extra.items())+''.join(
                f'    <part id="{first+k}" subtype="normal_part">\n      <metadata key="name" value={quoteattr(name if len(colors) == 1 else n.replace("/", "_")+"_"+c)}/>\n'
                f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n      <metadata key="extruder" value="{SLOTS[c]}"/>\n'
                f'    </part>\n' for k, c in enumerate(colors))+'  </object>\n')
            size = [round(c, 1) for c in info[n][0]]
            rows.append({'peca': name, 'cores': colors if not n.startswith(('pino', 'cupom')) else ['qualquer'], 'paredes': walls, 'suporte': bool(extra['enable_support']),
                         'tamanho_na_mesa_mm': size, 'centro_na_mesa_mm': [round(x, 1), round(y, 1)], 'volume_mm3': {c: round(v, 1) for c, v in info[n][1].items()},
                         'triangulos': info[n][2]})
        plates.append(f'  <plate>\n    <metadata key="plater_id" value="{i+1}"/>\n    <metadata key="plater_name" value={quoteattr(title)}/>\n'
                      '    <metadata key="locked" value="false"/>\n    <metadata key="filament_map_mode" value="Auto For Flush"/>\n'+''.join(
                          f'    <model_instance>\n      <metadata key="object_id" value="{objects[n][2]}"/>\n      <metadata key="instance_id" value="0"/>\n'
                          f'      <metadata key="identify_id" value="{100+objects[n][2]}"/>\n    </model_instance>\n' for n in own)+'  </plate>\n')
        listing.append({'mesa': i+1, 'nome': title, 'maquina': machine, 'filamentos': {c: SLOTS[c] for c in used}, 'pecas': rows})
    model = (HEAD+' <metadata name="Application">BambuStudio-01.09.05.51</metadata>\n <metadata name="Title">Mascote G3 v02</metadata>\n <resources>\n'
             + ''.join(root)+' </resources>\n <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">\n'+''.join(items)+' </build>\n</model>\n')
    settings = ad5x.settings([HEX[c] for c in SLOTS])
    settings['wipe_tower_x'], settings['wipe_tower_y'] = ['160']*len(PLATES), ['160']*len(PLATES)
    files = {
        '[Content_Types].xml': '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n <Default Extension="png" ContentType="image/png"/>\n</Types>\n',
        '_rels/.rels': '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n',
        '3D/_rels/3dmodel.model.rels': '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'+''.join(
            f' <Relationship Target="/3D/Objects/object_{k}.model" Id="rel-{k}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n' for k, _, _ in jobs)
        + '</Relationships>\n',
        '3D/3dmodel.model': model,
        'Metadata/model_settings.config': '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'+''.join(config)+''.join(plates)+'</config>\n',
        'Metadata/project_settings.config': json.dumps(settings, ensure_ascii=False, indent=4)+'\n'}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    draft = OUT.with_suffix('.tmp')
    with zipfile.ZipFile(draft, 'w', zipfile.ZIP_DEFLATED, compresslevel=5) as z:
        for name, text in files.items():
            z.writestr(name, text)
        for k, _, _ in jobs:
            path = CACHE/'3mf'/f'object_{k}.model'
            z.write(path, f'3D/Objects/object_{k}.model')
            path.unlink()
    draft.replace(OUT)
    LIST.write_text(json.dumps({'schema_version': '1.0.0', 'task': 'G3-08', 'arquivo': '3MF mestre em references/private/g3/ (fora do git: leva o escudo do clube)',
                                'mesa_mm': [BED, BED], 'perfil_salvo': 'Flashforge AD5X, bico 0,4, 0,16 mm', 'filamentos': SLOTS,
                                'pendente': 'cubo de purga: não está no repositório', 'mesas': listing}, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    print(f'{OUT.name}: {OUT.stat().st_size/1e6:.0f} MB, {len(PLATES)} mesas, {len(names)} objetos')


# ------------------------------------------------------------------ reabertura
CORE, PROD = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}', '{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}'
VERTEX = re.compile(rb'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"')
TRIANGLE = re.compile(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"')


def read_mesh(job):
    """Relê um arquivo de malha: {id: (caixa, volume, triângulos, arestas abertas)}."""
    path, member = job
    with zipfile.ZipFile(path) as z:
        raw = z.read(member)
    ElementTree.fromstring(raw[:raw.index(b'<resources>')]+b'</model>')      # cabeçalho bem formado
    out = {}
    for block in raw.split(b'<object id="')[1:]:
        ident = int(block[:block.index(b'"')])
        v = [tuple(map(float, m.groups())) for m in VERTEX.finditer(block)]
        f = [tuple(map(int, m.groups())) for m in TRIANGLE.finditer(block)]
        edges = {}
        for t in f:
            for a, b in zip(t, (*t[1:], t[0])):
                key = (a, b) if a < b else (b, a)
                edges[key] = edges.get(key, 0)+(1 if a < b else -1)
        box = [(min(p[k] for p in v), max(p[k] for p in v)) for k in range(3)]
        out[ident] = box, volume((v, f)), len(f), sum(1 for n in edges.values() if n)
    return member, out


def check(path=OUT, meshes=None):
    """Falhas ao reabrir o 3MF, comparado com a lista pública de mesas e com as peças do G3."""
    bad, want = [], json.loads(LIST.read_text(encoding='utf-8'))
    with zipfile.ZipFile(path) as z:
        if z.testzip():
            return ['arquivo corrompido'], {}
        names = set(z.namelist())
        root = ElementTree.fromstring(z.read('3D/3dmodel.model'))
        config = ElementTree.fromstring(z.read('Metadata/model_settings.config'))
        settings = json.loads(z.read('Metadata/project_settings.config'))
        rels = {r.get('Target') for r in ElementTree.fromstring(z.read('3D/_rels/3dmodel.model.rels'))}
    app = next((m.text for m in root.iter(CORE+'metadata') if m.get('name') == 'Application'), '')
    if not app.startswith('BambuStudio-'):
        bad.append('sem a marca de projeto: o Orca abriria só a geometria')
    if settings.get('printer_settings_id') != 'Flashforge AD5X 0.4 nozzle' or settings.get('layer_height') != '0.16':
        bad.append('perfil salvo não é o da AD5X a 0,16 mm')
    colors = settings['filament_colour']
    lists = [k for k, v in settings.items() if k.startswith(('filament_', 'nozzle_temperature', 'hot_plate')) and isinstance(v, list) and len(v) != len(colors)]
    if len(colors) != len(SLOTS) or lists or len(settings['flush_volumes_matrix']) != len(colors)**2:
        bad.append(f'listas de filamento com tamanho errado: {lists}')
    objects = {o.get('id'): [(c.get(PROD+'path'), int(c.get('objectid'))) for c in o.iter(CORE+'component')] for o in root.iter(CORE+'object')}
    members = sorted({p.lstrip('/') for parts in objects.values() for p, _ in parts})
    if set(members)-names or {'/'+m for m in members} != rels:
        bad.append('malha citada que não está no arquivo')
        return bad, {}
    if meshes is None:
        with ProcessPoolExecutor(3) as pool:
            meshes = dict(pool.map(read_mesh, [(path, m) for m in members]))
    place = {i.get('objectid'): list(map(float, i.get('transform').split())) for i in root.iter(CORE+'item')}
    meta = lambda e: {m.get('key'): m.get('value') for m in e.findall('metadata')}
    info = {o.get('id'): (meta(o), {int(p.get('id')): meta(p) for p in o.findall('part')}) for o in config.findall('object')}
    if not set(objects) == set(place) == set(info):
        bad.append('objetos, posições e ajustes não batem')
        return bad, meshes
    plates = {}
    for p in config.findall('plate'):
        m = meta(p)
        plates[int(m['plater_id'])] = m['plater_name'], [meta(i)['object_id'] for i in p.findall('model_instance')]
    cols = math.ceil(math.sqrt(len(plates))-1e-9)
    if [plates[k][0] for k in sorted(plates)] != [w['nome'] for w in want['mesas']]:
        bad.append('nomes ou número de mesas diferentes da lista')
    seen, slot = [], {n: c for c, n in SLOTS.items()}
    for w in want['mesas']:
        _, own = plates.get(w['mesa'], ('', []))
        got = {info[o][0]['name']: o for o in own if o in info}
        if set(got) != {r['peca'] for r in w['pecas']} or len(got) != len(own):
            bad.append(f'mesa {w["mesa"]}: peças {sorted(set(got) ^ {r["peca"] for r in w["pecas"]})} fora da lista')
        ox, oy = ((w['mesa']-1) % cols)*STRIDE, -((w['mesa']-1)//cols)*STRIDE
        boxes = {}
        for r in w['pecas']:
            if r['peca'] not in got:
                continue
            o = got[r['peca']]
            seen.append(o)
            found, t = {}, place[o]
            if t[:9] != [1, 0, 0, 0, 1, 0, 0, 0, 1]:
                bad.append(f'{r["peca"]}: posição com giro')
            for path_, ident in objects[o]:
                box, vol, _, opened = meshes[path_.lstrip('/')][ident]
                color = slot.get(int(info[o][1][ident]['extruder']), '?')
                found[color] = vol
                if opened:
                    bad.append(f'{r["peca"]} ({color}): {opened} arestas abertas')
                here = [(box[k][0]+t[9+k]-(ox, oy, 0)[k], box[k][1]+t[9+k]-(ox, oy, 0)[k]) for k in range(3)]
                old = boxes.get(r['peca'], here)
                boxes[r['peca']] = [(min(a[0], b[0]), max(a[1], b[1])) for a, b in zip(old, here)]
            if set(found) != set(r['volume_mm3']) or any(abs(found[c]-v) > .2+1e-4*v for c, v in r['volume_mm3'].items()):
                bad.append(f'{r["peca"]}: cores ou volume diferentes da peça, {({c: round(v, 1) for c, v in found.items()})}')
        for n, b in boxes.items():
            if min(b[0][0], b[1][0]) < 0 or max(b[0][1], b[1][1]) > BED or abs(b[2][0]) > .01 or b[2][1] > BED:
                bad.append(f'mesa {w["mesa"]}: {n} fora da mesa, {[tuple(round(c, 1) for c in k) for k in b]}')
        keys = sorted(boxes)
        for i, a in enumerate(keys):
            for b in keys[i+1:]:
                if all(boxes[a][k][0] < boxes[b][k][1]+2 and boxes[b][k][0] < boxes[a][k][1]+2 for k in (0, 1)):
                    bad.append(f'mesa {w["mesa"]}: {a} e {b} a menos de 2 mm')
        if len({c for r in w['pecas'] for c in r['volume_mm3']}) > 4:
            bad.append(f'mesa {w["mesa"]}: mais de 4 cores')
    if sorted(seen) != sorted(objects):
        bad.append('objeto repetido ou sem mesa')
    parts = {p.stem.split('@')[0] for p in (CACHE/'pecas').glob('*.pkl')}
    listed = {re.sub(r'_(escudo|estrela_[DE])_.*', '', r['peca']) for w in want['mesas'] for r in w['pecas']}
    lost = [p for p in parts if not any(n == p or n.startswith(p.replace('é', 'e')+'_') for n in listed)]
    if lost:
        bad.append(f'peças fora do 3MF: {lost}')
    print(f'{len(objects)} objetos de {len(parts)} peças, {sum(len(p) for p in objects.values())} malhas, {len(plates)} mesas, {len(colors)} filamentos')
    return bad, meshes


def sabotage(meshes):
    """Quatro 3MF estragados de propósito (só o texto muda; as malhas são as mesmas): todos têm de ser recusados."""
    with zipfile.ZipFile(OUT) as z:
        texts = {n: z.read(n).decode() for n in ('3D/3dmodel.model', 'Metadata/model_settings.config', 'Metadata/project_settings.config')}
        others = [n for n in z.namelist() if n not in texts]
        light = {n: z.read(n) if n.endswith('.rels') or n.startswith('[') else b'' for n in others}
    m, c, p = texts.values()
    first = re.search(r'  <item [^>]*/>\n', m).group()
    cases = {'peça sem mesa': (m, re.sub(r'    <model_instance>.*?</model_instance>\n', '', c, count=1, flags=re.S), p),
             'cor trocada': (m, re.sub(r'(<part id="\d+".*?key="extruder" value=")(\d)', lambda k: k[1]+('3' if k[2] != '3' else '1'), c, count=1, flags=re.S), p),
             'peça fora da mesa': (m.replace(first, re.sub(r'="1 0 0 0 1 0 0 0 1 (\S+)', lambda k: f'="1 0 0 0 1 0 0 0 1 {float(k[1])+150:.4f}', first)), c, p),
             'perfil errado': (m, c, p.replace('Flashforge AD5X 0.4 nozzle', 'Generic'))}
    out = {}
    for name, changed in cases.items():
        path = CACHE/'sabotado.3mf'
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            for n, text in zip(texts, changed):
                z.writestr(n, text)
            for n, raw in light.items():
                z.writestr(n, raw)
        assert changed != (m, c, p)
        bad, _ = check(path, meshes)
        path.unlink()
        out[name] = bad[:1]
        print(f'  {name}: {"RECUSADO, "+bad[0] if bad else "ACEITO (erro)"}')
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'gravar':
        write()
    else:
        found, own = check()
        print('falhas:', found or 'nenhuma')
        spoiled = sabotage(own) if not found else {}
        (CACHE/'checks').mkdir(exist_ok=True)
        (CACHE/'checks/projeto.json').write_text(json.dumps({'falhas': found, 'sabotagem': spoiled}, ensure_ascii=False, indent=1), encoding='utf-8')
        sys.exit(1 if found or not all(spoiled.values()) else 0)
