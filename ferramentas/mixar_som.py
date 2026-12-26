# Uso: python3 -I ferramentas/mixar_som.py MAPA.json SAIDA.mp3 [--sem-efeitos] [--sem-musica]
#
# Mixa a trilha completa de um vídeo (voz + música + efeitos) a partir de um mapa de som em JSON,
# com cada música e cada efeito presos a uma PALAVRA da narração (o índice dela no palavras.json),
# para o mapa continuar certo se a voz mudar de tempo. Criado em 16/12/2026 para o S04 em 3D.
#
# MAPA.json:
#   {"voz": "caminho/narracao.mp3", "palavras": "caminho/palavras.json",   (formato {"palavras": [[ini, fim, "palavra"], ...]})
#    "cache": "producao/som-cache",                                        (onde guardar músicas e efeitos baixados; fora do git)
#    "musica_db": -9, "duck_db": 10, "efeitos_db": -7, "lufs_final": -11, "cauda_s": 1.5,   (padrão B, 17/12/2026: voz uns 14 dB acima do resto)
#    "musicas": {"nome": {"url": "...", "credito": "..."}},   (ou "arquivo": caminho local, fora do git)
#    "efeitos": {"nome": {"id": 2902, "titulo": "...", "ate_s": 2.0}},   (Mixkit: baixa o -preview.mp3)
#    "trilha": [{"musica": "nome", "de": 0, "ate": 199, "de_lado": "inicio", "ate_lado": "inicio",
#                "pos_s": 0, "entra_s": 0.05, "sai_s": 0.4, "db": 0, "corte_seco": false}, ...],
#    "eventos": [{"efeito": "nome", "palavra": 49, "lado": "inicio|fim", "desloc_s": 0, "db": -6}, ...],
#    "eco": [{"de": 255, "ate": 258, "atraso_s": 0.28, "repeticoes": 3, "db": -9}],
#    "baixas": [{"de": 125, "ate": 126, "db": -6}],   (abaixa só a música em volta dessas palavras)
#    "voz_robo": [{"de": 300, "ate": 320, "semitons": -4, "robo_hz": 55}]}   (voz "metade gente, metade robô" nesse trecho)
# "de"/"ate" da trilha são índices de palavra (ou segundos, se vierem como texto "12.5s", ou "fim"; índice fora da fala é erro); "pos_s" é de que segundo da
# música começar. O volume de cada música é igualado (-16 LUFS) antes do "musica_db" + "db". A música abaixa "duck_db"
# enquanto a voz fala (sidechain) e volta nas brechas. Cada efeito é igualado pelo pico e recebe o "db".
# O resultado sai no "lufs_final" (o Ryex fica entre -10 e -12 LUFS), com teto de -1 dBTP. A voz começa no segundo 0,
# então os tempos do palavras.json valem para o vídeo.
import argparse
import json
import os
import subprocess
import urllib.request

import numpy as np
import pyloudnorm as pyln
from scipy.ndimage import minimum_filter1d

SR = 48000


def ler(caminho):
    """Lê qualquer áudio como estéreo float32 a 48 kHz (pelo ffmpeg)."""
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', caminho, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, 2).copy()


def baixar(url, destino):
    if not os.path.exists(destino):
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r, open(destino, 'wb') as f:
            f.write(r.read())
    return destino


def db(x):
    return 10 ** (x / 20)


def lufs(x, medidor):
    try:
        v = medidor.integrated_loudness(x)
    except Exception:
        v = -70
    return v if np.isfinite(v) else -70


def tempo(valor, palavras, lado='inicio'):
    if isinstance(valor, str) and valor.endswith('s'):
        return float(valor[:-1])
    if valor == 'fim':   # o fim da fala (antes era qualquer índice além da lista, sem aviso)
        return palavras[-1][1] + 0.3
    if not isinstance(valor, int) or valor < 0 or valor >= len(palavras):
        # R19 (revisão de 26/12/2026): índice fora da fala é erro, não "fim + 0,3 s" calado
        raise SystemExit(f'índice de palavra {valor!r} fora da fala (0 a {len(palavras) - 1}); use "fim" para o fim')
    return palavras[valor][0] if lado == 'inicio' else palavras[valor][1]


