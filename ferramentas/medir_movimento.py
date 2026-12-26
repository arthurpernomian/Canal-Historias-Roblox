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
# Revisão de 26/12/2026 (bíblia padrão): R15 o relógio é o tempo de apresentação de cada quadro (vídeo de taxa
# variável, erro do decodificador, vídeo truncado, vídeo de um quadro); R16 câmera, sujeito e erro de rastreio
# separados (sem rastreio = faltante, giro conta como câmera andando); R37 definições em segundos e movimento
# líquido e percorrido. Detalhes nas docstrings de medir, resumir_planos e receita; meta em planos.csv.meta.json.
# Precisa do OpenCV: pip install opencv-python-headless
import argparse
import csv
import math
import os
import queue
import re
import subprocess
import sys
import threading

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# R25 (revisão 26/12/2026): numa instalação sem o movimento.py, a importação quebrava o programa inteiro.
# Agora só a "curva mais parecida" depende dele: sem ele, a coluna da curva fica em branco e o motivo é avisado.
try:
    from movimento import CURVAS, bezier  # noqa: E402
except ImportError as _erro_movimento:  # pragma: no cover - depende da instalação
    CURVAS, bezier = None, None
    AVISO_MOVIMENTO = (f'medir_movimento: não achei o ferramentas/movimento.py ({_erro_movimento}); '
                       'a câmera e o resto são medidos, mas a coluna "curva" fica em branco.')
else:
    AVISO_MOVIMENTO = None
try:
    from biblia_comum import gravar_meta, hash_arquivo  # noqa: E402
except ImportError:  # pragma: no cover - depende da instalação
    gravar_meta = hash_arquivo = None

LARG, ALT = 480, 270          # tamanho em que o vídeo é medido
FAIXA_LEGENDA = (0.78, 0.97, 0.2, 0.8)  # y0, y1, x0, x1 (frações): a legenda não conta como movimento

# R37 (revisão 26/12/2026): toda definição de tempo está em SEGUNDOS, nunca em número de quadros, para que a
# mesma animação em 24, 30 e 60 qps dê os mesmos números.
SOCO_S = 0.2              # o "soco" (impulso) é o zoom acumulado nos primeiros 0,2 s do plano
JANELA_IMPULSO_S = 0.5    # o impulso é medido contra o caminho feito nos primeiros 0,5 s
PLANO_LIMPO_S = 1.0       # a receita (soco e deriva) só usa planos de 1 s ou mais
CLASSE_MIN_S = 0.5        # a classe dos personagens só sai de planos de 0,5 s ou mais
TROCA_MAX_S = 4 / 30      # "troca seca": até 0,133 s de quadros mudando (eram 4 quadros a 30 qps)
QPS_REF = 30              # o resto de um quadro é normalizado como se o vídeo tivesse 30 qps
COBERTURA_MIN = 0.5       # R16: com câmera medida em menos da metade do plano, o plano fica "sem_rastreio"
GIRO_ANDA_GRAUS = 2.0     # R16: giro percorrido a partir do qual a câmera não está parada
EPS = 1e-6


def _ler_erros(fluxo, fila, avisos):
    """Lê o stderr do ffmpeg: os tempos do showinfo vão para a fila; o resto que parece erro vira aviso."""
    padrao_n = re.compile(r'Parsed_showinfo.*\bn:\s*\d+.*\bpts_time:\s*(\S+)')
    padrao_d = re.compile(r'\bduration_time:\s*(\S+)')
    for linha in iter(fluxo.readline, b''):
        texto = linha.decode('utf-8', 'replace')
        m = padrao_n.search(texto)
        if m:
            d = padrao_d.search(texto)
            try:
                t = float(m.group(1))
            except ValueError:
                t = None
            try:
                dur = float(d.group(1)) if d else None
            except ValueError:
                dur = None
            fila.put((t, dur))
        elif re.search(r'error|invalid|corrupt|truncat|partial|missing', texto, re.I):
            avisos.append(texto.strip())
    fila.put(None)


