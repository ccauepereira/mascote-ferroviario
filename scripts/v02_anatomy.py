"""Massas anatômicas da V2, em mm. X+ direita anatômica, Y+ frente, Z+ topo.

Este é o arquivo a editar para ajustar a forma. Fontes de cota: prancha frontal
(0,512 mm/px) para X/Z, perfis para Y e o envelope medido na V1.
"""
import math

from v02_field import Sculpt, chain, ell, loft, plate, smax, spline


# ---------------------------------------------------------------- cabeça
def curve(points):
    """Função suave de |x| com derivada, por interpolação tabelada."""
    pts = spline(points, 6)
    segs = [(a[0], b[0], a[1], (b[1]-a[1])/(b[0]-a[0])) for a, b in zip(pts, pts[1:])]

    def f(x):
        x = abs(x)
        for x0, x1, z, s in segs:
            if x <= x1:
                break
        return z+(x-x0)*s, s
    return f


# Linhas dos lábios em (|x|, z), lidas na vista frontal da prancha.
LIP_UPPER = curve([(0, 164.0), (5, 164.5), (9, 166.4), (11.6, 169.3), (14, 171.2), (15.2, 172.8), (15.8, 173.5)])
LIP_LOWER = curve([(0, 153.9), (4, 154.8), (7, 157.4), (9.6, 161.8), (11.9, 165.6), (14, 168.8), (15.2, 171.1), (15.8, 173.5)])


def gape(x, y, z):
    """Boca: cunha entre os lábios, fechando nas comissuras altas e recuadas."""
    (zu, su), (zl, sl) = LIP_UPPER(x), LIP_LOWER(x)
    up = (z-zu)/math.sqrt(1+su*su)
    dn = (zl-z)/math.sqrt(1+sl*sl)
    return smax(smax(up, dn, .5), 4.5-y, 2)


def gape_side(x, y, z):
    """Continuação da boca no perfil, da comissura para a frente."""
    up = (z-(174.3-.17*(y-11)))*.98
    dn = ((170.8-.82*(y-11))-z)*.758
    return smax(smax(up, dn, .6), smax(9.6-y, 12.6-abs(x), .8), .8)


def head():
    s = Sculpt(mirror=True)
    # Crânio, têmporas e testa
    s.add(ell((0, -2, 177.3), (16.2, 20.5, 14.4)))
    s.add(ell((11.5, 1, 171.5), (7.6, 13, 9)), 5)
    s.add(ell((5, -2, 182.6), (8.6, 16.5, 8.6)), 6)
    s.add(ell((8, 6, 181.6), (7.6, 10.4, 6.6)), 4)
    # Focinho rombudo: dorso, dois lobos laterais e almofada nasal
    s.add(chain([(0, 10, 180.5, 8), (0, 19.5, 174.8, 7), (0, 28.6, 171.2, 7.7)]), 4)
    s.add(ell((5.8, 22.6, 170.3), (7.8, 12.4, 7.6)), 4)
    # Maxila e prega da bochecha acima da comissura
    s.add(chain([(0, 30, 168, 3.8), (7, 26.8, 169, 4), (12, 19, 172, 4.3), (14.4, 11.5, 175, 4.2),
                 (15.4, 4, 177, 3)]), 3)
    # Mandíbula em U: ramo lateral volumoso, corpo e queixo
    s.add(ell((0, 9, 157.8), (11.6, 18, 7)), 2)
    s.add(chain([(0, 27.6, 154.2, 4.7), (4.6, 26.2, 154.7, 4.7), (8.6, 21, 157, 4.5),
                 (12.2, 13.8, 162.8, 4.5), (14.9, 7.5, 169, 4.5), (15.4, 1, 174, 4.4)]), 1.6)
    s.add(ell((0, 27, 153.4), (6, 5.2, 3.6)), 3)
    # Masseter: parede cheia entre a comissura e o pescoço
    s.add(ell((9.4, 5, 163.5), (5.6, 9, 9.5)), 2.5)
    # Pescoço e nuca contínuos com o crânio
    s.add(ell((0, -7, 157), (21, 15, 18)), 1.5)
    s.add(ell((0, -12.5, 170), (12, 12, 16)), 6)
    # Abertura e recesso bucal
    s.cut(gape, 1.0)
    s.cut(gape_side, 1.0)
    s.cut(ell((0, 13.6, 160.4), (8.8, 12.6, 6.2)), 1.5)
    # Órbitas
    s.cut(ell((10.9, 21, 178.4), (5.4, 6.4, 3.8), (0, -22, 0)), 1.4)
    # Supercílios: massa da testa que desce e pende sobre a órbita
    s.add(chain([(3.4, 25, 177.9, 2.3), (6.8, 24.8, 179.7, 3.4), (11, 21.8, 182.8, 4),
                 (14, 15.2, 184.6, 3.6), (14, 7, 184.2, 2.8)]), 2.6)
    # Teto da órbita: fecha o vão entre supercílio e crânio, atrás do olho
    s.add(ell((9, 15.4, 183), (5.4, 6, 4)), 1)
    # Pálpebra inferior
    s.add(chain([(6, 22.4, 175.6, 1.2), (10.6, 20.6, 174.8, 1.4), (14.8, 15.4, 176.6, 1.5)]), 1.8)
    s.add(ell((14.8, 12, 178.4), (2.8, 4.4, 4)), 2)
    # Sulco do rosnado: da asa do nariz até acima da comissura
    fold = chain([(8.4, 32, 172, 0), (12.4, 23, 174, 0), (15.6, 13.6, 178, 0)])
    s.bump(lambda x, y, z: -.6*math.exp(-(fold(x, y, z)/1.7)**2))
    # Narinas
    s.cut(chain([(4.9, 35.8, 170.6, 1.2), (6, 33.6, 171.6, 1.6), (6.4, 31.6, 171.4, 1.1)]), 1.4)
    # Crista: bordo de ataque longo, bordo de fuga côncavo
    fin = [(6, 186), (-3, 192), (-10, 197), (-15.6, 199.7), (-18, 200.3), (-19.6, 200), (-20.2, 198.8), (-19.4, 195.5),
           (-18.2, 192), (-19.4, 187), (-22, 180), (-12, 176), (0, 178)]
    s.add(plate(fin, lambda y, z: 3.3-1.4*max(0, min(1, (z-187)/13))), 3.5)
    return s


