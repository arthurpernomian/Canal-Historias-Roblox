# Mede o movimento de um vídeo quadro a quadro: os cortes, a câmera (zoom, pan e giro, de um
# quadro para o outro) e o "resto", o que muda na imagem depois de descontar a câmera (em geral,
# os personagens se mexendo). Para cada plano, diz se a câmera anda, quanto, e com qual das curvas
# do Editor de Curvas o caminho dela mais se parece.
#
# Uso: python3 -I ferramentas/medir_movimento.py VIDEO PASTA_SAIDA [--inicio S] [--fim S] [--vertical]
#      --vertical: para Shorts (9:16): mede em pé (270 x 480) e tira da conta a legenda do meio
#      da tela (a dos Shorts do Custki fica entre 60% e 76% da altura)
#      python3 -I ferramentas/medir_movimento.py --resumir PASTA   (refaz o resumo.txt a partir
#      do quadros.csv que já está na PASTA, sem medir o vídeo de novo)
# Saídas, na PASTA_SAIDA: quadros.csv (um quadro por linha), planos.csv (um plano por linha) e
# resumo.txt (os números do vídeo todo, inclusive a "receita": o soco do corte, a deriva da
# câmera e o que os personagens fazem em cada plano).
# Precisa do OpenCV: pip install opencv-python-headless
import argparse
import csv
import math
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from movimento import CURVAS, bezier  # noqa: E402

LARG, ALT = 480, 270          # tamanho em que o vídeo é medido
FAIXA_LEGENDA = (0.78, 0.97, 0.2, 0.8)  # y0, y1, x0, x1 (frações): a legenda não conta como movimento


def quadros(video, inicio, fim):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(inicio)]
    if fim:
        cmd += ['-t', str(fim - inicio)]
    cmd += ['-i', video, '-vf', f'scale={LARG}:{ALT},format=gray', '-f', 'rawvideo', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = LARG * ALT
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(ALT, LARG)
    p.wait()


def fps_do_video(video):
    s = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=r_frame_rate', '-of', 'csv=p=0', video],
                       capture_output=True, text=True, check=True).stdout.strip()
    a, b = s.split('/')
    return float(a) / float(b)


def mascara_valida():
    m = np.ones((ALT, LARG), np.uint8)
    b = int(0.04 * LARG)
    m[:b, :] = m[-b:, :] = 0
    m[:, :b] = m[:, -b:] = 0
    y0, y1, x0, x1 = FAIXA_LEGENDA
    m[int(y0 * ALT):int(y1 * ALT), int(x0 * LARG):int(x1 * LARG)] = 0
    return m


def cantos(cv2, q, mascara):
    return cv2.goodFeaturesToTrack(q, maxCorners=500, qualityLevel=0.01, minDistance=7,
                                   mask=mascara, blockSize=7)


def camera_entre(cv2, a, b, mascara, pa=None):
    """Transformação de semelhança (zoom, giro, deslocamento) que leva o quadro a ao b, e quantos
    pontos concordam com ela. Os pontos são cantos do quadro a, fora das bordas e da faixa da
    legenda (texto parado puxaria a câmera medida para zero), seguidos até o b pelo fluxo óptico
    (Lucas-Kanade, ida e volta), que acha o movimento com fração de pixel: a deriva lenta da
    câmera anda menos de 1 pixel por quadro nesta medição."""
    if pa is None:
        pa = cantos(cv2, a, mascara)
    if pa is None or len(pa) < 12:
        return None, 0
    criterio = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 0.001)
    pb, ok_ida, _ = cv2.calcOpticalFlowPyrLK(a, b, pa, None, winSize=(21, 21), maxLevel=3,
                                             criteria=criterio)
    volta, ok_volta, _ = cv2.calcOpticalFlowPyrLK(b, a, pb, None, winSize=(21, 21), maxLevel=3,
                                                  criteria=criterio)
    erro = np.linalg.norm((volta - pa).reshape(-1, 2), axis=1)
    ok = (ok_ida.ravel() == 1) & (ok_volta.ravel() == 1) & (erro < 0.5)
    if ok.sum() < 12:
        return None, int(ok.sum())
    M, inl = cv2.estimateAffinePartial2D(pa[ok], pb[ok], method=cv2.RANSAC, ransacReprojThreshold=1.0)
    n = int(inl.sum()) if inl is not None else 0
    if M is None or n < 12:
        return None, n
    return M, n