def quadros_com_tempo(video, inicio=0.0, fim=None, info=None):
    """R15 (revisão 26/12/2026): gera (t, dq, quadro) com o TEMPO DE APRESENTAÇÃO de cada quadro.

    Antes, o tempo saía de inicio + i / fps nominal e o ffmpeg podia repetir quadros para fechar uma taxa fixa
    (um vídeo de taxa variável com 40 quadros virou 59 linhas). Agora o ffmpeg passa os quadros como vêm
    (-fps_mode passthrough), o showinfo dá o pts de cada um e dq é a duração do quadro (até o próximo; o último
    usa a duração que o arquivo declara). Para com erro claro se o decodificador falhar; marca em `info` o vídeo
    truncado (sobrou um quadro pela metade ou o arquivo declara mais duração do que foi lido) e os avisos."""
    if info is None:
        info = {}
    info.update(avisos=[], truncado=False, quadros=0)
    inicio_arquivo = _inicio_do_arquivo(video)
    cmd = ['ffmpeg', '-hide_banner', '-nostdin', '-loglevel', 'info', '-copyts']
    if inicio:
        cmd += ['-ss', f'{inicio:.6f}']
    if fim:
        cmd += ['-t', f'{fim - inicio:.6f}']
    cmd += ['-i', video, '-map', '0:v:0', '-fps_mode', 'passthrough',
            '-vf', f'showinfo,scale={LARG}:{ALT},format=gray', '-f', 'rawvideo', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    fila = queue.Queue()
    leitor = threading.Thread(target=_ler_erros, args=(p.stderr, fila, info['avisos']), daemon=True)
    leitor.start()
    n = LARG * ALT
    anterior = None   # (t, dur_declarada, quadro) esperando o próximo para saber a duração
    tempos_vistos = []
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            if b:
                info['truncado'] = True
                info['avisos'].append(f'sobrou um quadro incompleto ({len(b)} de {n} bytes)')
            break
        item = fila.get(timeout=60)
        if item is None:   # o showinfo acabou antes dos quadros: não dá para dar o tempo
            raise SystemExit(f'{video}: o ffmpeg mandou um quadro sem tempo de apresentação')
        t, dur = item
        if t is None:
            raise SystemExit(f'{video}: quadro sem tempo de apresentação (pts)')
        t -= inicio_arquivo
        q = np.frombuffer(b, np.uint8).reshape(ALT, LARG)
        if anterior is not None:
            ta, _, qa = anterior
            yield ta, max(t - ta, 0.0), qa
        anterior = (t, dur, q)
        tempos_vistos.append(t)
        info['quadros'] += 1
    p.stdout.close()
    codigo = p.wait()
    leitor.join(timeout=10)
    if codigo != 0:
        detalhe = '; '.join(info['avisos'][-3:]) or f'código {codigo}'
        raise SystemExit(f'{video}: o decodificador falhou ({detalhe}); nada foi medido')
    if anterior is None:
        raise SystemExit(f'{video}: nenhum quadro lido')
    ta, dur, qa = anterior
    if not dur or dur <= 0:
        difs = np.diff(tempos_vistos)
        dur = float(np.median(difs)) if len(difs) else None
        if not dur or dur <= 0:
            nominal = fps_do_video(video)
            dur = 1.0 / nominal if nominal else 0.0
    declarada = _duracao_do_arquivo(video)
    if declarada and not fim and declarada - inicio_arquivo - (ta + dur) > 0.5:
        info['truncado'] = True
        info['avisos'].append(f'o arquivo declara {declarada:.2f} s, mas só {ta + dur:.2f} s foram lidos')
    yield ta, dur, qa


def quadros(video, inicio, fim):
    """Só os quadros (compatível com quem já usava). Os tempos estão em quadros_com_tempo."""
    for _, _, q in quadros_com_tempo(video, inicio, fim):
        yield q


def _ffprobe(video, entradas):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', entradas,
                        '-of', 'csv=p=0', video], capture_output=True, text=True)
    return r.stdout.strip().splitlines()[0] if r.returncode == 0 and r.stdout.strip() else ''


def _inicio_do_arquivo(video):
    try:
        return float(_ffprobe(video, 'format=start_time').split(',')[0])
    except ValueError:
        return 0.0


def _duracao_do_arquivo(video):
    try:
        return float(_ffprobe(video, 'format=duration').split(',')[0])
    except ValueError:
        return None


def fps_do_video(video):
    """Taxa nominal (só para referência: os tempos vêm do pts de cada quadro). None se o arquivo não diz."""
    s = _ffprobe(video, 'stream=r_frame_rate')
    try:
        a, b = s.split('/')
        return float(a) / float(b) if float(b) and float(a) else None
    except ValueError:
        return None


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


def camera_entre(cv2, a, b, mascara, pa=None, info=None):
    """Transformação de semelhança (zoom, giro, deslocamento) que leva o quadro a ao b, e quantos
    pontos concordam com ela. Os pontos são cantos do quadro a, fora das bordas e da faixa da
    legenda (texto parado puxaria a câmera medida para zero), seguidos até o b pelo fluxo óptico
    (Lucas-Kanade, ida e volta), que acha o movimento com fração de pixel: a deriva lenta da
    câmera anda menos de 1 pixel por quadro nesta medição.

    R16 (revisão 26/12/2026): `info` (se vier) recebe 'pontos' (cantos achados) e 'erro_px' (mediana do erro de
    reprojeção dos pontos que concordam), para separar a câmera do erro do rastreio."""
    if pa is None:
        pa = cantos(cv2, a, mascara)
    if info is not None:
        info.update(pontos=0 if pa is None else len(pa), erro_px=None)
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
    if info is not None:
        dentro_ = inl.ravel() == 1
        origem = pa[ok].reshape(-1, 2)[dentro_]
        destino = pb[ok].reshape(-1, 2)[dentro_]
        previsto = origem @ M[:, :2].T + M[:, 2]
        info['erro_px'] = float(np.median(np.linalg.norm(previsto - destino, axis=1)))
    return M, n


