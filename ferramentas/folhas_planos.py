# Uso: python3 -I ferramentas/folhas_planos.py VIDEO PLANOS.csv FALA.json PASTA_SAIDA [opções]
# Um frame do meio de cada plano, em folhas de 6x3, com o número do plano e o tempo: serve para olhar a estética
# (identidade visual) e a encenação (câmera, atuação) de um vídeo inteiro de uma vez. Criado em 26/12/2026.
#
# Revisão de 26/12/2026 (R18 e R27):
# - A tabela de planos é lida pelo biblia_comum.carregar_planos (aceita a do quadro_a_quadro, t_ini/dur, e a do
#   medir_movimento, inicio/fim/duracao). FALA.json pode ser '-' (sem fala); com fala, o indice.csv lista as
#   palavras de cada plano.
# - R27: cada célula mantém a proporção do vídeo (com margem preta), nada é esticado: um círculo continua círculo
#   em 1080x1440, 1080x1920 ou 1920x1080.
# - R27: as folhas são só TRIAGEM. Uma imagem do meio pode perder um evento curto. Para conferir ação, olhar,
#   abertura e continuidade, use a sequência completa de um trecho:
#     --trecho INI FIM      grava TODOS os quadros entre INI e FIM (s) em PASTA_SAIDA/trecho-INI-FIM/, com o tempo
#                           de apresentação de cada um em trecho.csv (aqui PLANOS.csv e FALA.json podem ser '-')
#     --amostras N          N imagens por plano, espalhadas nele (padrão 1, a do meio)
import argparse
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from biblia_comum import carregar_fala, carregar_planos, dentro, gravar_meta, hash_arquivo  # noqa: E402

CEL_L, CEL_A = 240, 426   # célula da folha (em pé); o vídeo cabe dentro dela sem esticar


def filtro_celula(rotulo=None, larg=CEL_L, alt=CEL_A):
    """R27: reduz mantendo a proporção e completa com margem preta até larg x alt."""
    f = (f'scale={larg}:{alt}:force_original_aspect_ratio=decrease,'
         f'pad={larg}:{alt}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1')
    if rotulo:
        f += f",drawtext=text='{rotulo}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black"
    return f


def tempos_do_plano(p, amostras):
    return [p['ini'] + (k + 0.5) / amostras * p['dur'] for k in range(amostras)]


def extrair_celulas(video, planos, out, amostras=1, rotular=True):
    """Uma imagem por amostra de cada plano. Devolve [(caminho, plano, t)]."""
    os.makedirs(out, exist_ok=True)
    feitas = []
    for i, p in enumerate(planos):
        for k, t in enumerate(tempos_do_plano(p, amostras)):
            sufixo = f'-{k + 1}' if amostras > 1 else ''
            q = os.path.join(out, f'p{i:03d}{sufixo}.jpg')
            rotulo = f'{i + 1}{sufixo} {t:.2f}s' if rotular else None
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1',
                            '-vf', filtro_celula(rotulo), q], check=True, stdin=subprocess.DEVNULL)
            if os.path.exists(q):
                feitas.append((q, p['id'], t))
    return feitas


def montar_folhas(imagens, out):
    folhas = []
    for k in range(0, len(imagens), 18):
        g = imagens[k:k + 18]
        ent = sum([['-i', x] for x in g], [])
        flt = ((''.join(f'[{j}:v]' for j in range(len(g))) + f'concat=n={len(g)}:v=1:a=0,tile=6x3:padding=3')
               if len(g) > 1 else '[0:v]tile=6x3:padding=3')
        destino = os.path.join(out, f'folha-{k // 18:02d}.jpg')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', flt, '-frames:v', '1', destino],
                       check=True, stdin=subprocess.DEVNULL)
        folhas.append(destino)
    return folhas


