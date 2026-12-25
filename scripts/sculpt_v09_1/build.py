"""Grava a V9.1 a partir da V9: sem cauda (UD-034) e escudo do peito 20% menor (UD-035). O resto não é tocado.

1. Camisa, esculpida pela receita da V9 com o color_map atual:
   V09_ONLY=camisa V09_CACHE=<pasta> blender -b --factory-startup blender/blockout/mascote_sculpt_v08.blend \\
       --python-exit-code 1 -P scripts/sculpt_v09/build.py
2. Montagem:
   V091_CACHE=<pasta> V091_OUT=blender/blockout/mascote_sculpt_v09_1.blend blender -b --factory-startup \\
       blender/blockout/mascote_sculpt_v09.blend --python-exit-code 1 -P scripts/sculpt_v09_1/build.py
"""
import importlib.util
import os
import pickle
import sys
from pathlib import Path

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent/'sculpt_v09'), str(HERE.parent)]
import cells  # noqa: E402
import generator  # noqa: E402
from protected_blend import safe_output  # noqa: E402


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    v9 = module('build_v09', HERE.parent/'sculpt_v09/build.py')
    source = Path(bpy.data.filepath)
    if source.name != 'mascote_sculpt_v09.blend':
        raise SystemExit('Abra blender/blockout/mascote_sculpt_v09.blend antes de rodar.')
    out = safe_output(os.environ.get('V091_OUT'))
    if out == source.resolve():
        raise SystemExit('A V9 não pode ser sobrescrita.')
    cmap = generator.load()
    saved = pickle.loads((Path(os.environ['V091_CACHE'])/'camisa.pkl').read_bytes())
    if saved['key'] != generator.fingerprint(v9.SHIRT, cmap):
        raise SystemExit('A camisa foi feita com outro color_map.json: refaça o passo 1.')
    verts, tris, plaques, frames = saved['made']
    if cells.open_edges(tris):
        raise SystemExit('Camisa com arestas abertas')

    for o in list(bpy.data.objects):                      # só as plaquinhas do peito
        if o.name.startswith(('escudo_peito', 'estrela_peito')):
            mesh = o.data
            bpy.data.objects.remove(o)
            bpy.data.meshes.remove(mesh)
    generator.paint_object(v9.SHIRT, verts, tris, cmap)
    generator.add_plaques(plaques, cmap, frames)

    obj = bpy.data.objects['Cauda']                       # o short já é fechado por trás da raiz
    mesh = obj.data
    bpy.data.objects.remove(obj)
    bpy.data.meshes.remove(mesh)

    for lib in bpy.data.libraries:
        lib.filepath = '//'+os.path.relpath(bpy.path.abspath(lib.filepath), generator.ROOT/'blender/blockout')
    bpy.ops.wm.save_as_mainfile(filepath=str(out), copy=True, compress=False, relative_remap=False)
    v9.clean(out)
    print('Gravado', out)


if __name__ == '__main__':
    main()
