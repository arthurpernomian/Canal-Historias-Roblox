# Uso: python3 -I ferramentas/voz_pronta.py PASTA_DO_TESTE PASTA_DA_NARRACAO SAIDA.wav [--json montagem.json]
#
# Passa uma narração (PASTA_DA_NARRACAO/narracao-bruta.mp3 e alinhamento.json, feitos com o
# narrar.py) pela mesma preparação da montagem do teste: as pausas, o ritmo e o tratamento do
# "narracao" do montagem.json. Com "-" no lugar da PASTA_DA_NARRACAO, usa a narração da própria
# montagem (que pode ter várias gravações). Salva só a voz (SAIDA.wav) e o tempo de cada palavra
# (SAIDA.json, no formato da transcrição), para ouvir, medir (medir_voz.py) e comparar takes
# (audicao_vozes.py) antes de montar o vídeo.
import argparse
import json
import os
import sys
import tempfile

import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import montar_teste as mt  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pasta')
    ap.add_argument('narracao')
    ap.add_argument('saida')
    ap.add_argument('--json', default='montagem.json')
    a = ap.parse_args()
    pasta = os.path.abspath(a.pasta)
    with open(os.path.join(pasta, a.json), encoding='utf-8') as f:
        m = json.load(f)
    with open(os.path.join(mt.RAIZ, m['roteiro']), encoding='utf-8') as f:
        linhas = [x['narracao'] for x in mt.linhas_dos_trechos(f.read(), m)]
    cfg = dict(m['narracao'])
    if a.narracao != '-':
        base = os.path.abspath(a.narracao)
        cfg['audio'] = os.path.join(base, 'narracao-bruta.mp3')
        cfg['alinhamento'] = os.path.join(base, 'alinhamento.json')
    avisos = []
    with tempfile.TemporaryDirectory() as tmp:
        voz, pal, _, fator = mt.preparar_narracao(pasta, cfg, linhas, tmp, avisos)
    sf.write(a.saida, voz, mt.SR)
    with open(os.path.splitext(a.saida)[0] + '.json', 'w', encoding='utf-8') as f:
        json.dump({'words': [{'text': p['texto'], 'start': round(p['ini'], 3), 'end': round(p['fim'], 3),
                              'type': 'word'} for p in pal]}, f, ensure_ascii=False)
    fala = pal[-1]['fim'] - pal[0]['ini']
    print(f'{a.saida}: {pal[-1]["fim"]:.1f} s, {len(pal) / fala * 60:.0f} palavras por minuto, ritmo x{fator:.3f}')
    for av in avisos:
        print('aviso:', av)


if __name__ == '__main__':
    main()