class Camera:
    """Segue a câmera dentro de um plano. Cada quadro é comparado com uma âncora (o primeiro
    quadro do plano), e não só com o quadro anterior: somar medidas de menos de 1 pixel, quadro a
    quadro, exagerava a deriva lenta em uns 20% (medido no vídeo de calibração do teste). O
    movimento de um quadro para o outro sai da diferença entre duas medidas contra a âncora, e a
    soma no plano dá o movimento medido de uma vez. A âncora passa para o quadro anterior quando
    a medida fica fraca (personagens cobrindo o fundo) ou a câmera já andou muito."""
    LONGE = 0.08     # zoom (em log) ou pan (da largura) a partir do qual a âncora muda
    LONGE_GIRO = 5.0  # R16: giro (graus) a partir do qual a âncora muda (um giro de 30° perdia os pontos)

    def __init__(self, cv2, mascara):
        self.cv2, self.mascara = cv2, mascara
        self.ancora = None
        self.ultimo = {'pontos': 0, 'erro_px': None}

    def ancorar(self, q):
        self.ancora, self.pts, self.A_ant = q, cantos(self.cv2, q, self.mascara), np.eye(3)

    def _fraca(self, M, n):
        if M is None or self.pts is None or n < max(30, 0.4 * len(self.pts)):
            return True
        dx, dy = pan_do_centro(M)
        giro = abs(math.degrees(math.atan2(M[1, 0], M[0, 0])))
        return (abs(math.log(math.hypot(M[0, 0], M[1, 0]))) > self.LONGE or math.hypot(dx, dy) > self.LONGE
                or giro > self.LONGE_GIRO)

    def seguir(self, ant, q):
        """(M, n): a transformação do quadro anterior ao q, e quantos pontos concordam com a medida.
        Em self.ultimo ficam 'pontos' (cantos da âncora usada) e 'erro_px' (R16)."""
        if self.ancora is None:
            self.ancorar(ant)
        info = {}
        M, n = camera_entre(self.cv2, self.ancora, q, self.mascara, self.pts, info)
        if self._fraca(M, n) and self.ancora is not ant:
            self.ancorar(ant)
            info = {}
            M, n = camera_entre(self.cv2, ant, q, self.mascara, self.pts, info)
        self.ultimo = info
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


