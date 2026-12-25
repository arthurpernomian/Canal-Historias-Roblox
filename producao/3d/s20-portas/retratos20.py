"""Retratos dos personagens novos do S20. Uso: blender -b --python retratos20.py -- SAIDA --lugar estudio --tempos 1,3,5,7,9,11 --res 720x960 --amostras 16"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente20 as G20  # noqa: E402
import motor as M  # noqa: E402
from motor import ator, caixa, luz, mat, plano  # noqa: E402

CASOS = [('leo', 'esperto', 0.15, 3.2, 12), ('leo', 'neutro', 2.6, 3.2, 12), ('teteu', 'guloso', 0.15, 3.0, 12), ('teteu', 'neutro', -0.6, 3.0, 12),
         ('inspetora', 'rigida', 0.1, 5.4, 9), ('inspetora', 'neutro', 0.5, 3.6, 15), ('inspetora_estica', 'rigida', 0.4, 6.0, 20)]


def estudio(cena):
    caixa('chao', (60, 60, 0.3), (0, 10, -0.15), mat('piso_st', '#a9b7c9', 0.7), chanfro=0)
    luz('sol', 'SUN', (-12, -20, 22), (0, 0, 2), 0.04, {'dia': (4.5, (1.0, 0.95, 0.88))})
    luz('apoio', 'AREA', (0, -16, 14), (0, 0, 3), 14, {'dia': (1500, (0.8, 0.9, 1.0))}, sombra=False)


H = [plano(2 * i, 2 * i + 2, 'estudio', [(1.2, -d, z + 1.0)] * 2, [(0, 0, z)] * 2, (40,) * 2, luz=240, nome=f'{i}', entra=False,
           quem={q: ator((0, 0, a), cara=[(0, c)], gestos=[(0, dict(abre_d=0.08, abre_e=0.08))])})
     for i, (q, c, a, z, d) in enumerate(CASOS)]
H.append(plano(14, 16, 'estudio', [(0.5, -22, 5.5)] * 2, [(0, 0, 3.6)] * 2, (40,) * 2, luz=240, nome='grupo', entra=False,
               quem={'kromo': ator((-4.5, 0, 0.25), cara=[(0, 'neutro')]), 'leo': ator((-1.5, 0, 0.1), cara=[(0, 'esperto')]),
                     'teteu': ator((1.6, 0, -0.1), cara=[(0, 'guloso')]), 'inspetora': ator((5.0, 0.5, -0.25), cara=[(0, 'rigida')])}))
if __name__ == '__main__':
    M.roda(H, {'estudio': estudio, 'quem': G20.QUEM})
