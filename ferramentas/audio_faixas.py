"""Áudio de uma referência em faixas, no mesmo eixo dos quadros (Bíblia, Estudo A item 8 e Estudo B).

1. Separa voz, bateria, baixo e "resto" (música e efeitos) com o Demucs (htdemucs, na placa de vídeo).
2. Mede o volume de cada faixa em dB a cada quadro do vídeo (mesma taxa do levantamento visual).
3. Lista os eventos (ataques) da faixa sem voz: efeitos e batidas, com o quadro de início.
4. Estima o andamento (BPM) e a grade de batidas da música, em quadros.
5. Transcreve a voz com o tempo de cada palavra (faster-whisper large-v3-turbo).

Uso:  python audio_faixas.py VIDEO.mp4 PASTA_SAIDA [--idioma en] [--sem-voz] [--manter-wav] [--dispositivo cuda|cpu]
Saída na pasta: volume_por_quadro.csv, eventos.csv, batidas.csv, palavras.csv, resumo.json (e faixas-wav/ com --manter-wav)

Correção de 26/12/2026 (revisão dos métodos, achado A01; versão anterior em docs/metodo-anterior-2026-12-26/):
- a mixagem e as faixas são feitas numa pasta temporária SÓ desta execução: nunca reaproveita mix.wav ou faixas de outra
  execução e nunca apaga arquivo que não criou;
- vídeo sem áudio: grava resumo.json com "audio": "sem faixa na origem" e sai com código 2 (não inventa medida);
- confere se as 4 faixas existem e se a duração delas bate com a mixagem (até 0,1 s); senão, para com erro;
- o resumo.json é o último arquivo escrito: se ele não existe ou é velho, a medição não terminou.

Correções da revisão de 26/12/2026 (docs/recebidos/revisao-identidades-2026-12-26/):
- R13: os arquivos que SÃO deste programa (lista ARQUIVOS) são apagados da pasta no começo, o manifesto primeiro;
  tudo é escrito numa pasta de preparo e só passa para a pasta final no fim; o manifesto.json (arquivos produzidos
  com hash, hash da entrada, versão e opções) é o ÚLTIMO arquivo: sem manifesto, a medição não terminou. Arquivo
  que não é do programa nunca é apagado. As faixas são alinhadas por regra explícita: diferença de até 0,1 s é
  cortada no comprimento da menor (registrado no resumo); acima disso, para com erro. Vídeo sem faixa de áudio ou
  com áudio mudo (pico abaixo de -90 dBFS) é ESTADO VÁLIDO: resumo com "estado" e as métricas de som em null,
  manifesto gravado, código de saída 2 (os .sh tratam o 2 como "pronto, sem áudio").
- R19: a fala transcrita sai também em fala.json, no formato do transcrever_local ({"idioma", "versao", "modelo",
  "segmentos"}), conferida pelo biblia_comum.carregar_fala.
- R21: sem pulso regular, BPM = null com o motivo (antes um tom puro recebia 117,5 BPM); a diferença voz x resto é
  a mediana das diferenças em quadros SIMULTÂNEOS em que as duas faixas soam (antes eram medianas separadas, e um
  caso de +12,04 dB deu 0); a fonte da separação é declarada (Demucs: voz é estimada, música e efeitos NÃO ficam
  isolados um do outro; "eventos" são ataques candidatos, não efeitos confirmados); a transcrição respeita
  --dispositivo (antes forçava CUDA).
- R44: volume por canal e no conjunto (potência média dos canais, não a soma mono); LUFS integrado, LRA em LU e pico
  verdadeiro em dBTP do conjunto e de cada canal; a escuta em mono fica à parte e, se a soma mono cair 6 dB ou mais
  em relação ao conjunto, a ficha alerta cancelamento de fase sem chamar o estéreo de silencioso.
"""
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import biblia_comum  # noqa: E402

VERSAO = 'audio_faixas 2026-12-26.2'
# R13: só estes nomes são do programa; nada mais na pasta é apagado
ARQUIVOS = ('manifesto.json', 'resumo.json', 'volume_por_quadro.csv', 'eventos.csv', 'batidas.csv', 'palavras.csv',
            'fala.json')
