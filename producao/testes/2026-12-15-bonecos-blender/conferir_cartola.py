"""Fotos de prova do Kromo de cartola. Uso: blender -b --python conferir_cartola.py -- SAIDA"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'conferir.py'), encoding='utf-8').read().rsplit('main()', 1)[0]
__file__ = os.path.join(AQUI, 'conferir.py')
corpo, _ = src.split("    K = bs.importar('kromo'")
luzes = src[src.index("    luz('chave'"):src.index("    paisagem = (A, L)")]
exec(corpo + '''    import kromo_cartola
    K = kromo_cartola.importar()
    r6.pose(K, 1, ombro_d=0.05, ombro_e=0.05)
    bs.dobra(K, 1)
    for l in 'de':
        bs.dedos(K, 1, l, 'solta')
    estilo.rosto(K, 1, 'aberto', 'sorriso')
''' + luzes + '''
    foto('1frente', (0, -17, 3.4), (0, 0, 2.95), 58)
    foto('2tres', (-9, -14, 5), (0, 0, 2.95), 58)
    foto('3costas', (8, 14, 5.5), (0, 0, 2.95), 58)
    foto('4rosto', (-2.2, -7, 5.2), (0, 0, 5.0), 80)
    foto('5cima', (3.5, -5.5, 8.2), (0, 0, 5.1), 75)
    r6.pose(K, 2, ombro_d=1.45, ombro_e=-0.4, quadril_d=0.5, quadril_e=-0.4, tronco=0.1)
    bs.dobra(K, 2, cotovelo_d=0.1, cotovelo_e=0.9, joelho_d=0.3, joelho_e=0.9)
    bs.dedos(K, 2, 'd', 'aponta')
    estilo.rosto(K, 2, 'confiante', 'lado')
    cena.frame_set(2)
    foto('6aponta', (-13, -10, 4.6), (0, -0.4, 2.95), 56)

main()
''')
