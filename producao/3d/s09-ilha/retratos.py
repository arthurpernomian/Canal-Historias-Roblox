"""Retratos dos personagens novos, para conferir antes da cena. Uso: blender -b --python retratos.py -- SAIDA --lugar estudio --tempos 1,3,5..."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as G  # noqa: E402
import motor as M  # noqa: E402
import objetos as Ob  # noqa: E402
from motor import ator, caixa, chave, luz, mat, plano  # noqa: E402

CASOS = [('bento', 'severo', ['rolo_b']), ('bento', 'choro_feliz', ['bandeja_b']), ('tito', 'simpatico', []), ('tito', 'emocionado', ['rosq_tm']), ('zeca', 'orgulho', ['cetro']), ('cida', 'empolgado', []), ('marcao', 'simpatico', ['vaso_m']),
         ('marcao', 'calma', ['folhas_m']), ('juca', 'riso', []), ('prefeito', 'simpatico', ['medalha_p']), ('cao', 'orgulho', []), ('caokromo', 'empolgado', []), ('astro', 'uau', []), ('parque', 'empolgado', []), ('jogador', 'grito2', []), ('cantor', 'riso', ['mic_c']),
         ('presidente', 'orgulho', []), ('kromo', 'uau', ['rosq_km', 'medalha']), ('kromo', 'cheio', ['rosq_boca']), ('kromo', 'choque', ['rosq_k'])]
FRENTE = ('bandeja_b', 'vaso_m')


def estudio(cena):
    caixa('chao', (60, 60, 0.3), (0, 10, -0.15), mat('piso_st', '#9fb6d8', 0.6), chanfro=0)
    luz('sol', 'SUN', (-12, -20, 22), (0, 0, 2), 0.04, {'dia': (4.5, (1.0, 0.95, 0.88))})
    luz('apoio', 'AREA', (0, -16, 14), (0, 0, 3), 14, {'dia': (1500, (0.8, 0.9, 1.0))}, sombra=False)


H = []
for i, (q, c, ob) in enumerate(CASOS):
    z = 1.9 if q.startswith('cao') else 3.0
    g = dict(ombro_d=1.35 if ob and ob[0] not in ('rosq_boca', 'folhas_m') else 0.2, ombro_e=1.35 if set(ob) & set(FRENTE) else 0.2, abre_d=1.4 if 'folhas_m' in ob else 0, abre_e=1.4 if 'folhas_m' in ob else 0.1)
    H.append(plano(2 * i, 2 * i + 2, 'estudio', [(2.4, -10.5, z + 1.2)] * 2, [(0, 0, z)] * 2, (30, 30), luz=240, nome=f'{i}', entra=False, quem={q: ator((0, 0, 0.12), cara=[(0, c)], gestos=[(0, g)])}))


def mostra(J, meus):
    for nome, objs in Ob.objetos(J).items():
        for p in meus:
            for o in objs:
                o.hide_render = nome not in CASOS[int(p['nome'])][2]
                chave(o, 'hide_render', p['f'][0])


if os.environ.get('SO'):
    H = [p for p in H if set(p['quem']) & set(os.environ['SO'].split(','))]


if __name__ == '__main__':
    M.roda(H, {'estudio': estudio, 'quem': G.Lg.QUEM, 'mostra': mostra})
