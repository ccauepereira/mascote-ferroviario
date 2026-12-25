"""Grava o catálogo de juntas do G3 (engineering/specifications/g3_joints.json). Python puro.

    python3 scripts/g3/joints.py

A folga dos pinos é um parâmetro só, `pin_clearance_mm`, no diâmetro. É hipótese até o teste dos cupons: para
mudar, troque aqui, rode de novo e refaça build.py. O pino não muda: quem cresce é o furo.
"""
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'engineering/specifications/g3_joints.json'
CLEAR = .4                      # mm no diâmetro: o parâmetro único
FIT = .1                        # mm por lado, nas peças encaixadas por contorno (módulos, plaquinhas, sola)
END = .4                        # mm de sobra em cada ponta do furo
WALL = 1.2
# trilhos da boca: fundura máxima (mm), estações cortadas em cada ponta e quanto a parede de fora das duas pontas
# escondidas recua da bochecha (mm). `seen`: acima dessa linha, em z + 1,5·(y − 13), o último dente aparece e nada se move
RAILS = {'arcada_superior': {'limit': 2.4, 'trim': 3},
         'arcada_inferior': {'limit': 1.2, 'trim': 3, 'ease': {'gap': .4, 'x': [10.2, 11.0], 'y': [10.1, 10.9], 'z': [155.6, 156.4, 160.6, 161.1], 'seen': [158.6, 159.2]},
                             'relief_line': [[10.2, 13.5, 157.9], [11.3, 11.3, 160.7]]}}


def main():
    faces = {i['interface_id']: i for i in json.loads((ROOT/'engineering/interfaces/body_interfaces.json').read_text(encoding='utf-8'))['interfaces']}
    feet = json.loads((ROOT/'engineering/specifications/parts_01.json').read_text(encoding='utf-8'))
    found = []

    def look(x):
        if isinstance(x, dict):
            if 'pinos_sugeridos' in x:
                found.append(x['pinos_sugeridos'])
            for v in x.values():
                look(v)
    look(feet)
    pins = []

    def pin(name, size, a, b, parts, hint=(1, 0, 0)):
        """Furo de a até b (centros das pontas)."""
        pins.append({'id': name, 'type': 'pino quadrado solto', 'size_mm': size, 'from_mm': [round(c, 3) for c in a], 'to_mm': [round(c, 3) for c in b],
                     'pin_length_mm': round(math.dist(a, b)-2*END, 2), 'hint': list(hint), 'parts': parts})
    pin('pino_central', 10, (0, -3, 91), (0, -3, 140.5), ['short', 'tronco_1_barra', 'tronco_2_faixa_preta', 'tronco_3_meio', 'tronco_4_faixa_vermelha', 'tronco_5_peito'])
    pin('pino_pescoco', 8, (0, -13, 148.5), (0, -13, 172), ['tronco_5_peito', 'cabeca'])
    for t, side in (('D', 'right'), ('E', 'left')):
        arm = faces[side+'_arm']
        p, n = arm['position_mm'], arm['normal_vector']
        pin('pino_ombro_'+t, 8, [c-10*k for c, k in zip(p, n)], [c+14*k for c, k in zip(p, n)], ['braco_'+t, 'punho_'+t, 'tronco_5_peito'], (0, 1, 0))
        top, low = faces[side+'_shorts_hem']['position_mm'], faces[side+'_sock_top']['position_mm']
        d = [(a-b)/math.dist(top, low) for a, b in zip(top, low)]
        pin('pino_perna_'+t, 8, [c-10*k for c, k in zip(low, d)], [c+9.5*k for c, k in zip(top, d)], ['meiao_'+t, 'perna_'+t, 'short'])
        x, y, z = faces[side+'_ankle']['position_mm']
        pin('pino_tornozelo_'+t, 5, (x, y, z-7.5), (x, y, z+8), ['chuteira_'+t, 'meiao_'+t])
        for k in found[0]['por_pe'][t]:
            x, y, _ = k['posicao_mm']
            pin('pino_base_'+k['id'], 5, (x, y, 4), (x, y, 18), ['base_corpo', 'base_topo', 'chuteira_'+t])
    glued = [('cabeca', 'garganta', 'encaixe reto por baixo, folga por contorno'), ('cabeca', 'arcada_superior', 'trilho embutido na gengiva, entra de baixo para cima'),
             ('cabeca', 'arcada_inferior', 'trilho embutido na gengiva, entra de cima para baixo'), ('cabeca', 'lingua', 'apoio colado no assoalho da boca'),
             ('cabeca', 'olho_D', 'encaixe pela frente, na direção do olhar'), ('cabeca', 'olho_E', 'encaixe pela frente, na direção do olhar'),
             ('tronco_4_faixa_vermelha', 'plaquinha_peito', 'rebaixo de fundo plano com o mesmo contorno'), ('tronco_5_peito', 'plaquinha_peito', 'estrelas em rebaixos de fundo plano'),
             ('short', 'plaquinha_short', 'rebaixo de fundo plano com o mesmo contorno'), ('base_corpo', 'base_topo', 'apoio plano sobre a parede e as nervuras')]
    doc = {'schema_version': '1.0.0', 'task': 'G3-06', 'unit': 'mm', 'status': 'hipótese até o teste dos cupons (G4)', 'pin_clearance_mm': CLEAR,
           'contour_clearance_per_side_mm': FIT, 'end_clearance_mm': END, 'minimum_wall_mm': WALL, 'rails': RAILS, 'pins': pins,
           'glued': [{'parts': [a, b], 'type': c} for a, b, c in glued],
           'contact': 'As demais faces de junta são coincidentes (folga zero) e coladas; a posição vem dos pinos.'}
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    for p in pins:
        print(p['id'], p['size_mm'], 'comprimento', p['pin_length_mm'])


if __name__ == '__main__':
    main()