FAIXAS = ('vocals', 'drums', 'bass', 'other')
WAVS = ('mix.wav',) + tuple(f'{k}.wav' for k in FAIXAS)
TOLERANCIA_S = 0.1         # R13: diferença de comprimento aceita entre as faixas (cortada no menor)
PISO_DB = -60.0            # quadro abaixo disto não conta como "soando"
MUDO_DBFS = -90.0          # pico abaixo disto = entrada muda
QUEDA_MONO_DB = -6.0       # R44: soma mono 6 dB abaixo do conjunto = cancelamento de fase
PULSO_MIN = 0.3            # R21: autocorrelação mínima da força dos ataques para confirmar pulso
FONTE = ('Demucs htdemucs: "vocals" é a voz estimada; "sem_voz" = drums + bass + other (música e efeitos juntos, '
         'não isolados um do outro); eventos = ataques candidatos da faixa sem voz, não efeitos confirmados')
UNIDADES = {'db_*': 'dBFS RMS por quadro (potência média dos canais)', 'lufs_*': 'LUFS (EBU R128, integrado)',
            'lra_*': 'LU', 'pico_real_*': 'dBTP (pico verdadeiro)',
            'voz_menos_musica_db': 'dB, mediana das diferenças em quadros simultâneos (pareada)',
            'queda_mono_db': 'dB da soma mono em relação ao conjunto'}


def qps_do_video(video):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                          '-of', 'json', video], capture_output=True, text=True, encoding='utf-8').stdout
    n, d = json.loads(out)['streams'][0]['r_frame_rate'].split('/')
    return float(n) / float(d)


def tem_audio(video):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'json',
                          video], capture_output=True, text=True, encoding='utf-8')
    if out.returncode != 0:
        raise SystemExit(f'ffprobe não conseguiu ler {video}: {out.stderr.strip()}')
    return bool(json.loads(out.stdout or '{}').get('streams'))


def extrair_mix(video, tmp):
    wav = os.path.join(tmp, 'mix.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-vn', '-ac', '2', '-ar', '44100', wav], check=True)
    return wav


def separar_faixas(wav, tmp, dispositivo):
    """Demucs dentro de tmp, que é exclusivo desta execução (nada é reaproveitado de fora)."""
    faixas = os.path.join(tmp, 'faixas')
    subprocess.run([sys.executable, '-m', 'demucs', '-n', 'htdemucs', '-d', dispositivo, '-o', faixas, wav], check=True)
    alvo = os.path.join(faixas, 'htdemucs', os.path.splitext(os.path.basename(wav))[0])
    caminhos = {k: os.path.join(alvo, f'{k}.wav') for k in FAIXAS}
    faltam = [k for k, c in caminhos.items() if not os.path.exists(c)]
    if faltam:
        raise SystemExit(f'o Demucs não gerou as faixas {faltam}: a medição foi interrompida')
    return caminhos


def ler(arq):
    x, sr = sf.read(arq, always_2d=True)
    return x.astype(np.float64), sr


def alinhar(sinais, sr_ref, tolerancia_s=TOLERANCIA_S):
    """R13: regra explícita. Todas as faixas com a mesma taxa; diferença de comprimento até tolerancia_s é cortada
    no comprimento da menor; acima disso, para. Devolve (sinais alinhados, registro da regra)."""
    for k, (x, sr) in sinais.items():
        if sr != sr_ref:
            raise SystemExit(f'a faixa {k} tem taxa {sr} e a mixagem {sr_ref}: medição interrompida')
    comp = {k: len(x) for k, (x, _) in sinais.items()}
    menor, maior = min(comp.values()), max(comp.values())
    if (maior - menor) / sr_ref > tolerancia_s:
        raise SystemExit(f'as faixas diferem {(maior - menor) / sr_ref:.3f} s (> {tolerancia_s} s): medição interrompida')
    out = {k: x[:menor] for k, (x, _) in sinais.items()}
    return out, {'regra': f'corta todas as faixas no comprimento da menor (diferença até {tolerancia_s} s)',
                 'amostras': menor, 'amostras_cortadas': {k: c - menor for k, c in comp.items()}}


def potencia(x):
    """Sinal de potência média dos canais (R44: não é a soma mono, que cancela canais em fase oposta)."""
    x = np.asarray(x, float)
    return (x ** 2).mean(axis=1) if x.ndim == 2 else x ** 2