EYE = (9.9, 16, 177.9)


def eye():
    s = Sculpt()
    s.add(ell(EYE, (4.6, 4.6, 4.6)))
    # Íris escavada: o olhar se lê em material único.
    s.cut(ell((EYE[0]-.25, EYE[1]+5, EYE[2]-.3), (2.3, 2.3, 2.3)), .3)
    return s


# ---------------------------------------------------------------- braço direito
def arm():
    s = Sculpt()
    s.add(chain([(35.6, -3, 142, 8), (38.4, -4, 126, 8), (42.2, -4.6, 113, 7.4)]))
    # Bíceps e braquial
    s.add(chain([(36.6, 1, 135, 4.5), (37, 3.6, 126.4, 7.2), (38.8, 3.6, 119.6, 6.4),
                 (41.6, .6, 112, 3.4)]), 1.8)
    s.add(chain([(42.4, -1, 129, 2.6), (46.4, -1, 120.5, 4), (46, 0, 113, 3)]), 2)
    # Tríceps: cabeças longa e lateral, tendão e olécrano
    s.add(chain([(36, -7, 138, 4), (36, -8.8, 126.5, 5.6), (40, -8.8, 116.5, 3.8)]), 2)
    s.add(chain([(38.6, -6.4, 138, 4), (41, -8, 127, 5.4), (43.2, -8.8, 117, 3.8)]), 1.8)
    s.add(ell((43, -9.4, 112.4), (3.8, 3.4, 4.6)), 3)
    # Antebraço: núcleo, braquiorradial, flexores e extensores
    s.add(chain([(43, -3.6, 111, 7.2), (43.2, 1, 103, 8), (43.2, 6, 93.4, 6.3), (43.2, 7.6, 87, 5.8)]), 2)
    s.add(chain([(46.4, 0, 119, 3), (48.2, 2, 111.4, 5.2), (47.2, 5.6, 103, 4.8), (45, 9.4, 93.5, 2.8)]), 1.8)
    s.add(chain([(38.8, -1, 114, 3.4), (37.6, 1.6, 107.4, 6.5), (39, 5, 99.4, 5.5), (40.6, 7.6, 92, 3.4)]), 1.8)
    s.add(chain([(44.8, -7.4, 113, 3.4), (46.8, -5, 106, 5.4), (46.8, -.2, 98.4, 4.4), (45.4, 4, 91, 2.8)]), 1.8)
    return s


