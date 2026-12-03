# Uso: python3 -I ferramentas/narrar.py PASTA [--confirmar]
#
# Gera a narração do PASTA/pedido.json na ElevenLabs, com o tempo de cada letra
# (/with-timestamps), e salva PASTA/narracao-bruta.mp3 e PASTA/alinhamento.json.
# Gasta créditos da ElevenLabs (cerca de 1 por caractere do texto, marcas incluídas). Sem
# --confirmar, o script só mostra o tamanho do pedido e não gera nada.
#
# O pedido.json:
#   {"voz": "nome, para quem lê", "voice_id": "...", "model_id": "eleven_v3",
#    "language_code": "pt", "voice_settings": {"stability": 0.5}, "seed": 7,
#    "text": "[excited] Nesta cidade, ..."}
# Opcional: "previous_text" e "next_text", o texto que vem antes e depois desta gravação (a voz
# não lê; serve para a entonação continuar a da gravação de antes, quando o vídeo junta duas).
# No eleven_v3, o texto aceita marcas de emoção entre colchetes ([excited], [whispers],
# [shouts], [laughs], [mischievously]...), que a voz não lê; MAIÚSCULAS dão ênfase e
# reticências dão peso e pausa. O eleven_multilingual_v2 lê as marcas em voz alta: não use
# marcas com ele (o script recusa). A montagem (montar_teste.py) tira as marcas da legenda e
# confere se a voz leu exatamente as palavras do roteiro.
import argparse
import base64
import json
import os
import re

import requests

API = 'https://api.elevenlabs.io/v1/text-to-speech/{}/with-timestamps?output_format=mp3_44100_128'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pasta')
    ap.add_argument('--confirmar', action='store_true', help='gera de verdade (gasta créditos)')
    a = ap.parse_args()
    with open(os.path.join(a.pasta, 'pedido.json'), encoding='utf-8') as f:
        ped = json.load(f)
    marcas = re.findall(r'\[[^\]]+\]', ped['text'])
    if marcas and not ped['model_id'].startswith('eleven_v3'):
        raise SystemExit(f"o modelo {ped['model_id']} lê as marcas em voz alta: tire {marcas[:3]}...")
    print(f"{ped.get('voz', ped['voice_id'])} | {ped['model_id']} | {len(ped['text'])} caracteres "
          f"| {len(marcas)} marcas | ajustes {ped.get('voice_settings', {})}")
    if not a.confirmar:
        print('nada gerado (use --confirmar para gerar)')
        return
    corpo = {k: ped[k] for k in ('text', 'model_id', 'language_code', 'voice_settings', 'seed',
                                 'previous_text', 'next_text') if k in ped}
    r = requests.post(API.format(ped['voice_id']), json=corpo, headers={'xi-api-key': 'proxy-injected'},
                      timeout=600)
    if r.status_code != 200:
        raise SystemExit(f'erro {r.status_code}: {r.text[:500]}')
    d = r.json()
    with open(os.path.join(a.pasta, 'narracao-bruta.mp3'), 'wb') as f:
        f.write(base64.b64decode(d['audio_base64']))
    with open(os.path.join(a.pasta, 'alinhamento.json'), 'w', encoding='utf-8') as f:
        json.dump(d['alignment'], f, ensure_ascii=False)
    fim = d['alignment']['character_end_times_seconds'][-1]
    print(f'ok: {a.pasta}/narracao-bruta.mp3 ({fim:.1f} s)')


if __name__ == '__main__':
    main()