def medir(video, inicio=0.0, fim=None, info=None):
    """Mede o vídeo e devolve (fps, linhas). fps = taxa média real (quadros - 1) ÷ (último t - primeiro t).

    Colunas novas (revisão 26/12/2026), depois das antigas:
    - dq: duração do quadro em s (R15: do tempo de apresentação, não de 1 / fps);
    - camera_estado (R16): 'inicio', 'corte', 'medida', 'sem_textura' (menos de 12 cantos: parede lisa) ou
      'falhou' (havia pontos, mas a câmera não fechou). Fora de 'medida', a câmera do quadro é FALTANTE: as
      colunas antigas zoom/dx/dy/giro ficam neutras (1, 0, 0, 0) só para quem lê o CSV antigo
      (conferir_padrao.ler_quadros), e todos os resumos daqui pulam esses quadros;
    - pontos, cobertura (pontos que concordam com a câmera ÷ pontos achados = quanto do fundo está estável) e
      erro_px (erro de rastreio, mediana da reprojeção);
    - sujeito: o que muda depois de descontar a câmera; VAZIO quando a câmera não foi medida (antes saía o resto
      sem desconto, que mistura câmera com personagem). A coluna antiga 'resto' continua como era."""
    import cv2
    if info is None:
        info = {}
    valida = mascara_valida()
    camera = Camera(cv2, valida)
    linhas, ant, plano = [], None, 1
    pequeno_ant, difs = None, []
    for t, dq, q in quadros_com_tempo(video, inicio, fim, info):
        pequeno = cv2.GaussianBlur(cv2.resize(q, (96, 54), interpolation=cv2.INTER_AREA), (3, 3), 0)
        lin = {'t': round(t, 6), 'plano': plano, 'corte': 0, 'zoom': 1.0, 'dx': 0.0, 'dy': 0.0,
               'giro': 0.0, 'confianca': 0, 'resto': 0.0, 'cx0': '', 'cy0': '', 'cx1': '', 'cy1': '',
               'dq': round(dq, 6), 'camera_estado': 'inicio', 'pontos': '', 'cobertura': '', 'erro_px': '',
               'sujeito': ''}
        if ant is not None:
            d = float(np.mean(cv2.absdiff(pequeno, pequeno_ant)))
            base = float(np.median(difs[-15:])) if difs else 0.0
            difs.append(d)
            if d > 22 and d > 3 * base + 6:
                plano += 1
                lin.update(plano=plano, corte=1, camera_estado='corte')
                camera.ancorar(q)
            else:
                M, n = camera.seguir(ant, q)
                pontos = int(camera.ultimo.get('pontos') or 0)
                lin['confianca'] = n
                lin['pontos'] = pontos
                lin['cobertura'] = round(n / pontos, 4) if pontos else 0.0
                if M is not None:
                    s = math.hypot(M[0, 0], M[1, 0])
                    dx, dy = pan_do_centro(M)
                    lin.update(zoom=round(s, 6), giro=round(math.degrees(math.atan2(M[1, 0], M[0, 0])), 4),
                               dx=round(dx, 6), dy=round(dy, 6), camera_estado='medida')
                    if camera.ultimo.get('erro_px') is not None:
                        lin['erro_px'] = round(camera.ultimo['erro_px'], 4)
                else:
                    lin['camera_estado'] = 'sem_textura' if pontos < 12 else 'falhou'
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
                if lin['camera_estado'] == 'medida':
                    lin['sujeito'] = lin['resto']
                if muda.sum() > 40:
                    ys, xs = np.nonzero(muda)
                    lin.update(cx0=round(xs.min() / LARG, 3), cy0=round(ys.min() / ALT, 3),
                               cx1=round(xs.max() / LARG, 3), cy1=round(ys.max() / ALT, 3))
        else:
            difs.append(0.0)
        linhas.append(lin)
        ant, pequeno_ant = q, pequeno
    return fps_das_linhas(linhas), linhas

# ---------------------------------------------------------------- leitura tolerante das linhas


def _num(lin, chave):
    """Número da coluna, ou None se faltar ou vier vazia (linhas lidas de CSV chegam como texto)."""
    v = lin.get(chave)
    if v is None or v == '':
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def camera_ok(lin):
    """R16: a câmera deste quadro foi medida? Arquivos antigos (sem camera_estado): confiança de 12 pontos ou
    mais, que era o mínimo para a medida existir."""
    estado = lin.get('camera_estado')
    if estado not in (None, ''):
        return estado == 'medida'
    c = _num(lin, 'confianca')
    return c is not None and c >= 12


def sujeito_do_quadro(lin):
    """R16: o movimento do sujeito (depois de descontar a câmera); None se a câmera não foi medida."""
    if lin.get('camera_estado') not in (None, ''):
        return _num(lin, 'sujeito') if camera_ok(lin) else None
    return _num(lin, 'resto') if camera_ok(lin) else None


def fps_das_linhas(linhas, padrao=None):
    """Taxa média real; com um quadro só, sai da duração do quadro (R15: nada de dividir por zero)."""
    if len(linhas) >= 2:
        span = float(linhas[-1]['t']) - float(linhas[0]['t'])
        if span > 0:
            return (len(linhas) - 1) / span
    dq = _num(linhas[0], 'dq') if linhas else None
    if dq:
        return 1.0 / dq
    return padrao or 30.0


def duracoes(linhas, fps):
    """dq de cada linha: a coluna dq; sem ela, até o próximo quadro; o último, 1 / fps."""
    out = []
    for k, lin in enumerate(linhas):
        dq = _num(lin, 'dq')
        if dq is None:
            dq = (float(linhas[k + 1]['t']) - float(lin['t'])) if k + 1 < len(linhas) else 1.0 / fps
        out.append(max(dq, 0.0))
    return out


def _por_plano(linhas, fps):
    dqs = duracoes(linhas, fps)
    planos = {}
    for lin, dq in zip(linhas, dqs):
        planos.setdefault(int(float(lin['plano'])), []).append((lin, dq))
    return planos


def curva_mais_parecida(progresso):
    """progresso: valores de 0 a 1 em tempos iguais. Devolve (nome, erro) da curva mais parecida."""
    if CURVAS is None:
        return ('', None)
    n = len(progresso)
    us = [k / (n - 1) for k in range(n)]
    melhor = None
    for nome, p in CURVAS.items():
        erro = math.sqrt(sum((bezier(p, u) - v) ** 2 for u, v in zip(us, progresso)) / n)
        if melhor is None or erro < melhor[1]:
            melhor = (nome, erro)
    return melhor


