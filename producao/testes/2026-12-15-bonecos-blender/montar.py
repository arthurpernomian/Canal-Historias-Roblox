"""Monta o vídeo com o montar.py do teste R6 (voz, música, efeitos e legenda iguais), sem precisar do OpenCV:
aqui o tamanho do quadro é lido do próprio PNG. Uso: python montar.py PASTA_QUADROS SAIDA.mp4 --qps 30"""
import importlib.util
import os
import struct
import sys
import types


class _Img:
    def __init__(self, arq):
        with open(arq, 'rb') as f:
            larg, alt = struct.unpack('>II', f.read(24)[16:24])
        self.shape = (alt, larg, 3)


if __name__ == '__main__':
    sys.modules['cv2'] = types.SimpleNamespace(imread=_Img)
    arq = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '2026-12-15-kromo-r6', 'montar.py')
    spec = importlib.util.spec_from_file_location('montar_r6', arq)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    antes = m.legenda_ass

    def legenda(arq, larg, alt):                           # mais baixa (74%): a 62% tapava o rosto do Kromo de cabeça maior
        antes(arq, larg, alt)
        txt = open(arq, encoding='utf-8').read()
        y0, y1 = round(alt * 0.62), round(alt * 0.74)
        open(arq, 'w', encoding='utf-8').write(txt.replace(f'\\pos({larg // 2},{y0})', f'\\pos({larg // 2},{y1})'))
    m.legenda_ass = legenda
    sys.exit(m.main())
