"""Retratos das múmias do S16. Uso: blender -b --python retratos16.py -- SAIDA --tempos 1,3,5 --res 720x960 --amostras 16"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente16 as G16  # noqa: E402
import motor as M  # noqa: E402
from motor import ator, caixa, luz, mat, plano  # noqa: E402

CASOS = [('mumia1', 'mumia_olhar', 0.0), ('mumia2', 'mumia_olhar', 0.5), ('zumbi1', 'zumbi', 0.0), ('zumbi2', 'zumbi', -0.5), ('gigante_m', 'mumia_olhar', 0.3), ('gigante_z', 'zumbi', 2.6)]


def estudio(cena):
    caixa('chao', (60, 60, 0.3), (0, 10, -0.15), mat('piso_st', '#b9a27c', 0.8), chanfro=0)
    luz('sol', 'SUN', (-12, -20, 22), (0, 0, 2), 0.04, {'dia': (4.5, (1.0, 0.95, 0.88))})
    luz('apoio', 'AREA', (0, -16, 14), (0, 0, 3), 14, {'dia': (1500, (0.8, 0.9, 1.0))}, sombra=False)


H = [plano(2 * i, 2 * i + 2, 'estudio', [(1.2, -12.0, 4.4) if not q.startswith('gigante') else (1.6, -16.0, 6.0)] * 2, [(0, 0, 3.2) if not q.startswith('gigante') else (0, 0, 4.6)] * 2, (40,) * 2, luz=240, nome=f'{i}', entra=False,
           quem={q: ator((0, 0, a), cara=[(0, c)], gestos=[(0, dict(abre_d=0.08, abre_e=0.08))])})
     for i, (q, c, a) in enumerate(CASOS)]
if __name__ == '__main__':
    M.roda(H, {'estudio': estudio, 'quem': G16.Lg.QUEM})
