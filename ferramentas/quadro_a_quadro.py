"""Levantamento quadro a quadro de um vídeo de referência (Bíblia de produção, Estudo A, seção 1, passo 5).

Lê TODOS os quadros na taxa nativa (sem amostragem) e grava uma linha por quadro com o que dá para medir
por código: corte, câmera na imagem (deslocamento, zoom, giro e o resíduo que indica paralaxe ou gente se
mexendo), luz e cor por faixa da tela, partes escuras e estouradas, vinheta, nitidez (borrão), e a faixa
de legenda. O que o código não mede (esqueleto, rosto, material) sai das folhas de quadros que a sessão lê.

Uso:  python quadro_a_quadro.py VIDEO.mp4 SAIDA.csv [--largura 270]
Depois: python quadro_a_quadro.py --planos SAIDA.csv PLANOS.csv [--validados CORTES_HUMANOS.csv]
        (agrupa em planos, resume cada um e grava PLANOS-eventos.csv com a lista única de cortes)

Ajustes da bíblia padrão (revisão de 26/12/2026, `cerebro/biblia/BIBLIA-PADRAO.md`):
- R15: o tempo de cada quadro é o de apresentação (pts), lido do próprio decodificador, sem duplicar quadros em vídeo de
  taxa variável; erro do decodificador, vídeo vazio e quadro único param com mensagem.
- R12 e R45: grava SAIDA.csv.meta.json com o hash do vídeo, a versão do programa, as opções e quantos quadros saíram.
- R16: sem rastreio (menos de 8 pontos) a câmera e o "mexe" ficam VAZIOS (faltante), não zero; a coluna "cobertura" diz a
  fração dos pontos que deu para seguir. "mexe" é fração de pontos fora do movimento da câmera, não nota de atuação.
- R17: a antiga coluna "legenda" mede contraste de branco na faixa de 50% a 80% da altura, não texto: agora se chama
  "branco_faixa". Legenda de verdade se marca à mão (F12) ou com leitura validada.
- R35: "matiz" é média circular pesada pela saturação e fica vazio sem cor; "v_hsv" (máximo dos canais) separado de "luma".
- R01 e R02: os cortes viram uma lista única de eventos (bruto, retido, validado) em biblia_comum; todo corte é candidato.
"""
import argparse
import csv
import math
import sys

import os
import re
import threading

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biblia_comum as bc  # noqa: E402

CAMPOS = ['quadro', 't', 'corte', 'dif_hist', 'dx', 'dy', 'zoom', 'giro', 'residuo', 'pontos', 'mexe',
          'luma', 'sat', 'matiz', 'luma_cima', 'luma_meio', 'luma_baixo', 'r', 'g', 'b',
          'r_cima', 'g_cima', 'b_cima', 'r_baixo', 'g_baixo', 'b_baixo',
          'escuro', 'estourado', 'vinheta', 'nitidez', 'branco_faixa', 'cobertura', 'v_hsv']


def hist(hsv):
    h = cv2.calcHist([hsv], [0, 1], None, [30, 16], [0, 180, 0, 256])
    return cv2.normalize(h, h).flatten()


def info(video):
    import json
    import subprocess
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate,nb_frames', '-of', 'json', video],
                       capture_output=True, text=True, encoding='utf-8')
    if '"streams"' not in r.stdout:
        raise SystemExit(f'ffprobe não leu {video!r}: {r.stderr}')
    s = json.loads(r.stdout)['streams'][0]
    n, d = s['r_frame_rate'].split('/')
    return int(s['width']), int(s['height']), float(n) / float(d), int(s.get('nb_frames') or 0)


