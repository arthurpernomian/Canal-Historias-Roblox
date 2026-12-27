# Uso: python3 -I ferramentas/conferir_acoes.py VIDEO.mp4 FALA.json SAIDA_PASTA [--extra palavra1,palavra2]
#
# Regra de 25/12/2026 [usuário]: "as ações dos personagens são falsas e elas precisam ser reais. se ele falou que as
# pessoas estão segurando a corda, então ele tem que segurar a corda". Antes de postar qualquer vídeo 3D, a NUVEM
# olha cada momento da narração com palavra de AÇÃO (verbos de mexer, pegar, puxar, correr...) ou de QUANTIDADE
# (todo mundo, vila inteira, cem...): a imagem precisa mostrar exatamente o que a voz diz, no mesmo momento.
#
# Versão 2 (26/12/2026, achado R03 da revisão das identidades):
# - lê os dois formatos de fala do projeto: {"palavras": [[ini, fim, palavra], ...]} (narração) e
#   {"segmentos": [{"palavras": [[ini, fim, palavra], ...]}]} (saída do ferramentas/transcrever_local.py);
# - palavras de ação seguidas viram UM momento (nada é descartado): "e puxei três vezes" vira um trecho só;
# - cada momento ganha uma fileira de 6 frames, do começo da fala até 1,2 s depois do fim, para ver o trecho contínuo
#   (contar os 3 puxões, ver a mão encostar), e não um frame solto;
# - os frames mantêm a proporção do vídeo (margem preta, nada esticado).
# Saída: folha-NN.jpg (3 momentos por folha) e conferencia.md, para marcar ok / errado em cada momento.
# A ferramenta só aponta onde olhar: quem confere é a pessoa, frame a frame, no trecho inteiro.
import argparse
import json
import os
import re
import subprocess

ACOES = (r'segur|pux|empurr|agarr|peg|solt|amarr|corr|pul|nad|rem|and[aeo]|anda|caminh|subi|desc|ca[iíu]|abr|fech|'
         r'tranc|abra[cç]|beij|bat|chut|jog|lev|carreg|arrast|voa|voo|vo[aã]|fug|entr|sa[ií]|olh|vir|apont|dorm|'
         r'acord|cant|grit|chor|ri[ru]|tamp|escond|mord|com[ei]|devor|engol|ergu|levant|sent|deit|ajoelh|cav|qu?ebr')
QUANTIDADE = (r'todo|toda|todos|todas|inteir|multid|vila|cidade|ilha|escola|cem|mil|dez|vinte|trinta|muit|v[aá]ri|'
              r'centen|milh|fila|grupo|povo|gente|dois|duas|tr[eê]s|quatro|cinco|seis|sete|oito|nove|\d')
JUNTAR_S = 1.5      # palavras marcadas a menos disto uma da outra ficam no mesmo momento
ANTES_S = 0.3       # a janela começa um pouco antes da 1ª palavra
DEPOIS_S = 1.2      # e vai até um pouco depois da última (a ação pode vir logo depois da fala)
FRAMES = 6
LARG, ALT = 180, 320


def carregar_palavras(caminho):
    """Devolve [(ini, fim, palavra)] em ordem, dos dois formatos de fala do projeto."""
    dados = json.load(open(caminho, encoding='utf-8'))
    if isinstance(dados, dict) and 'palavras' in dados:
        brutas = dados['palavras']
    elif isinstance(dados, dict) and 'segmentos' in dados:
        brutas = [p for s in dados['segmentos'] for p in s.get('palavras', [])]
    else:
        raise SystemExit(f'{caminho}: formato de fala desconhecido (esperava "palavras" ou "segmentos")')
    saida = []
    for p in brutas:
        if isinstance(p, dict):
            ini, fim, w = p.get('ini', p.get('start')), p.get('fim', p.get('end')), p.get('palavra', p.get('text'))
        else:
            ini, fim, w = p[0], p[1], p[2]
        if ini is None or fim is None or w is None:
            raise SystemExit(f'{caminho}: palavra sem tempo ou sem texto: {p!r}')
        saida.append((float(ini), float(fim), str(w)))
    return sorted(saida, key=lambda x: x[0])


def limpar(w):
    return re.sub(r'[^\wáéíóúâêôãõç]', '', w.lower())


def marcar(palavras, extra=()):
    padrao = re.compile(r'^(' + ACOES + '|' + QUANTIDADE + ')')
    return [i for i, (_, _, w) in enumerate(palavras)
            if limpar(w) and (padrao.match(limpar(w)) or limpar(w) in extra)]


