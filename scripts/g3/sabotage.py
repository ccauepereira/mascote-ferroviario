"""Sabotagem do G3: estraga uma cópia das peças e confere que a verificação certa recusa. Roda dentro do Blender.

    ... -P scripts/g3/sabotage.py -- preparar     cria as cópias em G3_CACHE/sabotagem/<caso>/ e diz como conferir

Casos: interferência, peça aberta, parede fina, folga errada e aparência. A peça certa passa na mesma verificação.
"""
import pickle
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import build as B  # noqa: E402

PINS = {p['id']: p for p in B.JOINTS['pins']}
CASES = {   # caso: (peças, verificação, trecho que a falha tem de conter)
    'interferencia': (['braco_D', 'punho_D', 'pino_ombro_D'], 'interferencia D', 'entra'),
    'aberta': (['base_corpo'], 'pecas', 'arestas abertas'),
    'parede': (['base_corpo'], 'pecas', 'parede de'),
    'folga': (['base_corpo'], 'pecas', 'folga medida'),
    'montagem': (['meiao_D', 'chuteira_D'], 'montagem', 'atravessa')}


def shift(solid, d):
    return [tuple(a+b for a, b in zip(p, d)) for p in solid[0]], solid[1]


def spoil(case, name, solid):
    v, t = solid
    x, y, _ = PINS['pino_base_D_calcanhar']['from_mm']
    if case == 'interferencia' and name == 'braco_D':
        return shift(solid, (0, 0, .4))                    # braço 0,4 mm fora do lugar
    if case == 'aberta':
        return v, t[:-1]                                   # um triângulo a menos
    if case == 'folga':                                    # furo com 0,2 mm em vez de 0,4
        half = (5+B.CLEAR)/2
        ok = lambda p: abs(max(abs(p[0]-x), abs(p[1]-y))-half) < .01
        return [(x+(p[0]-x)*2.6/half, y+(p[1]-y)*2.6/half, p[2]) if ok(p) else p for p in v], t
    if case == 'parede':                                   # um furo cego encostado no furo do pino, a 0,7 mm
        import solid as K
        return K.minus(solid, K.box((x+2.7+.7+.4, y, 4), (.8, 3, 9)))
    if case == 'montagem' and name == 'chuteira_D':        # um batente acima da boca, por onde o meião teria de passar
        import solid as K
        cx, cy = (sum(p[k] for p in v if p[2] > 32)/sum(1 for p in v if p[2] > 32) for k in (0, 1))
        return K.merge(solid, K.box((cx, cy, 45), (3, 3, 3)))
    return solid


def main():
    root = B.CACHE/'sabotagem'
    for case, (names, check, _) in CASES.items():
        folder = root/case
        if folder.exists():
            shutil.rmtree(folder)                          # pasta criada só por este script
        folder.mkdir(parents=True)
        for name in names:
            for path in (B.CACHE/'pecas').glob(name+'@*.pkl'):
                data = pickle.loads(path.read_bytes())
                (folder/path.name).write_bytes(pickle.dumps(spoil(case, name, data), -1))
        print(case, '→', check)


if __name__ == '__main__':
    main()