def db_por_quadro(x, sr, qps):
    """dBFS RMS por quadro do vídeo. x pode ser mono (1D) ou com canais (2D: potência média dos canais)."""
    pw = potencia(x)
    passo = sr / qps
    n = int(len(pw) / passo)
    out = np.empty(n)
    for i in range(n):
        s = pw[int(i * passo):int((i + 1) * passo)]
        out[i] = 10 * np.log10((np.mean(s) if len(s) else 0.0) + 1e-18)
    return out


def pico_dbfs(x):
    p = float(np.max(np.abs(x))) if np.size(x) else 0.0
    return 20 * np.log10(p) if p > 0 else -float('inf')


def fase(x):
    """R44: nível por canal, do conjunto e da soma mono; alerta de cancelamento sem chamar o estéreo de mudo."""
    x = np.asarray(x, float)
    if x.ndim == 1:
        x = x[:, None]

    def db(v):
        r = float(np.sqrt(np.mean(v ** 2))) if np.size(v) else 0.0
        return round(20 * np.log10(r), 2) if r > 0 else None
    canais = {f'canal_{i + 1}': db(x[:, i]) for i in range(x.shape[1])}
    conjunto = db(x)
    mono = db(x.mean(axis=1))
    queda = None
    if conjunto is not None:
        queda = round((mono if mono is not None else -200.0) - conjunto, 2)
    alerta = None
    if x.shape[1] > 1 and queda is not None and queda <= QUEDA_MONO_DB:
        alerta = (f'cancelamento de fase na soma mono ({queda} dB em relação ao conjunto); o estéreo NÃO está '
                  f'silencioso: confira a escuta em mono')
    return {'db_rms_por_canal': canais, 'db_rms_conjunto': conjunto, 'db_rms_soma_mono': mono, 'queda_mono_db': queda,
            'silencioso': bool(conjunto is None or conjunto < MUDO_DBFS), 'alerta': alerta}


def para_analise(x, info_fase):
    """Um canal para os detectores (librosa): a média, ou o 1º canal se a média cancela (R44)."""
    x = np.asarray(x, float)
    if x.ndim == 1:
        return x
    return x[:, 0] if info_fase.get('alerta') else x.mean(axis=1)


def diferenca_pareada(db_a, db_b, piso=PISO_DB):
    """R21: mediana de (a − b) só nos quadros em que as DUAS faixas soam ao mesmo tempo. None se não há par."""
    n = min(len(db_a), len(db_b))
    a, b = np.asarray(db_a[:n]), np.asarray(db_b[:n])
    ok = (a > piso) & (b > piso)
    if not ok.any():
        return None, 0
    return round(float(np.median(a[ok] - b[ok])), 2), int(ok.sum())


def estimar_bpm(y, sr):
    """R21: BPM só com pulso confirmado. Devolve (bpm ou None, tempos das batidas, motivo, força do pulso)."""
    import librosa
    y = np.asarray(y, np.float32)
    if len(y) < sr or float(np.max(np.abs(y))) < 1e-5:
        return None, [], 'sem sinal suficiente', None
    env = librosa.onset.onset_strength(y=y, sr=sr)
    ataques = librosa.onset.onset_detect(onset_envelope=env, sr=sr)
    if len(ataques) < 4:
        return None, [], f'sem pulso: só {len(ataques)} ataque(s)', None
    e = env - env.mean()
    ac = np.correlate(e, e, mode='full')[len(e) - 1:]
    if ac[0] <= 0:
        return None, [], 'sem pulso: força dos ataques constante', None
    ac = ac / ac[0]
    quadros_por_s = sr / 512
    lag_min, lag_max = int(quadros_por_s * 60 / 240), int(quadros_por_s * 60 / 40)
    lag_max = min(lag_max, len(ac) - 1)
    if lag_max <= lag_min:
        return None, [], 'sem pulso: trecho curto demais', None
    forca = float(np.max(ac[lag_min:lag_max + 1]))
    if forca < PULSO_MIN:
        return None, [], f'sem pulso regular (autocorrelação {forca:.2f} < {PULSO_MIN})', round(forca, 3)
    bpm, bat = librosa.beat.beat_track(onset_envelope=env, sr=sr, units='time')
    bpm = float(np.atleast_1d(bpm)[0])
    if bpm <= 0 or len(bat) < 2:
        return None, [], 'sem pulso: o rastreador não achou batidas', round(forca, 3)
    return bpm, [float(t) for t in bat], None, round(forca, 3)