def _no_tempo(taus, acumulado, tau):
    """Valor do caminho acumulado no tempo tau (s desde o início do plano), interpolado entre quadros (R37)."""
    return float(np.interp(tau, taus, acumulado))


def impulso_do_caminho(taus, acumulado):
    """R37 (revisão 26/12/2026): duração do impulso em SEGUNDOS, igual em 24, 30 ou 60 qps.

    taus começa em 0 (início do plano) e acumulado é o caminho PERCORRIDO (sempre crescente). O impulso existe
    quando os primeiros 0,2 s levam pelo menos 60% do caminho dos primeiros 0,5 s; a duração é o tempo em que o
    caminho chega a 90% do caminho de 0,5 s, interpolado entre quadros. Sem impulso: None."""
    if len(taus) < 2 or taus[-1] < JANELA_IMPULSO_S - EPS:
        return None
    total = _no_tempo(taus, acumulado, JANELA_IMPULSO_S)
    if total <= 0 or _no_tempo(taus, acumulado, SOCO_S) < 0.6 * total:
        return None
    alvo = 0.9 * total
    for k in range(1, len(taus)):
        if acumulado[k] >= alvo:
            a, b = acumulado[k - 1], acumulado[k]
            frac = (alvo - a) / (b - a) if b > a else 0.0
            return round(taus[k - 1] + frac * (taus[k] - taus[k - 1]), 4)
    return None


