"""Exporta cada peça: um STL binário por sólido de cor e um 3MF com cada cor como objeto; depois relê tudo.

blender -b <arquivo>.blend --python-exit-code 1 -P scripts/parts_01/export.py -- <pasta de saída> <resumo.json>

Mesmo caminho de 3MF da CAD-00 (Core, ZIP/OPC, milímetros). Coordenadas globais do projeto, sem transformação.
"""
import json
import struct
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C

CORE = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
MODEL = '3D/3dmodel.model'
REL = 'http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel'
TYPE = 'application/vnd.ms-package.3dmanufacturing-3dmodel+xml'
HEX = {'preto': '#171717', 'branco': '#FFFFFF', 'vermelho': '#D71920'}


def geometry(o):
    o.data.calc_loop_triangles()
    single = lambda v: struct.unpack('<3f', struct.pack('<3f', *v))
    return [single(o.matrix_world @ v.co) for v in o.data.vertices], [tuple(t.vertices) for t in o.data.loop_triangles]


def write_stl(path, verts, faces):
    data = bytearray(b'PARTS-01 mm'.ljust(80, b' ')+struct.pack('<I', len(faces)))
    for f in faces:
        a, b, c = (verts[i] for i in f)
        n = C.S.cross(C.S.sub(b, a), C.S.sub(c, a))
        k = C.S.dot(n, n)**.5 or 1
        data += struct.pack('<12fH', *(x/k for x in n), *a, *b, *c, 0)
    path.write_bytes(data)


def read_stl(path):
    data = path.read_bytes()
    count, index, verts, faces = struct.unpack_from('<I', data, 80)[0], {}, [], []
    for i in range(count):
        v = struct.unpack_from('<12fH', data, 84+50*i)[3:12]
        f = []
        for p in (v[:3], v[3:6], v[6:]):
            if p not in index:
                index[p] = len(verts)
                verts.append(p)
            f.append(index[p])
        faces.append(tuple(f))
    return verts, faces


def write_3mf(path, solids):
    model = ET.Element('model', {'xmlns': CORE, 'unit': 'millimeter'})
    resources, build = ET.SubElement(model, 'resources'), ET.SubElement(model, 'build')
    palette = ET.SubElement(resources, 'basematerials', id='1')
    for i, (name, (verts, faces)) in enumerate(solids.items()):
        color = name.rsplit('_', 1)[1]
        ET.SubElement(palette, 'base', name=color, displaycolor=HEX[color])
        item = ET.SubElement(resources, 'object', id=str(i+2), type='model', name=name, pid='1', pindex=str(i))
        mesh = ET.SubElement(item, 'mesh')
        vs, ts = ET.SubElement(mesh, 'vertices'), ET.SubElement(mesh, 'triangles')
        for p in verts:
            ET.SubElement(vs, 'vertex', dict(zip('xyz', (format(c, '.9g') for c in p))))
        for f in faces:
            ET.SubElement(ts, 'triangle', dict(zip(('v1', 'v2', 'v3'), map(str, f))))
        ET.SubElement(build, 'item', objectid=str(i+2))
    with ZipFile(path, 'w', compression=ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr('[Content_Types].xml', '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   f'<Default Extension="model" ContentType="{TYPE}"/></Types>')
        z.writestr('_rels/.rels', f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/{MODEL}" Id="rel0" Type="{REL}"/></Relationships>')
        z.writestr(MODEL, ET.tostring(model, encoding='utf-8', xml_declaration=True))


def read_3mf(path):
    ns = '{'+CORE+'}'
    with ZipFile(path) as z:
        if z.testzip() or ET.fromstring(z.read('_rels/.rels'))[0].get('Target') != '/'+MODEL:
            raise SystemExit(f'{path.name}: pacote inválido')
        model = ET.fromstring(z.read(MODEL))
    if model.get('unit') != 'millimeter':
        raise SystemExit(f'{path.name}: unidade errada')
    built = {i.get('objectid') for i in model.findall(f'{ns}build/{ns}item')}
    colors = [b.get('displaycolor') for b in model.iter(ns+'base')]
    out = {}
    for o in model.findall(f'{ns}resources/{ns}object'):
        if o.get('id') not in built:
            raise SystemExit(f'{path.name}: objeto fora da montagem')
        verts = [tuple(float(v.get(k)) for k in 'xyz') for v in o.iter(ns+'vertex')]
        faces = [tuple(int(t.get(k)) for k in ('v1', 'v2', 'v3')) for t in o.iter(ns+'triangle')]
        out[o.get('name')] = verts, faces, colors[int(o.get('pindex'))]
    return out


def same(name, a, b):
    (va, fa), (vb, fb) = a, b
    if len(fa) != len(fb) or C.closed(fb):
        raise SystemExit(f'{name}: releitura diferente ou aberta ({len(fa)} × {len(fb)} triângulos, {C.closed(fb)} arestas sem par)')
    box = lambda v: [f(p[i] for p in v) for i in range(3) for f in (min, max)]
    if max(abs(p-q) for p, q in zip(box(va), box(vb))) > 1e-4 or abs(C.volume(va, fa)[0]-C.volume(vb, fb)[0]) > .01:
        raise SystemExit(f'{name}: medida diferente na releitura')


if __name__ == '__main__':
    out, summary = (Path(a).resolve() for a in sys.argv[sys.argv.index('--')+1:])
    out.mkdir(parents=True, exist_ok=True)
    pieces = {}
    for o in sorted(bpy.data.objects, key=lambda o: o.name):
        if o.type == 'MESH':
            pieces.setdefault(o.name.rsplit('_', 1)[0], {})[o.name] = geometry(o)
    report = {}
    for piece, solids in pieces.items():
        for name, mesh in solids.items():
            write_stl(out/f'{name}.stl', *mesh)
            same(name+'.stl', mesh, read_stl(out/f'{name}.stl'))
        write_3mf(out/f'{piece}.3mf', solids)
        back = read_3mf(out/f'{piece}.3mf')
        if list(back) != list(solids):
            raise SystemExit(f'{piece}: nomes trocados no 3MF')
        rows = {}
        for name, (v, f, color) in back.items():
            same(name+' no 3mf', solids[name], (v, f))
            if color != HEX[name.rsplit('_', 1)[1]]:
                raise SystemExit(f'{name}: cor trocada')
            vol = C.volume(v, f)[0]
            rows[name] = {'triangulos': len(f), 'cascas': C.shells(len(v), f), 'volume_mm3': round(vol, 1), 'massa_pla_g': round(vol*C.PLA, 2),
                          'caixa_mm': [round(max(p[i] for p in v)-min(p[i] for p in v), 2) for i in range(3)]}
        report[piece] = {'3mf': f'{piece}.3mf', 'solidos': rows, 'massa_pla_g': round(sum(r['volume_mm3'] for r in rows.values())*C.PLA, 2)}
        print(piece, report[piece]['massa_pla_g'], 'g', list(rows))
    summary.write_text(json.dumps(report, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