def extrair_trecho(video, ini, fim, out, larg=None):
    """R27: TODOS os quadros com tempo de apresentação em [ini, fim), em PNG, sem pular nem repetir quadro
    (-fps_mode passthrough). Devolve [(caminho, t)] e grava trecho.csv. larg (opcional) reduz mantendo a proporção."""
    if fim <= ini:
        raise SystemExit(f'--trecho: o fim ({fim}) precisa ser depois do início ({ini})')
    pasta = os.path.join(out, f'trecho-{ini:.3f}-{fim:.3f}')
    os.makedirs(pasta, exist_ok=True)
    for velho in os.listdir(pasta):
        if velho.startswith('q') and velho.endswith('.png'):
            os.remove(os.path.join(pasta, velho))
    vf = 'showinfo' + (f',scale={larg}:-2' if larg else '')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostdin', '-loglevel', 'info', '-y', '-copyts',
                        '-ss', f'{ini:.6f}', '-t', f'{fim - ini:.6f}', '-i', video, '-map', '0:v:0',
                        '-fps_mode', 'passthrough', '-vf', vf, os.path.join(pasta, 'q%05d.png')],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f'{video}: o ffmpeg falhou ao extrair o trecho: {r.stderr.strip()[-400:]}')
    tempos = [float(x) for x in re.findall(r'Parsed_showinfo.*\bn:\s*\d+.*?\bpts_time:\s*(\S+)', r.stderr)]
    arquivos = sorted(x for x in os.listdir(pasta) if x.startswith('q') and x.endswith('.png'))
    if len(tempos) != len(arquivos):
        raise SystemExit(f'trecho: {len(arquivos)} imagens e {len(tempos)} tempos; não dá para ligar cada quadro ao tempo')
    saida = [(os.path.join(pasta, a), t) for a, t in zip(arquivos, tempos) if dentro(t, ini, fim)]
    with open(os.path.join(pasta, 'trecho.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['arquivo', 't'])
        for c, t in saida:
            w.writerow([os.path.basename(c), round(t, 6)])
    return saida


def main():
    ap = argparse.ArgumentParser(description='Folhas de planos (triagem) e sequência completa de um trecho.')
    ap.add_argument('video')
    ap.add_argument('planos', help="PLANOS.csv (ou '-' com --trecho)")
    ap.add_argument('fala', help="FALA.json (ou '-' para sem fala)")
    ap.add_argument('pasta')
    ap.add_argument('--amostras', type=int, default=1, help='imagens por plano, espalhadas nele (padrão 1)')
    ap.add_argument('--trecho', nargs=2, type=float, metavar=('INI', 'FIM'),
                    help='grava todos os quadros entre INI e FIM (s) para conferir ação')
    a = ap.parse_args()
    if a.amostras < 1:
        raise SystemExit('--amostras precisa ser 1 ou mais')
    os.makedirs(a.pasta, exist_ok=True)
    if a.trecho:
        qs = extrair_trecho(a.video, a.trecho[0], a.trecho[1], a.pasta)
        print(len(qs), f'quadros de {a.trecho[0]:.3f} a {a.trecho[1]:.3f} s em',
              os.path.dirname(qs[0][0]) if qs else a.pasta)
        if a.planos == '-':
            return
    if a.planos == '-':
        raise SystemExit("PLANOS.csv '-' só vale com --trecho")
    planos = carregar_planos(a.planos)
    fala = carregar_fala(a.fala) if a.fala != '-' else []
    feitas = extrair_celulas(a.video, planos, a.pasta, a.amostras)
    folhas = montar_folhas([c for c, _, _ in feitas], a.pasta)
    with open(os.path.join(a.pasta, 'indice.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['imagem', 'plano', 't', 'plano_ini', 'plano_fim', 'palavras_do_plano'])
        por_id = {p['id']: p for p in planos}
        for c, pid, t in feitas:
            p = por_id[pid]
            palavras = ' '.join(x['palavra'] for x in fala if dentro(x['ini'], p['ini'], p['fim']))
            w.writerow([os.path.basename(c), pid, round(t, 4), p['ini'], p['fim'], palavras])
    gravar_meta(os.path.join(a.pasta, 'indice.csv'), programa='folhas_planos.py', video=os.path.abspath(a.video),
                hash_video=hash_arquivo(a.video), planos=os.path.abspath(a.planos), amostras_por_plano=a.amostras,
                celula=[CEL_L, CEL_A], proporcao='mantida, com margem preta', uso='triagem (ver --trecho para ação)')
    print(len(planos), 'planos,', len(feitas), 'imagens,', len(folhas), 'folhas em', a.pasta)


if __name__ == '__main__':
    main()