def resumir_planos(fps, linhas):
    """Um resumo por plano. Revisão 26/12/2026:
    - R16: só os quadros com a câmera medida entram nas contas; 'cobertura_camera' é a fração do tempo do plano
      com câmera medida; abaixo de 50%, camera = 'sem_rastreio' e os totais da câmera ficam vazios (faltante,
      não zero). A câmera é 'parada' só quando foi medida e não andou; o giro entra na conta (um giro de 30°
      era classificado como parada). Também saem rotação, cobertura de pontos, erro de rastreio e oscilação.
    - R37: líquido E percorrido do zoom, do pan e do giro (ida e volta não zera o percurso); os tempos
      (duração, mexe_de, mexe_ate, impulso_s) saem dos tempos dos quadros, em segundos."""
    saida = []
    for k, itens in sorted(_por_plano(linhas, fps).items()):
        ls = [lin for lin, _ in itens]
        t0 = float(ls[0]['t'])
        fim = float(ls[-1]['t']) + itens[-1][1]
        passos = ls[1:]
        medidos = [lin for lin in passos if camera_ok(lin)]
        tempo_passos = sum(dq for _, dq in itens[:-1]) if len(itens) > 1 else 0.0
        # o passo k vai do quadro k-1 ao k: dura o dq do quadro k-1
        dur_passo = {id(itens[j][0]): itens[j - 1][1] for j in range(1, len(itens))}
        tempo_medido = sum(dur_passo[id(lin)] for lin in medidos)
        cobertura_cam = tempo_medido / tempo_passos if tempo_passos > 0 else None
        sujeitos = [v for v in (sujeito_do_quadro(lin) for lin in passos) if v is not None]
        coberturas = [v for v in (_num(lin, 'cobertura') for lin in medidos) if v is not None]
        erros = [v for v in (_num(lin, 'erro_px') for lin in medidos) if v is not None]
        p = {'plano': k, 'inicio': round(t0, 6), 'fim': round(fim, 6),
             'duracao': round(fim - t0, 4), 'zoom_total': '', 'pan_total': '', 'giro_total': '',
             'resto_medio': round(float(np.mean(sujeitos)), 4) if sujeitos else '',
             'resto_max': round(max(sujeitos), 4) if sujeitos else '',
             'quadros_parados': (round(sum(1 for r in sujeitos if r < 0.002) / len(sujeitos), 3)
                                 if sujeitos else ''),
             'camera': 'parada', 'curva': '', 'erro_curva': '', 'mexe_de': '', 'mexe_ate': '',
             'cobertura_camera': round(cobertura_cam, 3) if cobertura_cam is not None else '',
             'cobertura_pontos': round(float(np.median(coberturas)), 3) if coberturas else '',
             'erro_rastreio_px': round(float(np.median(erros)), 3) if erros else '',
             'zoom_liquido': '', 'zoom_percorrido': '', 'pan_liquido': '', 'pan_percorrido': '',
             'giro_liquido': '', 'giro_percorrido': '', 'oscilacao_zoom': '', 'oscilacao_pan': '',
             'oscilacao_giro': '', 'impulso_s': '', 'soco_zoom': ''}
        if not passos:
            p['camera'] = 'sem_medida'   # um quadro só: não há movimento para medir
            saida.append(p)
            continue
        if cobertura_cam is None or cobertura_cam < COBERTURA_MIN:
            p['camera'] = 'sem_rastreio'
            saida.append(p)
            continue
        zooms = [math.log(float(lin['zoom'])) for lin in medidos]
        dxs = [float(lin['dx']) for lin in medidos]
        dys = [float(lin['dy']) for lin in medidos]
        pans = [math.hypot(a, b) for a, b in zip(dxs, dys)]
        giros = [float(lin['giro']) for lin in medidos]
        zoom_cam = math.exp(sum(zooms))
        zoom_perc = sum(abs(z) for z in zooms)
        pan_liq, pan_perc = math.hypot(sum(dxs), sum(dys)), sum(pans)
        giro_liq, giro_perc = sum(giros), sum(abs(g) for g in giros)

        def osc(liq, perc, minimo):
            return round(1 - abs(liq) / perc, 3) if perc >= minimo else ''
        p.update(zoom_total=round(zoom_cam, 4), pan_total=round(pan_perc, 4), giro_total=round(giro_liq, 2),
                 zoom_liquido=round(sum(zooms), 5), zoom_percorrido=round(zoom_perc, 5),
                 pan_liquido=round(pan_liq, 5), pan_percorrido=round(pan_perc, 5),
                 giro_liquido=round(giro_liq, 3), giro_percorrido=round(giro_perc, 3),
                 oscilacao_zoom=osc(sum(zooms), zoom_perc, 0.01), oscilacao_pan=osc(pan_liq, pan_perc, 0.01),
                 oscilacao_giro=osc(giro_liq, giro_perc, 1.0))
        # A câmera anda? Zoom: 2% líquido, ou 4% percorrido (ida e volta, R37). Pan: 2% da largura percorrido.
        # Giro: 2° percorridos (R16).
        anda_zoom = abs(zoom_cam - 1) >= 0.02 or zoom_perc >= 0.04
        anda_pan = pan_perc >= 0.02
        anda_giro = giro_perc >= GIRO_ANDA_GRAUS
        partes = [n for n, a in (('zoom', anda_zoom), ('pan', anda_pan), ('giro', anda_giro)) if a]
        taus = [0.0] + [float(lin['t']) - t0 for lin in medidos]
        cam_zoom = np.cumsum([0.0] + zooms)
        p['soco_zoom'] = round(math.exp(_no_tempo(taus, cam_zoom, SOCO_S)) - 1, 5) if len(taus) > 1 else ''
        if partes:
            p['camera'] = '+'.join(partes)
            serie = (zooms if anda_zoom else pans if anda_pan else giros)
            serie_abs = [abs(v) for v in serie]
            percorrido = np.cumsum([0.0] + serie_abs)
            imp = impulso_do_caminho(taus, percorrido)
            p['impulso_s'] = imp if imp is not None else ''
            caminho = np.cumsum([0.0] + list(serie))
            vmax = max(serie_abs) if serie_abs else 0
            mexe = [j for j, v in enumerate(serie_abs) if v > 0.08 * vmax]
            if mexe and vmax > 0:
                a, b = mexe[0], mexe[-1] + 1
                if b - a + 1 >= 6 and abs(caminho[b] - caminho[a]) > 1e-6:
                    # R15/R37: o caminho é reamostrado em tempos iguais (vídeo de taxa variável)
                    tt = np.linspace(taus[a], taus[b], b - a + 1)
                    trecho = np.interp(tt, taus[a:b + 1], caminho[a:b + 1])
                    prog = [(v - trecho[0]) / (trecho[-1] - trecho[0]) for v in trecho]
                    nome, erro = curva_mais_parecida(prog)
                    p.update(curva=nome, erro_curva=round(erro, 3) if erro is not None else '',
                             mexe_de=round(taus[a], 3), mexe_ate=round(taus[b], 3))
        saida.append(p)
    return saida


