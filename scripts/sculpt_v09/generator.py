"""Gerador de cores: lê color_map.json e faz um sólido fechado por cor e por objeto (roda dentro do Blender).

Na construção ele pinta a prévia da V9. Sozinho, exporta os sólidos de uma V9 pronta, sem decidir orientação
de impressão:

blender -b blender/blockout/mascote_sculpt_v09.blend --python-exit-code 1 -P scripts/sculpt_v09/generator.py -- <pasta fora do git>
"""
import json
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import cells  # noqa: E402

ROOT = HERE.parents[1]
MAP = Path(os.environ.get('V09_MAP', ROOT/'engineering/specifications/color_map.json'))      # V09_MAP: o mapa de uma versão anterior
PARTS = ROOT/'blender/parts/parts_01/parts_01.blend'
HIDDEN = '08 · V8 substituída pela PARTS-01'
PLAQUES, PIECES, SOLIDS = '07 · Escudos e estrelas', '04b · PARTS-01 (vínculo)', '09 · Sólidos de cor'


def load(path=MAP):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def fingerprint(name, cmap):
    """Resumo do que define a forma de uma peça (bordas e escudos; as cores podem mudar sem reesculpir)."""
    own = [e for e in cmap['emblems'] if e['object_id'] == name]
    return json.dumps([cmap['garment_edges'], own], sort_keys=True)


def linear(c):
    c /= 255
    return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4


def material(color, cmap):
    name = 'Cor · '+color
    mat = bpy.data.materials.get(name)
    if not mat:
        mat = bpy.data.materials.new(name)
        rgba = (*(linear(c) for c in cmap['palette'][color]['srgb']), 1)
        mat.diffuse_color = rgba
        mat.use_nodes = True
        node = mat.node_tree.nodes['Principled BSDF']
        node.inputs['Base Color'].default_value = rgba
        node.inputs['Roughness'].default_value = .55
    return mat


def partition(name, verts, tris, cmap):
    """Complexo da peça já cortado e {célula: cor}. Toda célula tem de cair em exatamente uma região."""
    cx = cells.Complex(verts, tris)
    for b in cmap['boundaries']:
        if b['object_id'] == name:
            need = b['applies_to']
            cx.cut(b['boundary_id'], cells.Surface(b['geometry']), lambda s: all(s.get(k) == v for k, v in need.items()))
    regions = [r for r in cmap['regions'] if r['object_id'] == name and 'cells' in r]
    region = {}
    for c, signs in cx.cells.items():
        own = [r for r in regions if all(signs.get(k) == v for k, v in r['cells'].items())]
        if len(own) != 1:
            raise SystemExit(f'{name}: célula {signs} em {len(own)} regiões')
        region[c] = own[0]
    return cx, region


def solids(cx, region):
    """{cor: malha fechada}, uma por cor da peça."""
    return {color: cx.solid({c for c, r in region.items() if r['material_color'] == color})
            for color in dict.fromkeys(r['material_color'] for r in region.values())}


def mesh_from(name, verts, faces, smooth=True):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    if mesh.validate(verbose=True):
        raise SystemExit(f'{name}: malha precisou de correção')
    mesh.polygons.foreach_set('use_smooth', [smooth]*len(mesh.polygons))
    return mesh