def agrupar(palavras, indices):
    """Junta palavras marcadas próximas num momento. Nenhuma marcada é descartada."""
    momentos = []
    for i in indices:
        ini, fim, _ = palavras[i]
        if momentos and ini - momentos[-1]['fim_fala'] <= JUNTAR_S:
            momentos[-1]['fim_fala'] = fim
            momentos[-1]['indices'].append(i)
        else:
            momentos.append({'ini_fala': ini, 'fim_fala': fim, 'indices': [i]})
    for m in momentos:
        m['ini'] = max(0.0, m['ini_fala'] - ANTES_S)
        m['fim'] = m['fim_fala'] + DEPOIS_S
        a, b = m['indices'][0], m['indices'][-1]
        m['marcadas'] = [palavras[i][2] for i in m['indices']]
        m['trecho'] = ' '.join(x[2] for x in palavras[max(0, a - 5):b + 5])
    return momentos


def tempos_do_momento(m, n=FRAMES):
    passo = (m['fim'] - m['ini']) / (n - 1)
    return [round(m['ini'] + k * passo, 3) for k in range(n)]


def duracao(video):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def frame(video, t, destino, rotulo):
    rot = rotulo.replace(':', '').replace("'", '').replace('\\', '')
    vf = (f'scale={LARG}:{ALT}:force_original_aspect_ratio=decrease,pad={LARG}:{ALT}:(ow-iw)/2:(oh-ih)/2,'
          f"drawtext=text='{rot}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black"
          + (":fontfile='C\\:/Windows/Fonts/arial.ttf'" if os.name == 'nt' else ''))   # no Windows, sem fonte o ffmpeg trava (27/12/2026)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1', '-vf', vf,
                    destino], check=True)
    if not os.path.exists(destino):
        raise SystemExit(f'não saiu frame em {t:.2f} s de {video}')


def principal():
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('palavras', help='fala com tempos: narração ({"palavras"}) ou transcrever_local ({"segmentos"})')
    ap.add_argument('saida')
    ap.add_argument('--extra', default='', help='palavras a mais para marcar, separadas por vírgula')
    a = ap.parse_args()
    pal = carregar_palavras(a.palavras)
    extra = {limpar(e) for e in a.extra.split(',') if e.strip()}
    momentos = agrupar(pal, marcar(pal, extra))
    total = duracao(a.video)
    os.makedirs(a.saida, exist_ok=True)
    linhas = ['# Conferência das ações (regra de 25/12/2026; versão 2 de 26/12/2026)', '',
              f'Vídeo: `{a.video}`. Cada momento tem 6 frames, do começo da fala até 1,2 s depois. Para cada um: a imagem '
              'mostra **exatamente** a ação e a quantidade que a voz diz, no trecho inteiro? (a mão encosta no que '
              'segura; nada atravessa nada; quem é puxado se move pela força; "três vezes" são três ciclos; o número '
              'de pessoas é o dito, e "vila" ou "todo mundo" são 20 a 30 ou mais). Na dúvida, abrir o trecho no vídeo '
              'em velocidade reduzida.', '',
              '| # | Trecho (s) | Palavras marcadas | Narração | Ação e quantidade esperadas | ok / errado / ? e por quê |',
              '|---|---|---|---|---|---|']
    fileiras = []
    for n, m in enumerate(momentos):
        quadros = []
        for k, t in enumerate(tempos_do_momento(m)):
            t = min(t, max(0.0, total - 0.05))
            q = os.path.join(a.saida, f'm{n:03d}-{k}.jpg')
            frame(a.video, t, q, f'{n}  {t:.2f}s' if k else f'{n}  {t:.2f}s  {m["marcadas"][0]}')
            quadros.append(q)
        fileira = os.path.join(a.saida, f'm{n:03d}.jpg')
        entradas = [x for q in quadros for x in ('-i', q)]
        filtro = ''.join(f'[{j}:v]' for j in range(len(quadros))) + f'hstack=inputs={len(quadros)}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *entradas, '-filter_complex', filtro, '-frames:v', '1',
                        fileira], check=True)
        for q in quadros:
            os.remove(q)
        fileiras.append(fileira)
        linhas.append(f'| {n} | {m["ini"]:.2f}–{m["fim"]:.2f} | {", ".join(m["marcadas"])} | {m["trecho"]} | | |')
    for k in range(0, len(fileiras), 3):
        grupo = fileiras[k:k + 3]
        entradas = [x for g in grupo for x in ('-i', g)]
        if len(grupo) == 1:
            filtro = '[0:v]null'
        else:
            filtro = ''.join(f'[{j}:v]' for j in range(len(grupo))) + f'vstack=inputs={len(grupo)}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *entradas, '-filter_complex', filtro, '-frames:v', '1',
                        os.path.join(a.saida, f'folha-{k // 3:02d}.jpg')], check=True)
    open(os.path.join(a.saida, 'conferencia.md'), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
    print(f'{len(momentos)} momentos de ação ou quantidade ({sum(len(m["indices"]) for m in momentos)} palavras); '
          f'folhas e conferencia.md em {a.saida}')


if __name__ == '__main__':
    principal()