def receita(fps, linhas):
    """Os números que viram receita de montagem (cerebro/biblioteca/movimento.md):
    - soco: o zoom dos primeiros 0,2 s de cada plano (o "soco" no corte);
    - deriva: a velocidade da câmera depois disso (zoom em fração por segundo; pan em fração da
      largura por segundo). Só entram planos de 1 s ou mais com a câmera bem medida;
    - personagens: cada plano de 0,5 s ou mais vai para uma das 4 classes, pelo movimento do sujeito
      de cada quadro (parado, troca seca de pose ou expressão, mexendo boa parte do plano, ou pequenos
      movimentos).
    R37 (revisão 26/12/2026): tudo em segundos (0,2 s interpolado entre quadros, não round(0,2 × fps) quadros;
    planos de 1 s e 0,5 s pela duração; a troca seca é de até 0,133 s; o resto de cada quadro é normalizado para
    30 qps). R16: quadros sem câmera medida não entram nas classes; planos com menos de 50% do tempo medido
    ficam em 'planos_sem_rastreio' (fora do denominador das classes, que está em 'planos_classificados')."""
    socos, dz, dp = [], [], []
    classes = {'parado': 0, 'troca': 0, 'mexendo': 0, 'pequenos': 0}
    sem_rastreio = curtos = 0
    for itens in _por_plano(linhas, fps).values():
        ls = [lin for lin, _ in itens]
        t0 = float(ls[0]['t'])
        dur = float(ls[-1]['t']) + itens[-1][1] - t0
        passos = ls[1:]
        dts = [float(ls[j]['t']) - float(ls[j - 1]['t']) for j in range(1, len(ls))]
        if dur >= PLANO_LIMPO_S - EPS and passos and all(camera_ok(lin) and float(lin['confianca']) >= 20
                                                          for lin in passos):
            taus = [0.0] + [float(lin['t']) - t0 for lin in passos]
            cz = np.cumsum([0.0] + [math.log(float(lin['zoom'])) for lin in passos])
            cp = np.cumsum([0.0] + [math.hypot(float(lin['dx']), float(lin['dy'])) for lin in passos])
            soco = _no_tempo(taus, cz, SOCO_S)
            socos.append(soco)
            resto_t = taus[-1] - SOCO_S
            if resto_t > 0:
                dz.append((cz[-1] - soco) / resto_t)
                dp.append((cp[-1] - _no_tempo(taus, cp, SOCO_S)) / resto_t)
        valores = [(sujeito_do_quadro(lin), dt) for lin, dt in zip(passos, dts)]
        validos = [(v * (1.0 / QPS_REF) / dt if dt > 0 else v, dt) for v, dt in valores if v is not None]
        tempo_valido = sum(dt for _, dt in validos)
        tempo_total = sum(dts)
        if tempo_total < CLASSE_MIN_S - EPS:
            curtos += 1
            continue
        if tempo_valido < COBERTURA_MIN * tempo_total:
            sem_rastreio += 1
            continue
        altos = sum(dt for v, dt in validos if v > 0.004)
        quietos = sum(dt for v, dt in validos if v < 0.001)
        if not altos and quietos > 0.85 * tempo_valido:
            classes['parado'] += 1
        elif altos <= TROCA_MAX_S + EPS and quietos > 0.8 * tempo_valido:
            classes['troca'] += 1
        elif altos > 0.3 * tempo_valido:
            classes['mexendo'] += 1
        else:
            classes['pequenos'] += 1
    med = lambda x: float(np.median(x)) if x else 0.0
    return {'planos_limpos': len(socos),
            'soco': math.exp(med(socos)) - 1,
            'planos_com_soco': sum(1 for s in socos if s > math.log(1.01)) / len(socos) if socos else 0.0,
            'deriva_zoom': med(dz), 'deriva_zoom_quartis': tuple(np.percentile(dz, [25, 75])) if dz else (0, 0),
            'deriva_pan': med(dp), 'deriva_pan_quartis': tuple(np.percentile(dp, [25, 75])) if dp else (0, 0),
            'classes': classes, 'planos_classificados': sum(classes.values()),
            'planos_sem_rastreio': sem_rastreio, 'planos_curtos': curtos,
            'definicoes': {'soco_s': SOCO_S, 'plano_limpo_s': PLANO_LIMPO_S, 'classe_min_s': CLASSE_MIN_S,
                           'troca_max_s': round(TROCA_MAX_S, 4), 'qps_ref_do_resto': QPS_REF}}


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
        f'Personagens (planos de 0,5 s ou mais com o sujeito medido: {sum(c.values())}; '
        f'sem rastreio, fora da conta: {r.get("planos_sem_rastreio", 0)}): parados {100 * c["parado"] / n:.0f}%, '
        f'troca seca de pose ou expressão {100 * c["troca"] / n:.0f}%, '
        f'mexendo boa parte do plano {100 * c["mexendo"] / n:.0f}%, '
        f'pequenos movimentos {100 * c["pequenos"] / n:.0f}%',
    ]


