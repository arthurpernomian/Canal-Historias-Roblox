# Funções da montagem dos vídeos de teste (B'): palavras e tempos da narração, pausas,
# legenda palavra por palavra, cortes nas linhas do roteiro, zoom e paradas da música.
# Quem usa: montar_teste.py. Testes: test_montagem.py.
import re

import numpy as np

from roteiro_medir import palavras


def _tem_letra(texto):
    return re.search(r'\w', texto) is not None


def palavras_do_alinhamento(alinhamento):
    """Palavras da narração com início e fim em segundos, a partir do alinhamento por
    caractere da ElevenLabs. O tempo vai da primeira à última letra ou algarismo: a
    ElevenLabs põe o silêncio das pausas na vírgula e no ponto, que por isso não contam."""
    car = alinhamento['characters']
    ini = alinhamento['character_start_times_seconds']
    fim = alinhamento['character_end_times_seconds']
    saida, atual = [], None
    for c, s, e in zip(car + [' '], ini + [0.0], fim + [0.0]):
        if c.isspace():
            if atual and atual['ini'] is not None:
                saida.append(atual)
            atual = None
            continue
        if atual is None:
            atual = {'texto': '', 'ini': None, 'fim': None}
        atual['texto'] += c
        if _tem_letra(c):
            if atual['ini'] is None:
                atual['ini'] = s
            atual['fim'] = e
    return saida


def silencios(y, sr, limiar_db=-38.0, minimo=0.1, janela=0.04, passo=0.01):
    """Trechos (início, fim) em segundos em que o volume fica abaixo do limiar,
    medido em dB em relação à janela mais forte do áudio."""
    n, h = int(round(janela * sr)), int(round(passo * sr))
    if len(y) < n:
        return []
    k = 1 + (len(y) - n) // h
    idx = np.arange(n)[None, :] + h * np.arange(k)[:, None]
    rms = np.sqrt((np.asarray(y, float)[idx] ** 2).mean(axis=1))
    db = 20 * np.log10(rms / max(rms.max(), 1e-12) + 1e-12)
    quieto = db < limiar_db
    saida, i = [], 0
    while i < k:
        if quieto[i]:
            j = i
            while j + 1 < k and quieto[j + 1]:
                j += 1
            a, b = i * h / sr, (j * h + n) / sr
            if b - a >= minimo - 1e-9:
                saida.append((a, b))
            i = j + 1
        else:
            i += 1
    return saida


def trechos_mantidos(silencios_, duracao, max_pausa):
    """Partes do áudio que ficam quando cada silêncio maior que max_pausa é encurtado
    para max_pausa. Tira o meio do silêncio e deixa metade de cada lado."""
    trechos, t = [], 0.0
    for a, b in silencios_:
        if b - a > max_pausa:
            metade = max_pausa / 2
            trechos.append((t, a + metade))
            t = b - metade
    trechos.append((t, duracao))
    return trechos


def mapear(t, trechos):
    """Tempo no áudio original -> tempo no áudio com as pausas encurtadas.
    Um tempo que caiu num pedaço cortado vai para o ponto do corte."""
    novo = 0.0
    for a, b in trechos:
        if t < a:
            return novo
        if t <= b:
            return novo + (t - a)
        novo += b - a
    return novo


def texto_da_legenda(palavra):
    """A palavra como aparece na legenda: maiúscula, sem pontuação (o hífen fica)."""
    return re.sub(r'[^\w-]', '', palavra).strip('-').upper()


def marcar_chaves(textos, chaves):
    """Quais palavras ficam em vermelho: as que formam uma expressão-chave inteira."""
    norm = [texto_da_legenda(t) for t in textos]
    marca = [False] * len(norm)
    for chave in chaves:
        partes = [texto_da_legenda(p) for p in chave.split()]
        n = len(partes)
        for i in range(len(norm) - n + 1):
            if norm[i:i + n] == partes:
                for j in range(i, i + n):
                    marca[j] = True
    return marca


def janelas_da_legenda(palavras_, folga=0.4):
    """Cada palavra fica na tela do seu início até o início da seguinte, mas no máximo
    `folga` segundos depois de terminar (numa pausa longa, a tela fica sem legenda)."""
    saida = []
    for i, p in enumerate(palavras_):
        fim = palavras_[i + 1]['ini'] if i + 1 < len(palavras_) else p['fim'] + folga
        saida.append((p['ini'], min(fim, p['fim'] + folga)))
    return saida


def primeira_palavra_das_linhas(narracoes, textos=None):
    """Índice da primeira palavra de cada linha do roteiro. Com `textos` (as palavras da
    narração gerada), confere se a voz leu exatamente o roteiro."""
    inicios, total, tokens = [], 0, []
    for narracao in narracoes:
        inicios.append(total)
        total += palavras(narracao)
        tokens += [t for t in narracao.split() if _tem_letra(t)]
    if textos is not None:
        a = [texto_da_legenda(t) for t in tokens]
        b = [texto_da_legenda(t) for t in textos]
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                raise ValueError(f'palavra {i + 1}: o roteiro diz "{x}" e a narração, "{y}"')
        if len(a) != len(b):
            raise ValueError(f'o roteiro tem {len(a)} palavras e a narração, {len(b)}')
    return inicios


def planos(inicios, fim, antecipa=0.05):
    """(início, fim) de cada plano. O corte vem `antecipa` segundos antes da primeira
    palavra da linha; o primeiro plano começa no zero."""
    cortes = [0.0] + [max(0.0, t - antecipa) for t in inicios[1:]] + [fim]
    return [(cortes[i], cortes[i + 1]) for i in range(len(inicios))]


def janela_do_zoom(largura, altura, zoom, cx, cy):
    """Recorte (x0, y0, x1, y1) de uma imagem com o zoom dado, centrado em (cx, cy)
    (frações da imagem) e empurrado para dentro dela quando passa da borda."""
    w, h = largura / zoom, altura / zoom
    x0 = min(max(cx * largura - w / 2, 0.0), largura - w)
    y0 = min(max(cy * altura - h / 2, 0.0), altura - h)
    return (x0, y0, x0 + w, y0 + h)


def envelope_da_musica(n, sr, paradas, desce=0.04, sobe=0.15, fim_some=1.0):
    """Ganho (0 a 1) da música amostra a amostra. Em cada parada (início, fim) a música
    some: desce até o início e volta depois do fim. No final, some em `fim_some` s."""
    t = np.arange(n) / sr
    g = np.ones(n)
    for a, b in paradas:
        g = np.minimum(g, np.clip((a - t) / desce, 0, 1) + np.clip((t - b) / sobe, 0, 1))
    if fim_some > 0:
        g = np.minimum(g, np.clip((n / sr - t) / fim_some, 0, 1))
    return g
