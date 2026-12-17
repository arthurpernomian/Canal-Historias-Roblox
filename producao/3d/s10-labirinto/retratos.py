"""Retratos dos personagens novos do S10. Uso: bash fotos.sh estudio 1,3,5 720x960 retratos.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente10 as G10  # noqa: E402
import motor as M  # noqa: E402
from motor import ator, caixa, luz, mat, plano  # noqa: E402

CASOS = [(q, c, a) for q, c, a in (('capuz1', 'neutro', 0.1), ('capuz1', 'neutro', 0.9), ('capuz2', 'neutro', 0.0), ('capuz3', 'neutro', -0.5), ('capuz1', 'neutro', 3.6))]


def estudio(cena):
    caixa('chao', (60, 60, 0.3), (0, 10, -0.15), mat('piso_st', '#9fb6d8', 0.6), chanfro=0)
    luz('sol', 'SUN', (-12, -20, 22), (0, 0, 2), 0.04, {'dia': (4.5, (1.0, 0.95, 0.88))})
    luz('apoio', 'AREA', (0, -16, 14), (0, 0, 3), 14, {'dia': (1500, (0.8, 0.9, 1.0))}, sombra=False)


H = [plano(2 * i, 2 * i + 2, 'estudio', [(1.2, -11.0, 4.6)] * 2, [(0, 0, 3.6 if q[0] in 'tc' and q[:2] != 'co' else 3.0)] * 2, (36 if q[0] in 'tc' and q[:2] != 'co' else 45,) * 2, luz=240, nome=f'{i}', entra=False, quem={q: ator((0, 0, a), cara=[(0, c)], gestos=[(0, dict(abre_d=0.08, abre_e=0.08, ombro_e=1.2 if q == 'capuz3' else 0.0))])})
     for i, (q, c, a) in enumerate(CASOS)]
if os.environ.get('SO'):
    H = [p for p in H if set(p['quem']) & set(os.environ['SO'].split(','))]
if __name__ == '__main__':
    M.roda(H, {'estudio': estudio, 'quem': G10.Lg.QUEM})
