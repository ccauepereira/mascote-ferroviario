"""Exporta as malhas avaliadas de um BLEND, em coordenadas globais, para um pickle.

blender -b <arquivo>.blend -P scripts/sculpt_v07/export.py -- <saída>.pkl
"""
import pickle
import sys

import bpy

graph, out = bpy.context.evaluated_depsgraph_get(), {}
for o in sorted(bpy.data.objects, key=lambda o: o.name):
    if o.type == 'MESH' and o.name != 'Escudo':
        mesh = o.evaluated_get(graph).to_mesh()
        out[o.name] = [tuple(o.matrix_world @ v.co) for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]
with open(sys.argv[-1], 'wb') as f:
    pickle.dump(out, f)