class Camera:
    """Segue a câmera dentro de um plano. Cada quadro é comparado com uma âncora (o primeiro
    quadro do plano), e não só com o quadro anterior: somar medidas de menos de 1 pixel, quadro a
    quadro, exagerava a deriva lenta em uns 20% (medido no vídeo de calibração do teste). O
    movimento de um quadro para o outro sai da diferença entre duas medidas contra a âncora, e a
    soma no plano dá o movimento medido de uma vez. A âncora passa para o quadro anterior quando
    a medida fica fraca (personagens cobrindo o fundo) ou a câmera já andou muito."""
    LONGE = 0.08     # zoom (em log) ou pan (da largura) a partir do qual a âncora muda

    def __init__(self, cv2, mascara):
        self.cv2, self.mascara = cv2, mascara
        self.ancora = None

    def ancorar(self, q):
        self.ancora, self.pts, self.A_ant = q, cantos(self.cv2, q, self.mascara), np.eye(3)

    def _fraca(self, M, n):
        if M is None or self.pts is None or n < max(30, 0.4 * len(self.pts)):
            return True
        dx, dy = pan_do_centro(M)
        return abs(math.log(math.hypot(M[0, 0], M[1, 0]))) > self.LONGE or math.hypot(dx, dy) > self.LONGE

    def seguir(self, ant, q):
        """(M, n): a transformação do quadro anterior ao q, e quantos pontos concordam com a medida."""
        if self.ancora is None:
            self.ancorar(ant)
        M, n = camera_entre(self.cv2, self.ancora, q, self.mascara, self.pts)
        if self._fraca(M, n) and self.ancora is not ant:
            self.ancorar(ant)
            M, n = camera_entre(self.cv2, ant, q, self.mascara, self.pts)
        if M is None:
            self.ancorar(q)
            return None, n
        A = np.vstack([M, [0.0, 0.0, 1.0]])
        passo = (A @ np.linalg.inv(self.A_ant))[:2]
        self.A_ant = A
        return passo, n


def pan_do_centro(M):
    """Quanto o centro da tela anda (dx, dy, em fração da largura). Num zoom puro no centro, o
    pan é zero; o deslocamento da matriz, medido no canto, misturaria zoom com pan."""
    cx, cy = LARG / 2, ALT / 2
    return ((M[0, 0] * cx + M[0, 1] * cy + M[0, 2] - cx) / LARG,
            (M[1, 0] * cx + M[1, 1] * cy + M[1, 2] - cy) / LARG)