def rampa(n, entra, sai):
    g = np.ones(n, dtype=np.float32)
    a, b = min(n, int(entra * SR)), min(n, int(sai * SR))
    if a > 0:
        g[:a] = np.linspace(0, 1, a)
    if b > 0:
        g[n - b:] *= np.linspace(1, 0, b)
    return g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mapa')
    ap.add_argument('saida')
    ap.add_argument('--sem-efeitos', action='store_true')
    ap.add_argument('--sem-musica', action='store_true')
    ap.add_argument('--aceitar-faltando', action='store_true',
                    help='mixa mesmo se o mapa não disser musica_db, duck_db e efeitos_db (usa os valores antigos do código)')
    a = ap.parse_args()
    base = os.path.dirname(os.path.abspath(a.mapa))
    with open(a.mapa, encoding='utf-8') as f:
        m = json.load(f)
    # Achado R24 (revisão de 26/12/2026): o código tinha valores próprios (duck 4, efeitos 0) diferentes do padrão B
    # (-9, 10, -7). Agora mostra a configuração que vai usar e para se faltar um dos três no mapa.
    faltando = [k for k in ('musica_db', 'duck_db', 'efeitos_db', 'lufs_final') if k not in m]
    print('configuração: ' + ', '.join(f'{k} {m.get(k, d)}' for k, d in
                                       (('musica_db', -9), ('duck_db', 4), ('efeitos_db', 0), ('lufs_final', -11))))
    if faltando and not a.aceitar_faltando:
        raise SystemExit(f'o mapa não diz {", ".join(faltando)}. O padrão B é musica_db -9, duck_db 10, efeitos_db -7, '
                         f'lufs_final -11. Ponha no mapa ou rode com --aceitar-faltando.')
    def cam(p):
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))
    with open(cam(m['palavras']), encoding='utf-8') as f:
        pal = json.load(f)['palavras']
    cache = cam(m.get('cache', 'som-cache'))
    medidor = pyln.Meter(SR)

    voz = ler(cam(m['voz']))
    total = len(voz) + int(m.get('cauda_s', 1.5) * SR)
    voz = np.pad(voz, ((0, total - len(voz)), (0, 0)))

    # "voz_robo": trechos da voz (de palavra a palavra) com a voz "metade gente, metade robô" (mais grave, modulada e com
    # um eco curto de alto-falante), para personagens misteriosos
    for r in m.get('voz_robo', []):
        i0 = max(0, int((tempo(r['de'], pal) - 0.05) * SR))
        i1 = min(total, int((tempo(r['ate'], pal, 'fim') + 0.15) * SR))
        seg = voz[i0:i1].mean(1)
        p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-af',
                            f"rubberband=pitch={2 ** (r.get('semitons', -4) / 12):.4f},"
                            'highpass=f=250,lowpass=f=5000,aecho=0.8:0.6:35|70:0.35|0.2',
                            '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                           input=seg.astype(np.float32).tobytes(), capture_output=True, check=True)
        x = np.frombuffer(p.stdout, dtype=np.float32)[:len(seg)]
        x = np.pad(x, (0, len(seg) - len(x)))
        t = np.arange(len(x)) / SR
        x = 0.55 * x + 0.45 * x * np.sin(2 * np.pi * r.get('robo_hz', 55) * t)  # metade robô
        x *= np.sqrt(np.mean(seg ** 2) / (np.mean(x ** 2) + 1e-12))
        voz[i0:i1] = x[:, None]

    # envelope da voz para abaixar a música enquanto ela fala
    mono = np.abs(voz.mean(1))
    jan = int(0.03 * SR)
    env = np.sqrt(np.convolve(mono ** 2, np.ones(jan) / jan, mode='same'))
    ativo = (env > db(-38)).astype(np.float32)
    # ataque rápido, soltura lenta
    lis = np.zeros_like(ativo)
    at, so = 1 - np.exp(-1 / (0.03 * SR)), 1 - np.exp(-1 / (0.35 * SR))
    v = 0.0
    for i in range(0, len(ativo), 64):
        alvo = ativo[i:i + 64].max()
        v += (alvo - v) * (at if alvo > v else so) * 64
        v = min(1.0, max(0.0, v))
        lis[i:i + 64] = v
    duck = db(-m.get('duck_db', 4) * lis)

    musica = np.zeros_like(voz)
    if not a.sem_musica:
        fontes = {}
        for t in m['trilha']:
            nome = t['musica']
            if nome not in fontes:
                info = m['musicas'][nome]
                if info.get('url'):
                    x = ler(baixar(info['url'], os.path.join(cache, 'musica', os.path.basename(info['url']))))
                else:  # arquivo local (fora do git), caminho relativo ao mapa
                    x = ler(cam(info['arquivo']))
                fontes[nome] = x * db(-16 - lufs(x, medidor))
            src = fontes[nome]
            ini = tempo(t['de'], pal, t.get('de_lado', 'inicio')) + t.get('de_desloc_s', 0)
            fim = tempo(t['ate'], pal, t.get('ate_lado', 'inicio')) + t.get('ate_desloc_s', 0)
            i0, n = max(0, int(ini * SR)), int((fim - max(0, ini)) * SR)
            p0 = int(t.get('pos_s', 0) * SR)
            trecho = src[p0:p0 + n]
            while len(trecho) < n:  # repete a música se acabar
                trecho = np.concatenate([trecho, src[:n - len(trecho)]])
            sai = 0.02 if t.get('corte_seco') else t.get('sai_s', 0.4)
            trecho = trecho * rampa(n, t.get('entra_s', 0.05), sai)[:, None] * db(m.get('musica_db', -9) + t.get('db', 0))
            musica[i0:i0 + n] += trecho[:total - i0]
        musica *= duck[:, None]
        # "baixas": abaixa a música só em volta de palavras que ela encobre (curva suave de 0,15 s)
        for b in m.get('baixas', []):
            t0 = tempo(b['de'], pal) - 0.1
            t1 = tempo(b['ate'], pal, 'fim') + 0.1
            i0, i1 = max(0, int(t0 * SR)), min(total, int(t1 * SR))
            g = np.ones(i1 - i0, dtype=np.float32) * db(b.get('db', -5))
            r = min(int(0.15 * SR), len(g) // 2)
            g[:r] = np.linspace(1, g[r], r)
            g[-r:] = np.linspace(g[-r - 1], 1, r)
            musica[i0:i1] *= g[:, None]

    efeitos = np.zeros_like(voz)
    if not a.sem_efeitos:
        for e in m['eventos']:
            info = m['efeitos'][e['efeito']]
            url = info.get('url') or f"https://assets.mixkit.co/active_storage/sfx/{info['id']}/{info['id']}-preview.mp3"
            x = ler(baixar(url, os.path.join(cache, 'efeitos', f"{info['id']}.mp3")))
            x = x[int(info.get('de_s', 0) * SR):]
            if info.get('ate_s'):
                x = x[:int(info['ate_s'] * SR)]
            x = x * rampa(len(x), 0.005, min(0.15, len(x) / SR / 4))[:, None]
            x = x / (np.abs(x).max() + 1e-9) * db(-6 + m.get('efeitos_db', 0) + e.get('db', 0))
            t0 = tempo(e['palavra'], pal, e.get('lado', 'inicio')) + e.get('desloc_s', 0)
            i0 = max(0, int(t0 * SR))
            n = min(len(x), total - i0)
            efeitos[i0:i0 + n] += x[:n]

    for e in m.get('eco', []):
        t0, t1 = tempo(e['de'], pal), tempo(e['ate'], pal, 'fim')
        seg = voz[int(t0 * SR):int(t1 * SR)]
        for r in range(1, e.get('repeticoes', 3) + 1):
            i0 = int((t0 + r * e.get('atraso_s', 0.28)) * SR)
            n = min(len(seg), total - i0)
            efeitos[i0:i0 + n] += seg[:n] * db(e.get('db', -9) - 5 * (r - 1))

    mix = voz + musica + efeitos
    mix *= db(m.get('lufs_final', -11) - lufs(mix, medidor))
    # limitador simples: segura os picos em -1 dBTP sem mudar o resto
    teto = db(-1.0)
    pico = np.abs(mix).max(1)
    g = np.minimum(1.0, teto / np.maximum(pico, 1e-9))
    jan = int(0.005 * SR)
    g = minimum_filter1d(g, jan * 4)  # alarga cada redução para os lados
    g = np.convolve(g, np.ones(jan * 2) / (jan * 2), mode='same')  # suaviza (sem estalo)
    mix = np.clip(mix * g[:, None], -teto, teto)

    # Achado R04 (revisão de 26/12/2026): o limitador acima segura as amostras, mas depois de codificar o pico
    # verdadeiro (entre amostras) passava do teto (+0,9 dBTP medido). Agora mede o arquivo FINAL e, se passar de
    # -1 dBTP, abaixa o ganho e codifica de novo (até 4 vezes). O desvio do alvo de volume fica escrito na saída.
    ganho = 1.0
    for tentativa in range(4):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-',
                        '-b:a', '256k', a.saida], input=(mix * ganho).astype(np.float32).tobytes(), check=True)
        lufs_saida, pico_saida = medir_arquivo(a.saida)
        if pico_saida <= -1.0:
            break
        ganho *= db(-(pico_saida + 1.0) - 0.1)
    else:
        raise SystemExit(f'pico verdadeiro de {pico_saida:+.1f} dBTP depois de 4 tentativas: não use este arquivo')
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    alvo = m.get('lufs_final', -11)
    print(f'ok: {a.saida} ({len(mix) / SR:.1f} s; arquivo final medido: {lufs_saida:.1f} LUFS, pico {pico_saida:+.1f} dBTP'
          f'{f", {lufs_saida - alvo:+.1f} LU do alvo {alvo}" if abs(lufs_saida - alvo) >= 0.3 else ""}; '
          f'música {rms(musica) - rms(voz):+.1f} dB e efeitos {rms(efeitos) - rms(voz):+.1f} dB em relação à voz, '
          f'{len(m["eventos"])} efeitos)')


def medir_arquivo(caminho):
    """Volume integrado (LUFS) e pico verdadeiro (dBTP) do arquivo já codificado, pelo ebur128 do ffmpeg."""
    import re
    r = subprocess.run(['ffmpeg', '-nostats', '-i', caminho, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    resumo = r.stderr[r.stderr.rfind('Summary:'):]
    i = re.search(r'I:\s+(-?[\d.]+|-inf) LUFS', resumo)
    p = re.search(r'True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS', resumo)
    if not i or not p:
        raise SystemExit(f'não consegui medir {caminho} com o ebur128')
    return float(i.group(1)), float(p.group(1))

if __name__ == '__main__':
    main()
