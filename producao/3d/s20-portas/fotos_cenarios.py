"""Fotos dos cenários do S20, sem gente. Uso: blender -b --python fotos_cenarios.py -- SAIDA --lugar sala3 --tempos 1,3 --res 540x960 --amostras 16"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cenarios20 as C  # noqa: E402
import gente20 as G20  # noqa: E402
import motor as M  # noqa: E402
from motor import plano  # noqa: E402

H = [plano(0, 2, 'sala3', [(0, -9, 4.5)] * 2, [(0, 7, 4.0)] * 2, (20,) * 2, clima='sala', nome='sala_frente', entra=False),
     plano(2, 4, 'sala3', [(3, -2, 2.0)] * 2, [(0, 0, 11)] * 2, (18,) * 2, clima='sala', nome='sala_teto', entra=False),
     plano(4, 6, 'salao', [(0, 2, 5)] * 2, [(0, 60, 4)] * 2, (18,) * 2, clima='salao', nome='salao_fundo', entra=False),
     plano(6, 8, 'salao', [(4, 30, 3)] * 2, [(-13, 25, 3)] * 2, (22,) * 2, clima='salao', nome='salao_portas', entra=False),
     plano(8, 10, 'salao', [(0, 125, 4)] * 2, [(0, 142, 6)] * 2, (22,) * 2, clima='salao', nome='saida', entra=False),
     plano(10, 12, 'escola', [(0, 10, 5)] * 2, [(0, -30, 4)] * 2, (20,) * 2, clima='dentro', nome='corredor', entra=False),
     plano(12, 14, 'escola', [(60, -6, 5)] * 2, [(61, 4, 2)] * 2, (20,) * 2, clima='dentro', nome='banheiro', entra=False),
     plano(14, 16, 'navio', [(-6, -18, 7)] * 2, [(16, 4, 3)] * 2, (18,) * 2, clima='mar', nome='convés', entra=False),
     plano(16, 18, 'navio', [(-700, 250, 60)] * 2, [(-900, 400, 10)] * 2, (30,) * 2, clima='mar', nome='navio_longe', entra=False)]


def abertas(cena):
    """Para a foto, algumas portas já abertas (a neve, as bolinhas e o monstro)."""
    for k in (C.NEVE, C.BOLAS, C.MONSTRO):
        C.abre(C.OBJ['portas'][k], [(0, 0.9)])


LUG = {'sala3': C.sala3, 'salao': lambda cena: (C.salao(cena), abertas(cena)), 'escola': C.escola, 'navio': C.navio, 'quem': G20.QUEM}
if __name__ == '__main__':
    M.roda(H, LUG)