def medir(video, inicio=0.0, fim=None):
    import cv2
    fps = fps_do_video(video)
    valida = mascara_valida()
    camera = Camera(cv2, valida)
    linhas, ant, plano = [], None, 1
    pequeno_ant, difs = None, []
    for i, q in enumerate(quadros(video, inicio, fim)):
        t = inicio + i / fps
        pequeno = cv2.GaussianBlur(cv2.resize(q, (96, 54), interpolation=cv2.INTER_AREA), (3, 3), 0)
        lin = {'t': round(t, 3), 'plano': plano, 'corte': 0, 'zoom': 1.0, 'dx': 0.0, 'dy': 0.0,
               'giro': 0.0, 'confianca': 0, 'resto': 0.0, 'cx0': '', 'cy0': '', 'cx1': '', 'cy1': ''}
        if ant is not None:
            d = float(np.mean(cv2.absdiff(pequeno, pequeno_ant)))
            base = float(np.median(difs[-15:])) if difs else 0.0
            difs.append(d)
            if d > 22 and d > 3 * base + 6:
                plano += 1
                lin.update(plano=plano, corte=1)
                camera.ancorar(q)
            else:
                M, n = camera.seguir(ant, q)
                lin['confianca'] = n
                if M is not None:
                    s = math.hypot(M[0, 0], M[1, 0])
                    dx, dy = pan_do_centro(M)
                    lin.update(zoom=round(s, 6), giro=round(math.degrees(math.atan2(M[1, 0], M[0, 0])), 4),
                               dx=round(dx, 6), dy=round(dy, 6))
                # Para o resto, o quadro anterior é alinhado com a medida direta entre os dois, que
                # encaixa melhor de um quadro para o outro; a da âncora acerta o caminho do plano.
                M_direto, _ = camera_entre(cv2, ant, q, valida)
                if M_direto is not None:
                    M = M_direto
                if M is not None:
                    torto = cv2.warpAffine(ant, M, (LARG, ALT), borderMode=cv2.BORDER_REPLICATE)
                else:
                    torto = ant
                dif = cv2.absdiff(torto, q)
                muda = ((dif > 30) & (valida > 0)).astype(np.uint8)
                muda = cv2.morphologyEx(muda, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
                lin['resto'] = round(float(muda.sum()) / float(valida.sum()), 5)
                if muda.sum() > 40:
                    ys, xs = np.nonzero(muda)
                    lin.update(cx0=round(xs.min() / LARG, 3), cy0=round(ys.min() / ALT, 3),
                               cx1=round(xs.max() / LARG, 3), cy1=round(ys.max() / ALT, 3))
        else:
            difs.append(0.0)
        linhas.append(lin)
        ant, pequeno_ant = q, pequeno
    return fps, linhas


def curva_mais_parecida(progresso):
    """progresso: valores de 0 a 1 em tempos iguais. Devolve (nome, erro) da curva mais parecida."""
    n = len(progresso)
    us = [k / (n - 1) for k in range(n)]
    melhor = None
    for nome, p in CURVAS.items():
        erro = math.sqrt(sum((bezier(p, u) - v) ** 2 for u, v in zip(us, progresso)) / n)
        if melhor is None or erro < melhor[1]:
            melhor = (nome, erro)
    return melhor


def resumir_planos(fps, linhas):
    planos = {}
    for lin in linhas:
        planos.setdefault(lin['plano'], []).append(lin)
    saida = []
    for k, ls in sorted(planos.items()):
        dur = len(ls) / fps
        zooms = [math.log(l['zoom']) for l in ls[1:]]
        pans = [math.hypot(l['dx'], l['dy']) for l in ls[1:]]
        zoom_cam = math.exp(sum(zooms)) if zooms else 1.0
        pan_cam = sum(pans)
        restos = [l['resto'] for l in ls[1:]]
        p = {'plano': k, 'inicio': ls[0]['t'], 'fim': round(ls[-1]['t'] + 1 / fps, 3),
             'duracao': round(dur, 2), 'zoom_total': round(zoom_cam, 4),
             'pan_total': round(pan_cam, 4), 'giro_total': round(sum(l['giro'] for l in ls[1:]), 2),
             'resto_medio': round(float(np.mean(restos)), 4) if restos else 0.0,
             'resto_max': round(max(restos), 4) if restos else 0.0,
             'quadros_parados': round(sum(1 for r in restos if r < 0.002) / len(restos), 3) if restos else 1.0,
             'camera': 'parada', 'curva': '', 'erro_curva': '', 'mexe_de': '', 'mexe_ate': ''}
        # A câmera anda? Pelo zoom acumulado (2% ou mais) ou pelo pan acumulado (2% da largura).
        anda_zoom = abs(zoom_cam - 1) >= 0.02
        anda_pan = pan_cam >= 0.02
        if anda_zoom or anda_pan:
            p['camera'] = 'zoom' if anda_zoom and not anda_pan else ('pan' if anda_pan and not anda_zoom else 'zoom+pan')
            vel = [abs(z) for z in zooms] if anda_zoom else pans
            caminho = np.cumsum([0.0] + (zooms if anda_zoom else pans))
            vmax = max(vel) if vel else 0
            mexe = [j for j, v in enumerate(vel) if v > 0.08 * vmax]
            if mexe and vmax > 0:
                a, b = mexe[0], mexe[-1] + 1
                trecho = caminho[a:b + 1]
                if len(trecho) >= 6 and abs(trecho[-1] - trecho[0]) > 1e-6:
                    prog = [(v - trecho[0]) / (trecho[-1] - trecho[0]) for v in trecho]
                    nome, erro = curva_mais_parecida(prog)
                    p.update(curva=nome, erro_curva=round(erro, 3),
                             mexe_de=round(a / fps, 2), mexe_ate=round(b / fps, 2))
        saida.append(p)
    return saida


def receita(fps, linhas):
    """Os números que viram receita de montagem (cerebro/biblioteca/movimento.md):
    - soco: o zoom dos primeiros 0,2 s de cada plano (o "soco" no corte);
    - deriva: a velocidade da câmera depois disso (zoom em fração por segundo; pan em fração da
      largura por segundo). Só entram planos de 1 s ou mais com a câmera bem medida;
    - personagens: cada plano de 0,5 s ou mais vai para uma das 4 classes, pelo "resto" de cada
      quadro (parado, troca seca de pose ou expressão, mexendo boa parte do plano, ou pequenos
      movimentos)."""
    por = {}
    for lin in linhas:
        por.setdefault(int(lin['plano']), []).append(lin)
    n_soco = max(1, round(0.2 * fps))
    socos, dz, dp = [], [], []
    classes = {'parado': 0, 'troca': 0, 'mexendo': 0, 'pequenos': 0}
    for ls in por.values():
        z = [math.log(float(lin['zoom'])) for lin in ls[1:]]
        pan = [math.hypot(float(lin['dx']), float(lin['dy'])) for lin in ls[1:]]
        if len(ls) >= fps and all(int(lin['confianca']) >= 20 for lin in ls[1:]):
            socos.append(sum(z[:n_soco]))
            resto_t = (len(z) - n_soco) / fps
            dz.append(sum(z[n_soco:]) / resto_t)
            dp.append(sum(pan[n_soco:]) / resto_t)
        r = [float(lin['resto']) for lin in ls[1:]]
        if len(r) < round(0.5 * fps):
            continue
        altos = sum(1 for v in r if v > 0.004)
        quietos = sum(1 for v in r if v < 0.001)
        if not altos and quietos > 0.85 * len(r):
            classes['parado'] += 1
        elif altos <= 4 and quietos > 0.8 * len(r):
            classes['troca'] += 1
        elif altos > 0.3 * len(r):
            classes['mexendo'] += 1
        else:
            classes['pequenos'] += 1
    med = lambda x: float(np.median(x)) if x else 0.0
    return {'planos_limpos': len(socos),
            'soco': math.exp(med(socos)) - 1,
            'planos_com_soco': sum(1 for s in socos if s > math.log(1.01)) / len(socos) if socos else 0.0,
            'deriva_zoom': med(dz), 'deriva_zoom_quartis': tuple(np.percentile(dz, [25, 75])) if dz else (0, 0),
            'deriva_pan': med(dp), 'deriva_pan_quartis': tuple(np.percentile(dp, [25, 75])) if dp else (0, 0),
            'classes': classes}


def linhas_da_receita(r):
    n = sum(r['classes'].values()) or 1
    c = r['classes']
    return [
        f'Receita (planos de 1 s ou mais, com a câmera bem medida: {r["planos_limpos"]})',
        f'  soco no corte (zoom nos primeiros 0,2 s): mediana {100 * r["soco"]:.1f}%; '
        f'planos com soco acima de 1%: {100 * r["planos_com_soco"]:.0f}%',
        f'  deriva do zoom depois do soco: mediana {100 * r["deriva_zoom"]:.2f}% por s '
        f'(quartis {100 * r["deriva_zoom_quartis"][0]:.2f} a {100 * r["deriva_zoom_quartis"][1]:.2f})',
        f'  deriva do pan: mediana {100 * r["deriva_pan"]:.2f}% da largura por s '
        f'(quartis {100 * r["deriva_pan_quartis"][0]:.2f} a {100 * r["deriva_pan_quartis"][1]:.2f})',
        f'Personagens (planos de 0,5 s ou mais: {n}): parados {100 * c["parado"] / n:.0f}%, '
        f'troca seca de pose ou expressão {100 * c["troca"] / n:.0f}%, '
        f'mexendo boa parte do plano {100 * c["mexendo"] / n:.0f}%, '
        f'pequenos movimentos {100 * c["pequenos"] / n:.0f}%',
    ]


def escrever(pasta, fps, linhas, planos, com_quadros=True):
    """Grava planos.csv e resumo.txt (e quadros.csv, menos ao refazer o resumo de uma pasta do
    repositório, onde os quadros já estão em quadros.csv.gz)."""
    os.makedirs(pasta, exist_ok=True)
    if com_quadros:
        with open(os.path.join(pasta, 'quadros.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(linhas[0]))
            w.writeheader()
            w.writerows(linhas)
    with open(os.path.join(pasta, 'planos.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(planos[0]))
        w.writeheader()
        w.writerows(planos)
    dur = len(linhas) / fps
    anda = [p for p in planos if p['camera'] != 'parada']
    curvas = {}
    for p in anda:
        if p['curva']:
            curvas[p['curva']] = curvas.get(p['curva'], 0) + 1
    tempo_anda = sum(p['duracao'] for p in anda)
    resumo = [
        f'Duração medida: {dur:.1f} s ({len(linhas)} quadros a {fps:g} por segundo)',
        f'Planos: {len(planos)}; cortes: {len(planos) - 1} ({(len(planos) - 1) / dur * 60:.1f} cortes por minuto; conta corrigida em 26/12/2026: cortes = planos - 1)',
        f'Planos com a câmera andando: {len(anda)} de {len(planos)} ({100 * len(anda) / len(planos):.0f}%), '
        f'{100 * tempo_anda / dur:.0f}% do tempo',
        '  por tipo: ' + ', '.join(f'{t}: {sum(1 for p in anda if p["camera"] == t)}'
                                    for t in ('zoom', 'pan', 'zoom+pan')),
        '  curvas mais parecidas: ' + ', '.join(f'{k}: {v}' for k, v in sorted(curvas.items(), key=lambda x: -x[1])),
    ]
    zs = [p['zoom_total'] for p in anda if p['camera'] in ('zoom', 'zoom+pan')]
    if zs:
        resumo.append(f'  zoom: mediana {np.median(zs):.3f}x; aproxima em {sum(1 for z in zs if z > 1)}, '
                      f'afasta em {sum(1 for z in zs if z < 1)}')
    rm = [p['resto_medio'] for p in planos]
    resumo += [
        f'Movimento dos personagens (resto): mediana por plano {np.median(rm):.4f}; '
        f'planos quase parados (resto < 0,002): {sum(1 for r in rm if r < 0.002)} de {len(planos)}',
        f'Quadros sem nada mudando além da câmera: '
        f'{100 * sum(1 for l in linhas if not int(l["corte"]) and float(l["resto"]) < 0.002) / len(linhas):.0f}%',
    ]
    resumo += linhas_da_receita(receita(fps, linhas))
    open(os.path.join(pasta, 'resumo.txt'), 'w').write('\n'.join(resumo) + '\n')
    print('\n'.join(resumo))


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--resumir':
        pasta = sys.argv[2]
        caminho = os.path.join(pasta, 'quadros.csv')
        do_gz = not os.path.exists(caminho) and os.path.exists(caminho + '.gz')  # como fica no repositório
        if do_gz:
            import gzip
            linhas = list(csv.DictReader(gzip.open(caminho + '.gz', 'rt')))
        else:
            linhas = list(csv.DictReader(open(caminho)))
        for lin in linhas:
            for k in ('t', 'zoom', 'dx', 'dy', 'giro', 'resto'):
                lin[k] = float(lin[k])
            for k in ('plano', 'corte', 'confianca'):
                lin[k] = int(lin[k])
        # os tempos estão arredondados em milésimos: a conta vai do primeiro ao último quadro
        fps = round((len(linhas) - 1) / (linhas[-1]['t'] - linhas[0]['t']), 3)
        escrever(pasta, fps, linhas, resumir_planos(fps, linhas), com_quadros=not do_gz)
        return
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('pasta')
    ap.add_argument('--inicio', type=float, default=0.0)
    ap.add_argument('--fim', type=float, default=None)
    ap.add_argument('--vertical', action='store_true')
    a = ap.parse_args()
    if a.vertical:
        global LARG, ALT, FAIXA_LEGENDA
        LARG, ALT = 270, 480
        FAIXA_LEGENDA = (0.60, 0.76, 0.1, 0.9)
    fps, linhas = medir(a.video, a.inicio, a.fim)
    escrever(a.pasta, fps, linhas, resumir_planos(fps, linhas))


if __name__ == '__main__':
    main()
