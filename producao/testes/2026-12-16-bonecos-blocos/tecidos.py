"""Textura leve das roupas (16/12/2026): "Adicione uma textura leve para as roupas... texturas, profundidade, luz, sombra".

Cada cor de roupa tem um tecido: a trama entra na cor e no relevo (a luz da cena bate nela). Pele não leva nada.
Os secundários não têm a borda preta: a profundidade vem de sombra colorida, borda iluminada e sombra das peças de cima.
"""
import numpy as np

PELES = {'#e6b588', '#f0b88c', '#e8a878', '#c98a5a'}
TIPO = {'#f3f1f1': 'canelado', '#e2e0e2': 'canelado', '#a3a7ae': 'canelado', '#c3c6cc': 'canelado', '#f7f5f3': 'canelado', '#c7c8d1': 'moletom', '#b9bac5': 'moletom', '#8f939b': 'moletom',
        '#fbfafa': 'couro', '#c99b74': 'couro', '#6f9bd6': 'jeans', '#a56be0': 'trico', '#3d6fb5': 'jeans', '#2f57b8': 'brim', '#1c2f6e': 'brim', '#0b0b0d': 'brim', '#3a3550': 'brim', '#8a4fc8': 'trico',
        '#6a2fb4': 'couro', '#f2f2f2': 'couro', '#f1efe8': 'couro', '#d8d6ce': 'couro', '#e8e8e8': 'couro',
        '#6b4024': 'couro', '#3c2414': 'couro', '#1d1b20': 'couro', '#f0c846': 'metal', '#deb646': 'metal'}      # metal = botões e fivela, sem trama
#         quanto muda a cor, quanto soma nos tons escuros, altura do relevo
FORCA = {'canelado': (0.15, 0.0, 1.0), 'moletom': (0.07, 0.012, 0.45), 'malha': (0.10, 0.012, 0.55), 'jeans': (0.20, 0.02, 0.6), 'brim': (0.13, 0.030, 0.7), 'trico': (0.17, 0.015, 1.0),
         'metal': (0.0, 0.0, 0.0), 'couro': (0.07, 0.012, 0.35)}


def borra(a, r):
    """Desfoque simples (três médias), sem depender de biblioteca."""
    k = max(1, int(r))
    for _ in range(3):
        for eixo in (0, 1):
            p = np.pad(a, [(k, k) if i == eixo else (0, 0) for i in (0, 1)], mode='edge')
            c = np.cumsum(np.insert(p, 0, 0, axis=eixo), axis=eixo)
            n = a.shape[eixo]
            a = (np.take(c, range(2 * k + 1, 2 * k + 1 + n), eixo) - np.take(c, range(n), eixo)) / (2 * k + 1)
    return a


def trama(tipo, H, W, rnd):
    """O desenho do fio, de -1 a 1."""
    y, x = np.mgrid[0:H, 0:W].astype(float)
    fino = borra(rnd.normal(size=(H, W)), 1)
    fino /= np.abs(fino).max() * 0.5
    if tipo in ('malha', 'trico'):                                  # colunas de pontos em V
        px, py = (9.14, 8.0) if tipo == 'malha' else (21.3, 18.3)
        v = np.abs((x / px) % 1 - 0.5) * 2
        t = np.cos(2 * np.pi * (y / py + 0.55 * v)) * 0.6 + np.where(v > 0.8, -0.6, 0.25)
        return 0.8 * t + 0.25 * fino
    if tipo == 'canelado':                                          # listras em pé, fundas
        return 1.5 * np.abs(np.cos(np.pi * x / 22)) ** 0.6 - 1 + 0.15 * fino
    if tipo in ('jeans', 'brim'):                                   # diagonal
        p = 10.0 if tipo == 'jeans' else 8.0
        t = np.cos(2 * np.pi * (x + y) / p)
        fio = borra(rnd.normal(size=(H, W // 4 + 1)).repeat(4, 1)[:, :W], 1)
        return 0.6 * t + (0.7 if tipo == 'jeans' else 0.3) * fio / np.abs(fio).max() * 2
    return borra(fino, 2) * 2


def mascara(a, hexa):
    cor = [int(hexa[i:i + 2], 16) for i in (1, 3, 5)]
    return np.all(np.abs(a.astype(int) - cor) <= 1, axis=-1)


def vestir(chapado, pintado, cores, por_cima, forte, semente, rgb):
    """chapado = cores puras (para saber onde é cada tecido); pintado = já com as dobras; por_cima = onde há peça costurada.
    Devolve a cor (uint8) e o relevo (uint8)."""
    H, W = chapado.shape[:2]
    rnd = np.random.default_rng(semente * 7 + W + H)
    out, alt = pintado.astype(float) / 255, np.full((H, W), 0.5)
    pele = np.zeros((H, W), bool)
    for h in PELES:
        pele |= mascara(chapado, h)
    out[pele] = chapado[pele] / 255.0
    tipos = {}
    for h in cores:
        if h not in PELES:
            tipos.setdefault(TIPO.get(h, 'malha'), np.zeros((H, W), bool))
            tipos[TIPO.get(h, 'malha')] |= mascara(chapado, h)
    manchas = borra(rnd.normal(size=(H, W)), 22)
    manchas /= np.abs(manchas).max()
    for tipo, m in tipos.items():
        if m.any():
            mult, soma, rel = FORCA[tipo]
            t = trama(tipo, H, W, rnd)
            out[m] = (out * (1 + mult * t + 0.05 * manchas)[..., None] + (soma * t)[..., None])[m]
            alt[m] = (0.5 + 0.30 * rel * t)[m]
            if tipo == 'jeans':                                     # lavado: mais claro no meio da peça
                yy, xx = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]
                g = np.exp(-(xx ** 2 * 2.2 + yy ** 2 * 1.2)) * 0.16
                out[m] = (out + g[..., None] * (1 - out))[m]
    c = por_cima.astype(float)                                      # bolso, suspensório e zíper: um degrau, com sombra embaixo
    sombra = np.clip(borra(np.roll(c, (9, 5), (0, 1)), 6) - c, 0, 1) * 0.65
    alt += 0.22 * borra(c, 1)
    yy = np.linspace(0, 1, H)[:, None]
    if forte < 0.5:
        e = np.minimum(np.minimum(np.arange(W), np.arange(W)[::-1])[None, :], np.minimum(np.arange(H), np.arange(H)[::-1])[:, None]).astype(float)
        sombra = sombra + 0.42 * np.exp(-(e / min(34, 0.1 * min(H, W))) ** 1.3) + 0.13 * yy ** 2
        out += (0.16 * np.exp(-((e - 7) / 5) ** 2))[..., None] * (1.1 - out)            # a quina pega luz
        out += (0.09 * np.exp(-((yy - 0.12) / 0.2) ** 2))[..., None] * (1 - out)
    tom = np.where(pele[..., None], np.array((0.42, 0.72, 0.85)), np.array((1.0, 0.95, 0.80)))      # sombra: quente na pele, azulada na roupa
    out *= 1 - np.clip(sombra, 0, 0.8)[..., None] * tom
    return (np.clip(out, 0, 1) * 255).astype(np.uint8), (np.clip(alt, 0, 1) * 255).astype(np.uint8)