def medir(video, saida, largura=270):
    """O ffmpeg decodifica e reduz (aceita caminhos com emoji e lê direto do Google Drive, sem copiar)."""
    import subprocess
    W0, H0, qps, total = info(video)
    alt = round(largura * H0 / W0 / 2) * 2
    # R15: passthrough = um quadro de saída por quadro do arquivo (sem duplicar); showinfo dá o pts de cada um
    proc = subprocess.Popen(['ffmpeg', '-hide_banner', '-nostats', '-loglevel', 'info', '-i', video, '-fps_mode', 'passthrough',
                             '-vf', f'showinfo,scale={largura}:{alt}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, bufsize=10 ** 7)
    pts, erros = [], []

    def ler_erro():
        for linha in proc.stderr:
            linha = linha.decode('utf-8', 'replace')
            m = re.search(r'pts_time:\s*(-?[\d.]+)', linha)
            if m and 'Parsed_showinfo' in linha:
                pts.append(float(m.group(1)))
            elif 'rror' in linha:
                erros.append(linha.strip())
    leitor = threading.Thread(target=ler_erro, daemon=True)
    leitor.start()
    tam = largura * alt * 3
    ant_cinza, ant_hist = None, None
    linhas = []
    q = 0
    while True:
        buf = proc.stdout.read(tam)
        if len(buf) < tam:
            break
        q += 1
        peq = np.frombuffer(buf, np.uint8).reshape(alt, largura, 3)
        cinza = cv2.cvtColor(peq, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(peq, cv2.COLOR_BGR2HSV)
        hh = hist(hsv)
        dif = 0.0 if ant_hist is None else float(cv2.compareHist(ant_hist, hh, cv2.HISTCMP_BHATTACHARYYA))
        # câmera na imagem: pontos seguidos entre dois quadros + transformação de semelhança
        dx = dy = giro = res = mexe = zoom = ''   # R16: vazio = sem rastreio (faltante), não zero
        npts = 0
        if ant_cinza is not None:
            p0 = cv2.goodFeaturesToTrack(ant_cinza, 300, 0.01, 6)
            if p0 is not None and len(p0) >= 8:
                p1, st, _ = cv2.calcOpticalFlowPyrLK(ant_cinza, cinza, p0, None, winSize=(15, 15), maxLevel=3)
                a, b = p0[st == 1], p1[st == 1]
                npts = len(a)
                if npts >= 8:
                    M, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=1.5)
                    if M is not None:
                        sc = math.hypot(M[0, 0], M[1, 0])
                        zoom, giro = round(sc, 5), round(math.degrees(math.atan2(M[1, 0], M[0, 0])), 4)
                        c = np.array([largura / 2, alt / 2])
                        nc = M[:, :2] @ c + M[:, 2]
                        dx, dy = round((nc[0] - c[0]) / largura, 5), round((nc[1] - c[1]) / largura, 5)
                        prev = (M[:, :2] @ a.T).T + M[:, 2]
                        err = np.linalg.norm(b - prev, axis=1)
                        res = round(float(np.median(err)) / largura * 1000, 3)  # resíduo em milésimos da largura
                        mexe = round(float((err > 2.0).mean()), 3)  # fração dos pontos que não seguem a câmera
        f = peq.astype(np.float32) / 255
        luma = cinza.astype(np.float32) / 255
        t3 = alt // 3
        Lc, Lm, Lb = luma[:t3].mean(), luma[t3:2 * t3].mean(), luma[2 * t3:].mean()
        B, G, R = f[..., 0].mean(), f[..., 1].mean(), f[..., 2].mean()
        Bc, Gc, Rc = (f[:t3, :, k].mean() for k in range(3))
        Bb, Gb, Rb = (f[2 * t3:, :, k].mean() for k in range(3))
        cy, cx = alt // 2, largura // 2
        centro = luma[cy - alt // 6:cy + alt // 6, cx - largura // 6:cx + largura // 6].mean()
        k = largura // 8
        cantos = np.mean([luma[:k, :k].mean(), luma[:k, -k:].mean(), luma[-k:, :k].mean(), luma[-k:, -k:].mean()])
        vinheta = float(cantos / centro) if centro > 0.02 else 0.0
        nit = float(cv2.Laplacian(cinza, cv2.CV_64F).var())
        # R17: contraste de pixels quase brancos e sem cor na faixa de 50% a 80% da altura (não é medida de texto)
        banda = hsv[int(alt * 0.5):int(alt * 0.8)]
        branco = ((banda[..., 2] > 235) & (banda[..., 1] < 40)).mean()
        resto = ((hsv[..., 2] > 235) & (hsv[..., 1] < 40)).mean()
        # R35: matiz circular pesada pela saturação (amostra de 1 em 4 pixels), vazio sem cor
        amostra = hsv[::4, ::4].reshape(-1, 3).astype(np.float64)
        sat_n = amostra[:, 1] / 255
        ang = np.radians(amostra[:, 0] * 2)
        mat = ''
        if sat_n.mean() >= 0.1:
            xx, yy = (sat_n * np.cos(ang)).sum(), (sat_n * np.sin(ang)).sum()
            if math.hypot(xx, yy) > 1e-6:
                mat = round(math.degrees(math.atan2(yy, xx)) % 360, 1)
        linhas.append([q, None, int(dif > 0.45), round(dif, 4), dx, dy, zoom, giro, res, npts, mexe,
                       round(float(luma.mean()), 4), round(float(hsv[..., 1].mean()) / 255, 4), mat,
                       round(float(Lc), 4), round(float(Lm), 4), round(float(Lb), 4),
                       round(float(R), 4), round(float(G), 4), round(float(B), 4),
                       round(float(Rc), 4), round(float(Gc), 4), round(float(Bc), 4),
                       round(float(Rb), 4), round(float(Gb), 4), round(float(Bb), 4),
                       round(float((luma < 0.08).mean()), 4), round(float((luma > 0.95).mean()), 4),
                       round(vinheta, 3), round(nit, 1), round(float(branco - resto * 0.3), 4),
                       round(npts / 300, 3), round(float(hsv[..., 2].mean()) / 255, 4)])
        ant_cinza, ant_hist = cinza, hh
        if q % 1000 == 0:
            print(f'{saida}: {q}/{total}', flush=True)
    proc.wait()
    leitor.join(timeout=10)
    if proc.returncode != 0:
        raise SystemExit(f'o ffmpeg falhou ao ler {video} (código {proc.returncode}): {" | ".join(erros[-3:])}')
    if q == 0:
        raise SystemExit(f'{video}: nenhum quadro decodificado')
    if len(pts) != q:
        raise SystemExit(f'{video}: {q} quadros e {len(pts)} tempos de apresentação; não dá para confiar no relógio')
    t0 = pts[0]
    tempos = [round(x - t0, 4) for x in pts]
    intervalos = [b - a for a, b in zip(tempos, tempos[1:]) if b > a]
    dur_ultimo = float(np.median(intervalos)) if intervalos else (1 / qps if qps else 0.0)
    with open(saida, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(CAMPOS)
        for linha, t in zip(linhas, tempos):
            linha[1] = t
            w.writerow(linha)
    bc.gravar_meta(saida, programa='quadro_a_quadro.py', versao=bc.versao_do_programa(__file__),
                   video=os.path.basename(video), sha256_video=bc.hash_arquivo(video), largura=largura,
                   quadros=q, quadros_declarados=total, qps_nominal=round(qps, 4), duracao_s=round(tempos[-1] + dur_ultimo, 4),
                   dur_ultimo_quadro_s=round(dur_ultimo, 4), limiar_corte=0.45, erros_decodificador=erros[-5:])
    print(f'{saida}: {q} quadros (declarados: {total}) a {qps:.3f} qps nominais ({W0}x{H0})', flush=True)


def _num(v):
    return None if v in ('', None) else float(v)


def planos(entrada, saida, validados=None, tolerancia_quadros=1):
    """Agrupa os quadros em planos (de um corte retido ao outro) e resume cada um.

    R01: grava também SAIDA-eventos.csv (a lista única de cortes, com estado). As taxas de qualquer janela saem dela.
    R02: todo corte é candidato; com --validados (CSV com coluna t, da revisão humana), marca os que casam.
    """
    linhas = list(csv.DictReader(open(entrada)))
    meta = {}
    if os.path.exists(entrada + '.meta.json'):
        import json
        meta = json.load(open(entrada + '.meta.json', encoding='utf-8'))
    t_fim = meta.get('duracao_s')
    qps = (len(linhas) - 1) / float(linhas[-1]['t']) if float(linhas[-1]['t']) else 30
    if t_fim is None:
        t_fim = float(linhas[-1]['t']) + 1 / qps
    eventos = bc.eventos_de_corte(linhas)
    if validados:
        tv = [float(r['t']) for r in csv.DictReader(open(validados, encoding='utf-8'))]
        eventos, perdidos = bc.aplicar_validacao(eventos, tv, tolerancia_quadros / qps)
        if perdidos:
            print(f'cortes da revisão humana sem candidato perto: {perdidos}')
    base = saida[:-4] if saida.endswith('.csv') else saida
    bc.gravar_eventos(base + '-eventos.csv', eventos)
    cortes = [0] + [e['quadro'] for e in eventos if e['estado'] == 'retido'] + [len(linhas)]
    with open(saida, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['plano', 'q_ini', 'q_fim', 't_ini', 'dur', 'zoom_por_s', 'pan_x_por_s', 'pan_y_por_s', 'giro_por_s',
                    'soco_ini', 'residuo_med', 'mexe_med', 'cobertura_med', 'luma', 'sat', 'escuro', 'vinheta', 'nitidez',
                    'branco_faixa'])
        for n, (a, b) in enumerate(zip(cortes[:-1], cortes[1:]), 1):
            ls = linhas[a + 1:b]  # o 1º quadro do plano mede o corte, não a câmera
            if not ls:
                ls = linhas[a:b]
            t_ini = float(linhas[a]['t'])
            t_prox = float(linhas[b]['t']) if b < len(linhas) else t_fim
            dur = max(t_prox - t_ini, 1e-6)
            ok = [l for l in ls if _num(l['zoom']) is not None]   # R16: só quadros com rastreio
            zl = sum(math.log(float(l['zoom'])) for l in ok)
            px = sum(float(l['dx']) for l in ok)
            py = sum(float(l['dy']) for l in ok)
            gr = sum(float(l['giro']) for l in ok)
            ini = sum(math.log(float(l['zoom'])) for l in ok[:8])

            def med(c, ls=linhas[a:b]):
                v = [_num(l.get(c, l.get('legenda') if c == 'branco_faixa' else None)) for l in ls]
                v = [x for x in v if x is not None]
                return float(np.median(v)) if v else None

            def r(x, k):
                return '' if x is None else round(x, k)
            semr = not ok
            w.writerow([n, a + 1, b, round(t_ini, 4), round(dur, 4),
                        '' if semr else round((math.exp(zl) - 1) / dur * 100, 2), '' if semr else round(px / dur * 100, 2),
                        '' if semr else round(py / dur * 100, 2), '' if semr else round(gr / dur, 2),
                        '' if semr else round((math.exp(ini) - 1) * 100, 2),
                        r(med('residuo'), 3), r(med('mexe'), 3), r(med('cobertura'), 3), r(med('luma'), 4), r(med('sat'), 4),
                        r(med('escuro'), 4), r(med('vinheta'), 3), r(med('nitidez'), 1), r(med('branco_faixa'), 4)])
    print(f'{len(cortes) - 1} planos, {len(eventos)} cortes candidatos '
          f'({bc.contar(eventos, "retido")} retidos) -> {saida} e {base}-eventos.csv')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('entrada')
    p.add_argument('saida')
    p.add_argument('--largura', type=int, default=270)
    p.add_argument('--planos', action='store_true')
    p.add_argument('--validados', help='CSV com a coluna t: cortes confirmados na revisão humana (F12)')
    a = p.parse_args()
    planos(a.entrada, a.saida, a.validados) if a.planos else medir(a.entrada, a.saida, a.largura)
