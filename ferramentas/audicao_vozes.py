# Uso: python3 -I ferramentas/audicao_vozes.py LISTA.json SAIDA.mp4
#
# Monta um vídeo de audição de vozes: para cada voz da lista, uma tela com o número, o nome
# e a origem da voz, e a amostra tocando. As amostras ficam todas com o mesmo volume
# (-16 LUFS), para a comparação ser justa.
#
# LISTA.json: {"frase": "texto lido nas amostras (aparece pequeno na tela)",
#              "vozes": [{"arquivo": "caminho/amostra.mp3", "nome": "Matheus",
#                         "origem": "brasileira, da biblioteca da ElevenLabs"}, ...],
#              "rotulo": "VERSÃO"}   (opcional; o padrão é "VOZ", que aparece como "VOZ 1")
# Cada voz pode ter a sua "frase" (o texto pequeno da tela) e o seu "titulo" (o texto grande,
# no lugar de "VOZ 1"). O nome diminui sozinho se não couber na tela.
# Os caminhos dos arquivos são relativos à pasta do LISTA.json.
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, SR = 1920, 1080, 48000
FONTE = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FONTE_TEXTO = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
SILENCIO = 0.7


def fonte(arq, tamanho):
    try:
        return ImageFont.truetype(arq, tamanho)
    except OSError:
        return ImageFont.truetype(FONTE, tamanho)


def quebrar(texto, f, largura, d):
    linhas, atual = [], ''
    for p in texto.split():
        teste = (atual + ' ' + p).strip()
        if d.textlength(teste, font=f) > largura and atual:
            linhas.append(atual)
            atual = p
        else:
            atual = teste
    return linhas + ([atual] if atual else [])


def cartao(i, total, voz, frase, rotulo='VOZ'):
    img = Image.new('RGB', (W, H), (16, 20, 36))
    d = ImageDraw.Draw(img)
    titulo = voz.get('titulo', f'{rotulo} {i}')
    d.text((W / 2, H * 0.28), titulo, font=fonte(FONTE, 170), fill=(255, 214, 0), anchor='mm')
    tam = 110
    while tam > 50 and d.textlength(voz['nome'], font=fonte(FONTE, tam)) > W * 0.92:
        tam -= 4
    d.text((W / 2, H * 0.45), voz['nome'], font=fonte(FONTE, tam), fill='white', anchor='mm')
    d.text((W / 2, H * 0.56), voz['origem'], font=fonte(FONTE_TEXTO, 48), fill=(170, 178, 200), anchor='mm')
    f = fonte(FONTE_TEXTO, 38)
    y = H * 0.72
    for linha in quebrar(frase if not voz.get('frase') else voz['frase'], f, W * 0.8, d):
        d.text((W / 2, y), linha, font=f, fill=(120, 128, 150), anchor='mm')
        y += 52
    d.text((W - 40, H - 40), f'{i} de {total}', font=fonte(FONTE_TEXTO, 34), fill=(90, 98, 120), anchor='rb')
    return img


def amostra_normalizada(arq, tmp, i):
    saida = os.path.join(tmp, f'amostra-{i}.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', arq, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
                    '-ar', str(SR), '-ac', '1', saida], check=True)
    return sf.read(saida)[0]


def main():
    lista_arq, saida = sys.argv[1], sys.argv[2]
    base = os.path.dirname(os.path.abspath(lista_arq))
    with open(lista_arq, encoding='utf-8') as f:
        lista = json.load(f)
    vozes = lista['vozes']
    with tempfile.TemporaryDirectory() as tmp:
        partes, concat = [], []
        for i, voz in enumerate(vozes, 1):
            y = amostra_normalizada(os.path.join(base, voz['arquivo']), tmp, i)
            pausa = np.zeros(int(SILENCIO * SR))
            trecho = np.concatenate([pausa, y, pausa])
            partes.append(trecho)
            img = os.path.join(tmp, f'cartao-{i}.png')
            cartao(i, len(vozes), voz, lista.get('frase', ''), lista.get('rotulo', 'VOZ')).save(img)
            concat.append(f"file '{img}'\nduration {len(trecho) / SR:.3f}\n")
        concat.append(f"file '{img}'\n")
        with open(os.path.join(tmp, 'lista.txt'), 'w') as f:
            f.write(''.join(concat))
        audio = os.path.join(tmp, 'audio.wav')
        sf.write(audio, np.concatenate(partes), SR)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i',
                        os.path.join(tmp, 'lista.txt'), '-i', audio, '-map', '0:v', '-map', '1:a',
                        '-c:v', 'libx264', '-r', '30', '-pix_fmt', 'yuv420p', '-tune', 'stillimage',
                        '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', saida],
                       check=True)
    print('audição em', saida)


if __name__ == '__main__':
    main()