def collection(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c


def paint_object(name, verts, tris, cmap):
    """Troca a malha da peça pela pele cortada nas divisas, com uma cor por face."""
    cx, region = partition(name, verts, tris, cmap)
    skin_v, skin_f, owner = cx.skin()
    obj = bpy.data.objects[name]
    old, label = obj.data, obj.data.name
    mesh = mesh_from(label+' novo', skin_v, skin_f)
    mesh.use_auto_smooth, mesh.auto_smooth_angle = True, 1.05      # a quina do rebaixo não borra o sombreamento em volta
    colors = list(dict.fromkeys(r['material_color'] for r in region.values()))
    for c in colors:
        mesh.materials.append(material(c, cmap))
    mesh.polygons.foreach_set('material_index', [colors.index(region[c]['material_color']) for c in owner])
    obj.data = mesh
    if old.users == 0:
        bpy.data.meshes.remove(old)
    mesh.name = label
    for color, (v, f) in solids(cx, region).items():
        print(f'  {name} {color}: {len(v)} vértices, {cells.open_edges(f)} arestas abertas, {cells.volume(v, f):.0f} mm³, {cells.shells(f)} corpo(s)', flush=True)


def add_plaques(plaques, cmap, frames):
    where = collection(PLAQUES)
    for name, by_color in plaques.items():
        for color, (v, f) in by_color.items():
            mesh = mesh_from(f'{name}_{color}', v, f, False)
            mesh.materials.append(material(color, cmap))
            obj = bpy.data.objects.new(f'{name}_{color}', mesh)
            obj['assento'] = json.dumps(frames[name])     # referencial e curva do assento, para conferir e para o G3
            where.objects.link(obj)


def iris(obj, mat):
    """Pinta de preto as faces dentro do contorno da íris gravado na V6. Só para imagem: quem pinta é o pincel (UD-018)."""
    ring = [Vector(p) for p in json.loads(obj['iris'])]
    c = sum(ring, Vector())/len(ring)
    axis = (ring[0]-c).cross(ring[len(ring)//4]-c).normalized()
    ball = sum((v.co for v in obj.data.vertices), Vector())/len(obj.data.vertices)
    axis = axis if axis.dot(c-ball) > 0 else -axis
    radius = (ring[0]-c).length
    obj.data.materials.append(mat)
    for f in obj.data.polygons:
        d = f.center-c
        if d.dot(axis) > -1.6 and (d-axis*d.dot(axis)).length < radius:
            f.material_index = len(obj.data.materials)-1


def finish(cmap):
    """Cores das peças inteiras e a PARTS-01 por vínculo, no lugar do meião, da chuteira e da base simples da V8."""
    whole = {}
    for r in cmap['regions']:
        if 'cells' not in r and r['strategy_status'] != 'x':
            whole.setdefault(r['object_id'], r['material_color'])
    for name, color in whole.items():
        o = bpy.data.objects.get(name)
        if o and o.library is None and o.users_collection[0].name != PLAQUES:
            for slot in o.material_slots:                # no objeto, para a malha protegida ficar igual
                slot.link = 'OBJECT'
                slot.material = material(color, cmap)
    away = collection(HIDDEN)
    for o in list(bpy.data.objects):
        if o.name.startswith(('Meião', 'Chuteira', 'Escudo')) and o.library is None:
            for c in list(o.users_collection):
                c.objects.unlink(o)
            away.objects.link(o)
            o.hide_render = True
    away.hide_viewport = False
    bpy.context.view_layer.layer_collection.children[HIDDEN].hide_viewport = True
    if PARTS.is_file():
        with bpy.data.libraries.load(str(PARTS), link=True) as (src, dst):
            dst.objects = [n for n in src.objects if n.startswith(('chuteira', 'meiao'))]
        where = collection(PIECES)
        for o in dst.objects:
            where.objects.link(o)


def read(name):
    mesh = bpy.data.objects[name].data
    return [tuple(v.co) for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]


if __name__ == '__main__' and '--' in sys.argv:
    target = Path(sys.argv[sys.argv.index('--')+1]).resolve()
    if target.is_relative_to(ROOT) and not target.is_relative_to(ROOT/'references/private'):
        raise SystemExit('Os sólidos levam o escudo do clube e são pesados: exporte fora do repositório.')
    target.mkdir(parents=True, exist_ok=True)
    cmap = load()
    for name in dict.fromkeys(b['object_id'] for b in cmap['regions'] if 'cells' in b):
        cx, region = partition(name, *read(name), cmap)
        for color, (v, f) in solids(cx, region).items():
            mesh = mesh_from(f'{name.split()[0].lower()}_{color}', v, f)
            obj = bpy.data.objects.new(mesh.name, mesh)
            bpy.context.scene.collection.objects.link(obj)
            for o in bpy.data.objects:
                o.select_set(o is obj)
            bpy.ops.export_mesh.stl(filepath=str(target/(mesh.name+'.stl')), use_selection=True)
            print(mesh.name, len(v), 'vértices', cells.open_edges(f), 'arestas abertas')