def loudness(wav, filtro=None):
    """R44: LUFS integrado, LRA (LU) e pico verdadeiro (dBTP) pelo ebur128 do ffmpeg."""
    af = (filtro + ',' if filtro else '') + 'ebur128=peak=true'
    err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', wav, '-af', af, '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    resumo = err[err.rfind('Summary:'):] if 'Summary:' in err else ''
    out = {'lufs': None, 'lra_lu': None, 'pico_real_dbtp': None}
    for chave, rotulo in (('lufs', r'I:'), ('lra_lu', r'LRA:'), ('pico_real_dbtp', r'Peak:')):
        m = re.search(rotulo + r'\s+(-?[\d.]+|-inf)', resumo)
        if m:
            out[chave] = None if m.group(1) == '-inf' else float(m.group(1))
    return out


def limpar_antigos(pasta):
    """R13: apaga só o que é deste programa, o manifesto primeiro (sem manifesto = não terminou)."""
    for nome in ARQUIVOS:
        c = os.path.join(pasta, nome)
        if os.path.isfile(c):
            os.remove(c)
    fw = os.path.join(pasta, 'faixas-wav')
    if os.path.isdir(fw):
        for nome in WAVS:
            c = os.path.join(fw, nome)
            if os.path.isfile(c):
                os.remove(c)
        if not os.listdir(fw):
            os.rmdir(fw)


def publicar(preparo, pasta, entrada, opcoes, estado):
    """R13: move o que foi preparado para a pasta e grava o manifesto por último."""
    produzidos = []
    for raiz, _, nomes in os.walk(preparo):
        for nome in sorted(nomes):
            rel = os.path.relpath(os.path.join(raiz, nome), preparo)
            destino = os.path.join(pasta, rel)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            os.replace(os.path.join(raiz, nome), destino)
            produzidos.append({'arquivo': rel.replace(os.sep, '/'), 'sha256': biblia_comum.hash_arquivo(destino),
                               'bytes': os.path.getsize(destino)})
    manifesto = {'programa': 'audio_faixas.py', 'versao': VERSAO, 'versao_comum': biblia_comum.VERSAO,
                 'versao_git': biblia_comum.versao_do_programa(os.path.abspath(__file__)),
                 'entrada': {'arquivo': os.path.basename(entrada), 'sha256': biblia_comum.hash_arquivo(entrada)},
                 'opcoes': opcoes, 'estado': estado, 'arquivos': sorted(produzidos, key=lambda d: d['arquivo'])}
    tmp = os.path.join(pasta, 'manifesto.json.parcial')
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(manifesto, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, os.path.join(pasta, 'manifesto.json'))
    return manifesto


def resumo_sem_som(video, estado, info_fase=None):
    """R13: mudo é estado válido; as chaves existem (os leitores não quebram) e as métricas de som ficam null."""
    return {'estado': estado, 'audio': estado, 'video': os.path.basename(video), 'fonte': None, 'unidades': UNIDADES,
            'duracao_s': None, 'qps': None, 'bpm': None, 'bpm_motivo': estado, 'eventos': None,
            'eventos_por_min': None, 'palavras': None, 'palavras_por_min': None,
            'db_mediano': {k: None for k in ('mix', 'vocals', 'sem_voz', 'drums', 'bass', 'other')},
            'voz_menos_musica_db': None, 'lufs_integrado': None, 'fase': info_fase}


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('video')
    p.add_argument('pasta')
    p.add_argument('--idioma', default=None)
    p.add_argument('--sem-voz', action='store_true', help='pula a transcrição')
    p.add_argument('--manter-wav', action='store_true', help='guarda uma cópia das faixas em PASTA/faixas-wav')
    p.add_argument('--dispositivo', default='cuda', help='cuda (placa de vídeo) ou cpu; vale para o Demucs E a transcrição')
    p.add_argument('--modelo', default='large-v3-turbo', help='modelo do faster-whisper')
    a = p.parse_args(argv)
    if not os.path.exists(a.video):
        raise SystemExit(f'vídeo não encontrado: {a.video}')
    os.makedirs(a.pasta, exist_ok=True)
    limpar_antigos(a.pasta)   # R13: nenhum resultado velho pode parecer atual, nem se esta execução falhar
    opcoes = {k: v for k, v in vars(a).items() if k not in ('video', 'pasta')}
    preparo = tempfile.mkdtemp(prefix='.audio_faixas-preparo-', dir=a.pasta)
    try:
        with tempfile.TemporaryDirectory(prefix='audio_faixas_') as tmp:
            estado, resumo = medir(a, tmp, preparo)
        publicar(preparo, a.pasta, a.video, opcoes, estado)
    finally:
        shutil.rmtree(preparo, ignore_errors=True)
    print(json.dumps(resumo, ensure_ascii=False, default=str))
    if estado != 'medido':
        print(f'{estado}: nada medido de som (estado válido, código 2)', file=sys.stderr)
        return 2
    return 0


