# Uso: python3 -I ferramentas/sons_fora_do_texto.py PASTA_DA_NARRACAO [--gravacao N] [--detalhe]
#
# Procura, numa gravação da ElevenLabs (PASTA/narracao-bruta.mp3 e PASTA/alinhamento.json, como o
# narrar.py salva), os sons que a voz fez entre as palavras e que não estão no texto: um "hum" ou
# um "ãh" grave antes de uma palavra, quase sempre depois de uma pausa. No gancho do vídeo 01, a
# voz 3 fez três, e o usuário ouviu um ("parece que tem algo antes do 'e'").
#
# Para cada vão entre duas palavras com voz grave dentro (o tom abaixo de 0,8 do normal da
# gravação, por 50 ms ou mais, fora do comecinho da palavra seguinte), mostra o vão quadro a
# quadro e um trecho para o "silenciar" do montagem.json, nos tempos da gravação como veio.
# É uma lista para conferir, não para silenciar direto: o começo de uma palavra que o
# alinhamento marcou tarde (um "l" ou um "e" esticado) também aparece. Com --detalhe, cada
# achado vem com o tom, o volume e os formantes de 10 em 10 ms: a palavra tem os formantes dela
# (o "e" de ligação é um "i", com F2 perto de 2200 Hz); o "hum" tem F1 baixo (uns 250 Hz) e F2
# perto de 1100 a 1400; o "ãh", F1 perto de 550. Ajuste o "de" e o "ate" de modo a parar onde o
# volume cai entre os dois.
import argparse
import json
import os
import sys

import numpy as np
import parselmouth

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

GRAVE = 0.8  # tom abaixo de 0,8 do normal: voz grave (o "hum" do vídeo 01 tinha uns 0,7)
MINIMO = 0.05  # quanto tempo de voz grave, no mínimo, para aparecer na lista (s)
FOLGA_ANTES = 0.03  # o comecinho da palavra seguinte (o alinhamento às vezes marca tarde)
FOLGA_DEPOIS = 0.02  # o fim da palavra de antes


def sons_nos_vaos(y, sr, pal, passo=0.01):
    """Os vãos entre as palavras (pal: [{"texto", "ini", "fim"}]) com voz grave que não é palavra.
    Devolve (achados, tom normal em Hz). Cada achado: {"palavra": índice da palavra depois do vão,
    "de", "ate": onde a voz grave soa, "ms": por quanto tempo, "tom": o tom mediano dela dividido
    pelo normal}."""
    pitch = parselmouth.Sound(np.asarray(y, float), sr).to_pitch(time_step=passo, pitch_floor=75,
                                                                 pitch_ceiling=500)
    tons = [pitch.get_value_at_time(t) for p in pal for t in np.arange(p['ini'], p['fim'], passo)]
    normal = float(np.nanmedian(tons))
    achados = []
    for i in range(1, len(pal)):
        graves = []
        for t in np.arange(pal[i - 1]['fim'] + FOLGA_DEPOIS, pal[i]['ini'] - FOLGA_ANTES, passo):
            f = pitch.get_value_at_time(t)
            if f == f and f < GRAVE * normal:
                graves.append((t, f))
        if len(graves) * passo >= MINIMO - 1e-9:
            achados.append({'palavra': i, 'de': graves[0][0], 'ate': graves[-1][0] + passo,
                            'ms': round(len(graves) * passo * 1000),
                            'tom': float(np.median([f for _, f in graves]) / normal)})
    return achados, normal


def quadros_do_vao(y, sr, a, b, normal, passo=0.01):
    """O vão de a até b, de 10 em 10 ms: um número para voz com tom (o tom dividido pelo normal,
    de 0 a 9 = 0,0 a 0,9 ou mais), "n" para ruído sem tom (respiro) e "." para silêncio."""
    snd = parselmouth.Sound(np.asarray(y, float), sr)
    pitch = snd.to_pitch(time_step=passo, pitch_floor=75, pitch_ceiling=500)
    inten = snd.to_intensity(time_step=passo)
    forte = np.nanpercentile([inten.get_value(t) for t in np.arange(0, len(y) / sr, passo)], 90)
    s = ''
    for t in np.arange(a, b, passo):
        f, v = pitch.get_value_at_time(t), inten.get_value(t)
        s += '.' if (v != v or v < forte - 30) else (str(min(9, int(f / normal * 10))) if f == f else 'n')
    return s


def detalhe(y, sr, a, b, passo=0.01):
    snd = parselmouth.Sound(np.asarray(y, float), sr)
    pitch = snd.to_pitch(time_step=passo, pitch_floor=75, pitch_ceiling=500)
    form = snd.to_formant_burg(time_step=passo, max_number_of_formants=5, maximum_formant=5500)
    inten = snd.to_intensity(time_step=passo)
    for t in np.arange(a, b, passo):
        vals = [pitch.get_value_at_time(t), inten.get_value(t), form.get_value_at_time(1, t),
                form.get_value_at_time(2, t)]
        f0, i, f1, f2 = [v if v == v else 0 for v in vals]
        print(f'      {t:7.3f} s  volume {i:5.1f} dB  tom {f0:5.0f} Hz  F1 {f1:5.0f}  F2 {f2:5.0f}')


def main():
    import montar_teste as mt
    ap = argparse.ArgumentParser(description='Procura sons fora do texto entre as palavras de uma gravação.')
    ap.add_argument('pasta')
    ap.add_argument('--gravacao', type=int, default=1, help='o número da gravação no "audio" do montagem.json')
    ap.add_argument('--detalhe', action='store_true', help='o tom, o volume e os formantes de cada achado')
    a = ap.parse_args()
    y = mt.ler_audio(os.path.join(a.pasta, 'narracao-bruta.mp3'))
    with open(os.path.join(a.pasta, 'alinhamento.json'), encoding='utf-8') as f:
        pal = mt.palavras_do_alinhamento(mt.sem_marcas(json.load(f)))
    achados, normal = sons_nos_vaos(y, mt.SR, pal)
    print(f'{len(pal)} palavras; tom normal da voz: {normal:.0f} Hz; vãos com voz grave: {len(achados)}')
    for x in achados:
        i = x['palavra']
        antes, depois = pal[i - 1], pal[i]
        print(f'\n  "{antes["texto"]}" | "{depois["texto"]}": voz grave por {x["ms"]} ms, de {x["de"]:.2f} a '
              f'{x["ate"]:.2f} s (tom {x["tom"]:.2f} do normal)')
        print(f'    [{antes["fim"]:.2f}] {quadros_do_vao(y, mt.SR, antes["fim"] - 0.05, depois["ini"] + 0.05, normal)}'
              f' [{depois["ini"]:.2f}]')
        print(f'    se for mesmo um som fora do texto: {{"gravacao": {a.gravacao}, "de": {antes["fim"]:.3f}, '
              f'"ate": {depois["ini"]:.3f}}} (ajuste pelo volume e pelos formantes)')
        if a.detalhe:
            detalhe(y, mt.SR, antes['fim'] - 0.05, depois['ini'] + 0.15)


if __name__ == '__main__':
    main()
