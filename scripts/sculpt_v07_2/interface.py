"""Mede `tail_segment` na V7.2 e troca só essa interface no contrato.

python3 scripts/sculpt_v07_2/interface.py <v07_2.pkl> <commit da geometria>

O pickle sai de sculpt_v07/export.py. As outras 14 interfaces e os metadados continuam como medidos na V7,
cuja geometria fora da cauda é idêntica. Grava também engineering/measurements/v07_2_objects.csv.
"""
import csv
import json
import pickle
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v07'), str(HERE.parent)]
import interfaces as I  # noqa: E402
import tail  # noqa: E402

BLEND = 'blender/blockout/mascote_sculpt_v07_2.blend'
OBJECTS = 'engineering/measurements/v07_2_objects.csv'
I.BLEND, I.FIELDS['Cauda'] = BLEND, tail.tail          # mesma medição, na geometria e na receita novas


def measure(meshes):
    """A interface como na V7: corte perpendicular ao eixo no ponto mais baixo dele."""
    axis = tail.line(24)
    low = min(range(len(axis)), key=lambda i: axis[i][2])
    a, b = axis[low-1], axis[low+1]
    how = 'corte perpendicular ao eixo da cauda, no ponto mais baixo do eixo; só candidato a divisão'
    return I.planar(meshes, ('tail_segment', 'TAIL', ['TAIL'], how), 'Cauda', axis[low][:3],
                    tuple(a[i]-b[i] for i in range(3)))


if __name__ == '__main__':
    with open(sys.argv[1], 'rb') as f:
        meshes = pickle.load(f)
    path = I.ROOT/I.CONTRACT
    I.refuse_frozen(path)
    doc = json.loads(path.read_text(encoding='utf-8'))
    item = {**measure(meshes), 'source_geometry_file': BLEND, 'source_geometry_commit': sys.argv[2]}
    doc['interfaces'] = [item if i['interface_id'] == 'tail_segment' else i for i in doc['interfaces']]
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    with open(I.ROOT/OBJECTS, 'w', newline='', encoding='utf-8') as f:
        csv.writer(f, lineterminator='\n').writerows(I.objects(meshes))
    print(item['position_mm'], item['normal_vector'], item['nominal_dimensions_mm'], item['measurement_uncertainty_mm'])
