# Uso: python3 -I ferramentas/transcrever_local.py VIDEO SAIDA.json [modelo] [--dispositivo cpu|cuda] [--idioma pt]
# Transcreve a fala com o tempo de cada palavra, de graça e sem créditos (faster-whisper no processador).
# Instalar antes: pip install faster-whisper. Modelo padrão: small (bom em inglês e português).
# Saída: {"idioma": "en", "versao": "...", "modelo": "small", "dispositivo": "cpu",
#         "segmentos": [{"ini", "fim", "texto", "palavras": [[ini, fim, palavra], ...]}]}
# Criado em 26/12/2026 para a análise frame a frame das 43 referências de Roblox.
#
# R19 (revisão 26/12/2026): a saída continua no formato {"idioma", "segmentos"} (conferir_acoes.py e outros
# dependem dele), agora com "versao" e "modelo"; antes de gravar, a fala é relida pelo formato único
# (biblia_comum.carregar_fala), que recusa tempo faltando, negativo ou fim antes do início. O arquivo só é
# escrito no fim, por troca atômica (um arquivo pela metade nunca fica com o nome final).
import argparse
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import biblia_comum  # noqa: E402

VERSAO = 'transcrever_local 2026-12-26.2'


def ler_pcm(video):
    """Decodifica pelo ffmpeg (o av do faster-whisper falhou nesta máquina): mono, 16 kHz, float32."""
    import numpy as np
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768


def montar_saida(segs, idioma, modelo, dispositivo='cpu'):
    """O JSON de saída a partir dos segmentos do faster-whisper (objetos com start, end, text e words)."""
    out = {'idioma': idioma, 'versao': VERSAO, 'versao_comum': biblia_comum.VERSAO, 'modelo': modelo,
           'dispositivo': dispositivo, 'segmentos': []}
    for s in segs:
        out['segmentos'].append({'ini': round(s.start, 2), 'fim': round(s.end, 2), 'texto': s.text.strip(),
                                 'palavras': [[round(w.start, 2), round(w.end, 2), w.word.strip()]
                                              for w in (s.words or [])]})
    biblia_comum.carregar_fala(out)   # R19: recusa (SystemExit) o que o formato único não aceita
    return out


def gravar(out, caminho):
    tmp = caminho + '.parcial'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    os.replace(tmp, caminho)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('saida')
    ap.add_argument('modelo', nargs='?', default='small')
    ap.add_argument('--dispositivo', default='cpu', help='cpu (padrão) ou cuda')
    ap.add_argument('--idioma', default=None, help='força o idioma (padrão: detectado)')
    a = ap.parse_args(argv)
    from faster_whisper import WhisperModel
    audio = ler_pcm(a.video)
    m = WhisperModel(a.modelo, device=a.dispositivo, compute_type='int8' if a.dispositivo == 'cpu' else 'float16')
    segs, info = m.transcribe(audio, language=a.idioma, word_timestamps=True, vad_filter=True)
    gravar(montar_saida(segs, info.language, a.modelo, a.dispositivo), a.saida)


if __name__ == '__main__':
    main()