PARADOS = ('parada', 'sem_rastreio', 'sem_medida')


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
    dqs = duracoes(linhas, fps)
    dur = float(linhas[-1]['t']) + dqs[-1] - float(linhas[0]['t'])
    anda = [p for p in planos if p['camera'] not in PARADOS]
    sem = [p for p in planos if p['camera'] == 'sem_rastreio']
    curvas = {}
    for p in anda:
        if p['curva']:
            curvas[p['curva']] = curvas.get(p['curva'], 0) + 1
    tempo_anda = sum(float(p['duracao']) for p in anda)
    tipos = sorted({p['camera'] for p in anda})
    por_min = f'{(len(planos) - 1) / dur * 60:.1f}' if dur > 0 else 'sem duração'
    resumo = [
        f'Duração medida: {dur:.2f} s ({len(linhas)} quadros; taxa média {fps:.3f} por segundo, '
        f'pelo tempo de apresentação de cada quadro)',
        f'Planos: {len(planos)}; cortes: {len(planos) - 1} ({por_min} cortes por minuto; conta corrigida em 26/12/2026: cortes = planos - 1)',
        f'Planos com a câmera andando: {len(anda)} de {len(planos)} ({100 * len(anda) / len(planos):.0f}%), '
        f'{100 * tempo_anda / dur if dur > 0 else 0:.0f}% do tempo; sem rastreio (câmera faltante, não parada): '
        f'{len(sem)}',
        '  por tipo: ' + ', '.join(f'{t}: {sum(1 for p in anda if p["camera"] == t)}' for t in tipos),
        '  curvas mais parecidas: ' + ', '.join(f'{k}: {v}' for k, v in sorted(curvas.items(), key=lambda x: -x[1])),
    ]
    if AVISO_MOVIMENTO:
        resumo.append('  ' + AVISO_MOVIMENTO)
    zs = [float(p['zoom_total']) for p in anda if 'zoom' in p['camera']]
    if zs:
        resumo.append(f'  zoom: mediana {np.median(zs):.3f}x; aproxima em {sum(1 for z in zs if z > 1)}, '
                      f'afasta em {sum(1 for z in zs if z < 1)}')
    rm = [float(p['resto_medio']) for p in planos if p['resto_medio'] != '']
    sujeitos = [v for v in (sujeito_do_quadro(l) for l in linhas) if v is not None]
    resumo += [
        (f'Movimento dos personagens (sujeito, depois de descontar a câmera): mediana por plano {np.median(rm):.4f}; '
         f'planos quase parados (< 0,002): {sum(1 for r in rm if r < 0.002)} de {len(rm)} com sujeito medido'
         if rm else 'Movimento dos personagens: sem medida (nenhum plano com a câmera medida)'),
        (f'Quadros sem nada mudando além da câmera: '
         f'{100 * sum(1 for v in sujeitos if v < 0.002) / len(sujeitos):.0f}% dos {len(sujeitos)} com câmera medida'
         if sujeitos else 'Quadros sem nada mudando além da câmera: sem medida'),
    ]
    resumo += linhas_da_receita(receita(fps, linhas))
    open(os.path.join(pasta, 'resumo.txt'), 'w').write('\n'.join(resumo) + '\n')
    print('\n'.join(resumo))


def ler_linhas(caminho_csv_ou_gz):
    """Lê um quadros.csv(.gz) de qualquer versão: números viram float/int; colunas vazias ficam ''."""
    if caminho_csv_ou_gz.endswith('.gz'):
        import gzip
        brutas = list(csv.DictReader(gzip.open(caminho_csv_ou_gz, 'rt')))
    else:
        brutas = list(csv.DictReader(open(caminho_csv_ou_gz)))
    for lin in brutas:
        for k in ('t', 'zoom', 'dx', 'dy', 'giro', 'resto'):
            lin[k] = float(lin[k])
        for k in ('plano', 'corte', 'confianca'):
            lin[k] = int(float(lin[k]))
    return brutas


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--resumir':
        pasta = sys.argv[2]
        caminho = os.path.join(pasta, 'quadros.csv')
        do_gz = not os.path.exists(caminho) and os.path.exists(caminho + '.gz')  # como fica no repositório
        linhas = ler_linhas(caminho + '.gz' if do_gz else caminho)
        fps = fps_das_linhas(linhas)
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
    info = {}
    fps, linhas = medir(a.video, a.inicio, a.fim, info)
    escrever(a.pasta, fps, linhas, resumir_planos(fps, linhas))
    for aviso in info.get('avisos', [])[:10]:
        print('aviso do decodificador:', aviso, file=sys.stderr)
    if info.get('truncado'):
        print('ATENÇÃO: o vídeo parece truncado (ver planos.csv.meta.json)', file=sys.stderr)
    if gravar_meta:
        gravar_meta(os.path.join(a.pasta, 'planos.csv'), programa='medir_movimento.py',
                    video=os.path.abspath(a.video), hash_video=hash_arquivo(a.video),
                    opcoes={'inicio': a.inicio, 'fim': a.fim, 'vertical': a.vertical, 'larg': LARG, 'alt': ALT,
                            'faixa_legenda': FAIXA_LEGENDA},
                    quadros=info.get('quadros'), truncado=info.get('truncado'), avisos=info.get('avisos', [])[:50],
                    relogio='tempo de apresentação de cada quadro (pts), -fps_mode passthrough',
                    definicoes=receita(fps, linhas)['definicoes'])


if __name__ == '__main__':
    main()
