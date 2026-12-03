# Uso: python3 -I ferramentas/contar_enquadramentos.py VIDEO PLANOS.csv [LIMIAR]
#
# Conta quantos enquadramentos diferentes um vídeo usa: o quadro do meio de cada plano de 0,5 s
# ou mais (o PLANOS.csv é o do medir_movimento.py), reduzido a 48 x 27 em cinza, sem a faixa da
# legenda. Dois planos com miniaturas muito parecidas (correlação de LIMIAR ou mais; 0,80 se não
# disser) contam como o mesmo enquadramento: a mesma imagem ou o mesmo ângulo, repetido.
# É uma conta aproximada: a mesma imagem com um zoom bem diferente conta como outro enquadramento.
# Serve para comparar quanto cada vídeo repete as imagens. Em 03/12/2026: Custki "Cidade", 605
# enquadramentos em 666 planos; "Casar", 802 em 1.016 (referencias/custki-e-nossa-producao.md).
import csv
import subprocess
import sys

import numpy as np

LARG, ALT, QPS = 48, 27, 4
LIMIAR = 0.80


def vetor(miniatura):
    """A miniatura sem a faixa de baixo (a legenda), centrada e com tamanho 1."""
    v = np.asarray(miniatura, np.float32)[3:22].ravel()
    v = v - v.mean()
    return v / (np.linalg.norm(v) + 1e-6)


def agrupar(vetores, limiar=LIMIAR):
    """O enquadramento de cada plano: o número do grupo, na ordem em que aparecem. Um plano entra
    no primeiro grupo cujo primeiro plano se parece com ele (correlação >= limiar)."""
    representantes, dono = [], []
    for v in vetores:
        for g, r in enumerate(representantes):
            if float(v @ r) >= limiar:
                dono.append(g)
                break
        else:
            representantes.append(v)
            dono.append(len(representantes) - 1)
    return dono


def miniaturas(video):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'fps={QPS},scale={LARG}:{ALT},format=gray',
                        '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, ALT, LARG)


def main():
    if len(sys.argv) not in (3, 4):
        raise SystemExit('uso: contar_enquadramentos.py VIDEO PLANOS.csv [LIMIAR]')
    video, planos_csv = sys.argv[1], sys.argv[2]
    limiar = float(sys.argv[3]) if len(sys.argv) == 4 else LIMIAR
    planos = [p for p in csv.DictReader(open(planos_csv)) if float(p['duracao']) >= 0.5]
    q = miniaturas(video)
    meio = lambda p: min(int(round((float(p['inicio']) + float(p['fim'])) / 2 * QPS)), len(q) - 1)
    dono = agrupar([vetor(q[meio(p)]) for p in planos], limiar)
    tam = np.bincount(dono)
    print(f'{len(planos)} planos de 0,5 s ou mais, {len(tam)} enquadramentos diferentes '
          f'({len(planos) / len(tam):.2f} planos por enquadramento); repetidos: {int((tam > 1).sum())}; '
          f'o mais usado aparece {tam.max()} vezes')


if __name__ == '__main__':
    main()