# ---------------------------------------------------------------- punho direito
def fist():
    s = Sculpt()
    # Punho, dorso e palma cheia
    s.add(chain([(43.3, 6.6, 95, 5.8), (43.4, 7.8, 90, 6.2)]))
    s.add(ell((44, 8, 86.4), (7, 9.4, 8), (0, 8, 0)), 3)
    s.add(ell((42, 7.4, 82.4), (5.2, 8.4, 5)), 1.5)
    # Dedos: nós embaixo e fora, falange média voltada ao corpo
    for y, r, dz in ((13.6, 2.8, 0), (8.9, 2.95, -.5), (4.2, 2.8, -.2), (-.1, 2.5, .8)):
        s.add(chain([(48.4, y, 84.4+dz, r), (47, y, 79.4+dz, r+.25), (41, y, 77.9+dz, r),
                     (36.6, y, 79.6+dz, r+.15), (35.8, y, 84.6, r), (39, y, 87, r-.4)], 4), .6)
    s.add(ell((40.8, 2.6, 83), (3.6, 4.4, 3.6)), .8)
    # Polegar cruzado sobre indicador e médio
    s.add(ell((41, 13, 90.4), (4.6, 4.6, 5.4), (-20, 0, 20)), 2)
    s.add(chain([(40, 14.6, 90.8, 3.4), (37.4, 17, 87.2, 3.2), (37.8, 18, 83, 2.9),
                 (41.4, 17.8, 80.6, 2.6)]), .7)
    return s


# ---------------------------------------------------------------- camisa
def sleeve_hem(x, y, z):
    return ((125.4+.42*(x-28.5))-z)*.92


def neckline(x, y, z):
    return (z-(152.6-.4*(y+4)+.012*x*x))*.9


def shirt():
    s = Sculpt(mirror=True)
    s.add(loft([(95, 0, 25.6, 17.6), (97, 0, 26.4, 18.6), (103, -.2, 25.4, 18), (111, -.4, 26, 18.6),
                (121, -.8, 29, 19.8), (131, -1.6, 31.4, 20.2), (141, -3, 30, 18.8), (150, -4, 24, 16),
                (158, -5, 17, 12)]))
    # Dorsais e trapézio, que envolvem a nuca
    s.add(ell((23, -8, 129), (9.4, 10.4, 17), (0, 10, 0)), 5)
    s.add(chain([(0, -12.5, 158, 11.5), (17, -8, 155, 9), (33, -4, 146, 8.5)]), 6)
    # Peitoral plano e largo, preso à clavícula e ao deltoide
    s.add(ell((13.4, 7.2, 136.5), (15.8, 13.4, 10.8), (0, 0, -12)), 4)
    s.add(chain([(12, 6, 146, 7), (26, 3, 144, 8.6), (36, 0, 143, 9)]), 5)
    # Deltoide e manga
    m = Sculpt()
    m.add(ell((35.6, -3, 141), (9.6, 13.4, 13)))
    m.add(chain([(34, -2, 142, 10.4), (35, -.4, 133, 11.2), (35.4, -.2, 123, 11.6)]), 3)
    m.add(chain([(33, -5.6, 141, 10), (34.6, -6.2, 132, 10.6), (35, -6.2, 123, 10.8)]), 3)
    m.keep(sleeve_hem, .6)
    s.add(m, 5)
    s.keep(neckline, 1.0)
    return s


# ---------------------------------------------------------------- cauda
TAIL = [  # centro, raio lateral, raio dorsoventral
    ((0, -5, 93), 11.5, 11.5), ((-.6, -11.5, 88.5), 11.4, 11.6), ((-2.8, -19, 81), 10.8, 11.2),
    ((-6.4, -26.4, 71), 10, 10.6), ((-11, -32.4, 60), 9.3, 10.2), ((-17, -38, 49), 8.9, 9.8),
    ((-24.2, -43.4, 40.4), 8.5, 9.3), ((-32.4, -47.8, 36.8), 7.8, 8.5), ((-40.4, -50.4, 39.6), 6.8, 7.5),
    ((-45.8, -51.4, 47.4), 5.5, 6.2), ((-48.2, -50.4, 57), 3.9, 4.6), ((-48.2, -48.6, 65.4), 2.3, 2.8),
    ((-47, -47, 72), .7, .85)]