def gravar_json(caminho, dados):
    with open(caminho, 'w', encoding='utf-8') as fh:
        json.dump(dados, fh, ensure_ascii=False, indent=1)


def medir(a, tmp, saida):
    """Mede e escreve em `saida` (a pasta de preparo). Devolve (estado, resumo)."""
    if not tem_audio(a.video):
        r = resumo_sem_som(a.video, 'sem faixa na origem')
        gravar_json(os.path.join(saida, 'resumo.json'), r)
        return r['estado'], r
    qps = qps_do_video(a.video)
    wav = extrair_mix(a.video, tmp)
    mix, sr = ler(wav)
    info_fase = fase(mix)
    if len(mix) == 0 or pico_dbfs(mix) < MUDO_DBFS:
        r = resumo_sem_som(a.video, 'mudo', info_fase)
        r['qps'] = qps
        r['duracao_s'] = round(len(mix) / sr, 2) if sr else None
        gravar_json(os.path.join(saida, 'resumo.json'), r)
        return 'mudo', r
    faixas = separar_faixas(wav, tmp, a.dispositivo)
    brutos = {'mix': (mix, sr)}
    for k, arq in faixas.items():
        brutos[k] = ler(arq)
    sinais, alinhamento = alinhar(brutos, sr)
    sinais['sem_voz'] = sinais['drums'] + sinais['bass'] + sinais['other']
    ordem = ['mix', 'vocals', 'drums', 'bass', 'other', 'sem_voz']
    dbs = {k: db_por_quadro(sinais[k], sr, qps) for k in ordem}
    n = min(len(v) for v in dbs.values())
    with open(os.path.join(saida, 'volume_por_quadro.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['quadro', 't'] + [f'db_{k}' for k in ordem])
        for i in range(n):
            w.writerow([i + 1, round(i / qps, 4)] + [round(float(dbs[k][i]), 2) for k in ordem])
    import librosa
    fase_resto = fase(sinais['sem_voz'])
    y = librosa.resample(para_analise(sinais['sem_voz'], fase_resto).astype(np.float32), orig_sr=sr, target_sr=22050)
    on = librosa.onset.onset_detect(y=y, sr=22050, units='time', backtrack=True) if np.max(np.abs(y)) > 1e-5 else []
    forca = librosa.onset.onset_strength(y=y, sr=22050)
    tempos = librosa.times_like(forca, sr=22050)
    with open(os.path.join(saida, 'eventos.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['quadro', 't', 'forca', 'db_sem_voz', 'db_voz', 'classe'])
        for t in on:
            q = int(t * qps)
            f = float(forca[min(len(forca) - 1, np.searchsorted(tempos, t))])
            w.writerow([q + 1, round(float(t), 3), round(f, 2), round(float(dbs['sem_voz'][min(q, n - 1)]), 1),
                        round(float(dbs['vocals'][min(q, n - 1)]), 1), 'ataque_candidato'])
    bpm, bat, motivo_bpm, forca_pulso = estimar_bpm(y, 22050)
    with open(os.path.join(saida, 'batidas.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['quadro', 't'])
        for t in bat:
            w.writerow([int(t * qps) + 1, round(float(t), 3)])
    palavras = 0
    if not a.sem_voz:
        palavras = transcrever(a, sinais['vocals'], sr, qps, saida)
    dur = len(sinais['mix']) / sr

    def med(k):
        v = dbs[k][dbs[k] > PISO_DB]
        return round(float(np.median(v)), 1) if len(v) else None
    dif, pares = diferenca_pareada(dbs['vocals'], dbs['sem_voz'])
    lou = loudness(wav)
    canais = {f'canal_{i + 1}': loudness(wav, f'pan=mono|c0=c{i}') for i in range(sinais['mix'].shape[1])}
    lou_mono = loudness(wav, 'pan=mono|c0=0.5*c0+0.5*c1') if sinais['mix'].shape[1] == 2 else None
    resumo = {'estado': 'medido', 'fonte': FONTE, 'unidades': UNIDADES, 'alinhamento': alinhamento,
              'duracao_s': round(dur, 2), 'qps': qps,
              'bpm': round(bpm, 1) if bpm is not None else None, 'bpm_motivo': motivo_bpm,
              'pulso_autocorrelacao': forca_pulso,
              'eventos': len(on), 'eventos_classe': 'ataque_candidato',
              'eventos_por_min': round(len(on) / dur * 60, 1), 'palavras': palavras,
              'palavras_por_min': round(palavras / dur * 60, 1) if palavras else None,
              'db_mediano': {k: med(k) for k in ('mix', 'vocals', 'sem_voz', 'drums', 'bass', 'other')},
              'voz_menos_musica_db': dif, 'voz_menos_musica_quadros_pareados': pares,
              'lufs_integrado': lou['lufs'], 'lra_lu': lou['lra_lu'], 'pico_real_dbtp': lou['pico_real_dbtp'],
              'por_canal': canais, 'escuta_mono': lou_mono, 'fase': fase(sinais['mix'])}
    gravar_json(os.path.join(saida, 'resumo.json'), resumo)
    if a.manter_wav:  # por padrão ficam só as tabelas (o usuário não quer encher o disco, 15/12/2026)
        destino = os.path.join(saida, 'faixas-wav')
        os.makedirs(destino, exist_ok=True)
        for k, arq in faixas.items():
            shutil.copy2(arq, os.path.join(destino, f'{k}.wav'))
        shutil.copy2(wav, os.path.join(destino, 'mix.wav'))
    return 'medido', resumo


def transcrever(a, voz, sr, qps, saida):
    """Transcreve a voz separada no dispositivo pedido (R21) e grava palavras.csv e fala.json (R19)."""
    import librosa
    if a.dispositivo == 'cuda':
        try:
            import torch  # as DLLs da CUDA 12 (cublas, cudnn) que o faster-whisper procura vêm com o PyTorch
            os.environ['PATH'] = os.path.join(os.path.dirname(torch.__file__), 'lib') + os.pathsep + os.environ['PATH']
        except ImportError:
            pass
    from faster_whisper import WhisperModel
    modelo = WhisperModel(a.modelo, device=a.dispositivo, compute_type='float16' if a.dispositivo == 'cuda' else 'int8')
    v = para_analise(voz, fase(voz))
    voz16 = librosa.resample(v.astype(np.float32), orig_sr=sr, target_sr=16000)
    segs, info = modelo.transcribe(voz16, language=a.idioma, word_timestamps=True, vad_filter=True)
    fala = {'idioma': info.language, 'versao': VERSAO, 'modelo': a.modelo, 'dispositivo': a.dispositivo,
            'segmentos': []}
    palavras = 0
    with open(os.path.join(saida, 'palavras.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['q_ini', 'q_fim', 't_ini', 't_fim', 'palavra', 'confianca'])
        for s in segs:
            seg = {'ini': round(s.start, 3), 'fim': round(s.end, 3), 'texto': s.text.strip(), 'palavras': []}
            for p_ in s.words or []:
                w.writerow([int(p_.start * qps) + 1, int(p_.end * qps) + 1, round(p_.start, 3), round(p_.end, 3),
                            p_.word.strip(), round(p_.probability, 3)])
                seg['palavras'].append([round(p_.start, 3), round(p_.end, 3), p_.word.strip()])
                palavras += 1
            fala['segmentos'].append(seg)
    biblia_comum.carregar_fala(fala)   # R19: o formato único aceita (senão para)
    gravar_json(os.path.join(saida, 'fala.json'), fala)
    return palavras


if __name__ == '__main__':
    sys.exit(main())
