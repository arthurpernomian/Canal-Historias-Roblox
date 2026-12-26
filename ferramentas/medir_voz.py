# Uso: python3 -I ferramentas/medir_voz.py AUDIO PALAVRAS.json [--de S] [--ate S] [--janela S]
#                                          [--exemplos N] [--json SAIDA.json] [--idioma pt] [--palavra I]
#
# Mede a expressividade de uma narração, palavra por palavra:
# - ritmo: palavras por minuto e sílabas por segundo (sem contar as pausas);
# - pausas: quantas por minuto (de 0,25 s ou mais), a mediana e a maior;
# - tom: o mediano (Hz), a faixa (do 5º ao 95º percentil, em semitons), quanto ele pula de uma
#   palavra para a seguinte e a subida e descida média dentro de cada frase (semitons);
# - ênfases: palavras com o tom 3 semitons acima da mediana da frase ou o volume 4 dB acima,
#   por minuto, e quantas caem em palavras de ligação (artigo, preposição, conjunção);
# - alongamentos: palavras esticadas (cada sílaba com 1,8 vez a duração mediana), por minuto;
# - variação do ritmo: quanto a velocidade muda de uma frase para a outra (%);
# - volume: a faixa entre as palavras fracas e as fortes (do 10º ao 90º percentil, em dB);
# - final das frases: quanto a última palavra fica acima ou abaixo da frase (semitons; negativo
#   é frase que cai no fim, como quem afirma) e quantas frases sobem no fim;
# - falas: o tom e o volume das falas entre aspas, comparados com os da narração, e o quanto a
#   voz muda em cada fala (a troca de voz dos personagens), em semitons;
# - períodos: quanto as 2 primeiras palavras de cada período sobem o tom e o volume em relação
#   ao período, o salto do tom desde o fim do período anterior, como o período termina (o tom
#   da última palavra) e a pausa entre os períodos.
# PALAVRAS.json: qualquer formato de fala do projeto (R19, lido pelo biblia_comum.carregar_fala):
# narração {"palavras"}, transcrever_local {"segmentos"}, comum {"fala"}, ElevenLabs {"words"};
# e ainda o alinhamento da narração gerada (with-timestamps, com "characters").
# --janela 120 mede também cada trecho de 2 minutos. --exemplos N lista as N palavras mais
# enfatizadas. Para uma voz com música por baixo, meça a voz separada pelo Demucs (vocals.wav).
#
# Correções da revisão de 26/12/2026 (docs/recebidos/revisao-identidades-2026-12-26/):
# - R19: a fala entra pelo formato único (biblia_comum.carregar_fala); fala vazia é aceita (volta sem dado);
#   --palavra I mostra a palavra I e recusa índice que não existe (antes um índice fora virava "fim + 0,3 s").
# - R20: as curvas por janela leem o tom com a MESMA origem do sinal (antes a 2ª janela relia a 1ª:
#   2 s a 200 Hz + 2 s a 400 Hz davam 200 e 200); janela com menos de 5 palavras volta "sem dado" (antes
#   quatro palavras davam erro em None.items).
# - R22: sílabas pelo biblia_comum.silabas, com o idioma registrado; a medida é APROXIMADA e só se compara
#   português com português (outro idioma sem regra fica sem sílabas). Ficam separados: articulação
#   (sílabas por segundo falando, sem as pausas) e sílabas sobre a duração total da janela.
# - R23: ocupação pela união dos intervalos (nunca passa de 100%), sobreposição guardada, pausa do começo e
#   da cauda contadas à parte; pausa IGUAL ao limite conta como pausa (>=, com folga de 1e-6 s para o
#   arredondamento dos tempos).
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import biblia_comum  # noqa: E402

SR = 16000
PASSO = 160            # 10 ms entre um quadro e o seguinte
PAUSA = 0.25           # a partir daqui (inclusive), o silêncio entre duas palavras conta como pausa
FOLGA = 1e-6           # R23: 1,4 − 1,0 dá 0,3999999 no computador; a folga faz a igualdade contar
FIM_DE_FRASE = 0.2     # silêncio que separa duas frases
ENFASE_TOM = 3.0       # semitons acima da mediana da frase
ENFASE_VOLUME = 4.0    # dB acima da mediana da frase
ALONGAMENTO = 1.8      # duração de cada sílaba em relação à mediana
CURTA = 0.08           # palavras mais curtas que isso não contam como ênfase (o tom delas é incerto)
MIN_PALAVRAS = 5       # R20: com menos que isso a janela volta sem dado
VOGAIS = re.compile(r'[aeiouyáéíóúâêôãõàü]+', re.I)
# palavras de ligação: artigos, preposições e conjunções (ênfase nelas costuma soar estranha)
LIGACAO = set('a o as os um uns uma umas de da do das dos em no na nos nas e ou que pra pro pras pros '
              'para por pelo pela pelos pelas com se mas como ao aos à às num numa'.split())


def silabas(texto):
    """Contador ANTIGO (grupos de vogais). Fica só porque guia_narracao.py e montar_teste.py o importam e a
    receita aprovada da voz foi calibrada com ele. As medidas deste programa usam silabas_medida (R22)."""
    return max(1, len(VOGAIS.findall(texto)))


def silabas_medida(texto, idioma='pt'):
    """R22: sílabas pelo biblia_comum (hiato, algarismos por extenso). None = idioma sem regra calibrada."""
    return biblia_comum.silabas(texto, idioma)


def ler_palavras(arq, com_idioma=False):
    """R19: lê qualquer formato de fala pelo biblia_comum. Devolve [{'id', 'texto', 'ini', 'fim', 'falante'}]
    (e o idioma do arquivo, se houver, com com_idioma=True)."""
    with open(arq, encoding='utf-8') as f:
        d = json.load(f)
    idioma = d.get('idioma') if isinstance(d, dict) else None
    if isinstance(d, dict) and 'characters' in d and not any(k in d for k in ('fala', 'palavras', 'segmentos', 'words')):
        from montagem import palavras_do_alinhamento, sem_marcas
        d = {'fala': [{'ini': p['ini'], 'fim': p['fim'], 'palavra': p['texto']}
                      for p in palavras_do_alinhamento(sem_marcas(d))]}
    fala = biblia_comum.carregar_fala(d)
    pal = [{'id': p['id'], 'texto': p['palavra'], 'ini': p['ini'], 'fim': p['fim'], 'falante': p['falante']}
           for p in fala]
    return (pal, idioma) if com_idioma else pal


def marcar_falas(pal):
    """Marca as palavras que estão entre aspas (as falas dos personagens)."""
    dentro = False
    for p in pal:
        fala = dentro
        for ch in p['texto']:
            if ch == '“' or (ch == '"' and not dentro):
                dentro, fala = True, True
            elif ch == '”' or (ch == '"' and dentro):
                dentro = False
        p['fala'] = fala
    return pal


def ler_audio(arq, de, ate):
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{de:.3f}']
    if ate is not None:
        cmd += ['-t', f'{ate - de:.3f}']
    cmd += ['-i', arq, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    bruto = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(bruto, np.float32).astype(np.float64)


def quadros_de_tom_e_volume(y):
    import librosa
    f0, voz, _ = librosa.pyin(y, fmin=65, fmax=700, sr=SR, frame_length=1024, hop_length=PASSO)
    rms = librosa.feature.rms(y=y, frame_length=480, hop_length=PASSO)[0]
    n = min(len(f0), len(rms))
    db = 20 * np.log10(rms[:n] + 1e-9)
    f0 = np.where(voz[:n], f0[:n], np.nan)
    return f0, db


def medir_palavras(pal, f0, db, de, idioma='pt'):
    """Tom e volume de cada palavra. `de` é a ORIGEM do sinal (o segundo do áudio em que f0[0] está)."""
    topo = np.percentile(db, 98) if len(db) else 0.0
    for p in pal:
        a = max(int(round((p['ini'] - de) * 100)), 0)
        b = min(int(round((p['fim'] - de) * 100)) + 1, len(db))
        p['dur'] = p['fim'] - p['ini']
        p['sil'] = silabas_medida(p['texto'], idioma)
        if b <= a:
            p['f0'], p['db'] = np.nan, np.nan
            continue
        fr, vol = f0[a:b], db[a:b]
        ok = ~np.isnan(fr) & (vol > topo - 35)
        p['f0'] = float(np.median(fr[ok])) if ok.sum() >= 5 else np.nan
        p['db'] = float(vol.max() - topo)
    return pal


def frases(pal):
    grupos, atual = [], []
    for i, p in enumerate(pal):
        atual.append(p)
        prox = pal[i + 1] if i + 1 < len(pal) else None
        if prox is None or prox['ini'] - p['fim'] >= FIM_DE_FRASE or p['texto'].rstrip('"”').endswith(
                ('.', '!', '?', ':', '…')):
            grupos.append(atual)
            atual = []
    return grupos


def periodos(pal):
    """Os períodos (da maiúscula até o ponto). Um período termina numa palavra com '.', '!' ou
    '?' no fim, ou com reticências seguidas de palavra com maiúscula ("Verde... lento" não
    termina). As aspas não contam."""
    grupos, atual = [], []
    for i, p in enumerate(pal):
        atual.append(p)
        prox = pal[i + 1] if i + 1 < len(pal) else None
        t = p['texto'].rstrip('"”’»)')
        fim = t.endswith(('.', '!', '?', '…'))
        if fim and t.endswith(('...', '…')) and prox is not None:
            fim = prox['texto'].lstrip('"“‘«(')[:1].isupper()
        if prox is None or fim:
            grupos.append(atual)
            atual = []
    return grupos


def medir_periodos(sel):
    """Como a voz começa e termina cada período: o tom das 2 primeiras palavras (a mais alta
    delas) em relação ao tom mediano do período, em semitons; quantos começos sobem 3 semitons
    ou mais; o salto do tom do fim do período anterior para esse começo; o volume do começo em
    relação ao período; o tom da última palavra em relação ao período; e a pausa entre um
    período e o seguinte (s). Só contam os períodos com 4 palavras ou mais, com o tom medido em
    pelo menos 3."""
    comecos, saltos, volumes, pausas, finais = [], [], [], [], []
    grupos = periodos(sel)
    for k, g in enumerate(grupos):
        if k > 0:
            pausas.append(g[0]['ini'] - grupos[k - 1][-1]['fim'])
        com_tom = [p for p in g if not np.isnan(p['f0'])]
        inicio = [p for p in g[:2] if not np.isnan(p['f0']) and p['dur'] >= CURTA]
        if len(g) < 4 or len(com_tom) < 3 or not inicio:
            continue
        ref = float(np.median([p['f0'] for p in com_tom]))
        alto = max(p['f0'] for p in inicio)
        comecos.append(st(alto, ref))
        finais.append(st(com_tom[-1]['f0'], ref))
        vols = [p['db'] for p in g if not np.isnan(p['db'])]
        vol_ini = [p['db'] for p in g[:2] if not np.isnan(p['db'])]
        if vols and vol_ini:
            volumes.append(max(vol_ini) - float(np.median(vols)))
        antes = [p for p in grupos[k - 1] if not np.isnan(p['f0'])] if k > 0 else []
        if antes:
            saltos.append(st(alto, antes[-1]['f0']))
    return {'periodos': len(grupos), 'comecos': comecos, 'saltos': saltos, 'volumes': volumes,
            'pausas': pausas, 'finais': finais}


def trechos_de_fala(sel):
    """As falas entre aspas, cada uma como uma lista de palavras seguidas."""
    grupos, atual = [], []
    for p in sel:
        if p['fala']:
            atual.append(p)
            if p['texto'].rstrip('.,!?;:…').endswith(('"', '”')):
                grupos.append(atual)
                atual = []
        elif atual:
            grupos.append(atual)
            atual = []
    if atual:
        grupos.append(atual)
    return grupos


def limpa(texto):
    return re.sub(r'[^\wáéíóúâêôãõàüç-]', '', texto.lower())


def st(f, ref):
    return 12 * np.log2(f / ref)


def ocupacao_e_pausas(sel, de, fim_janela, limiar=PAUSA):
    """R23: ocupação da janela [de, fim_janela) pela UNIÃO dos intervalos das palavras, a sobreposição (s),
    as pausas entre palavras (>= limiar, a igualdade conta) e as pausas do começo e da cauda, à parte."""
    dur = fim_janela - de
    inter = [(max(p['ini'], de), min(p['fim'], fim_janela)) for p in sel]
    ocup, sobre = biblia_comum.ocupacao(inter, dur)
    uni = biblia_comum.uniao_intervalos(inter)
    lacunas = [b[0] - a[1] for a, b in zip(uni, uni[1:])]
    return {
        'ocupacao': ocup, 'sobreposicao_s': sobre,
        'pausas': [g for g in lacunas if g >= limiar - FOLGA],
        'pausa_inicio_s': (uni[0][0] - de) if uni else dur,
        'pausa_cauda_s': (fim_janela - uni[-1][1]) if uni else dur,
        'falando_s': sum(b - a for a, b in uni),
    }


def sem_dado(de, ate, sel, motivo):
    """R20: janela curta demais volta com o motivo, em vez de None (que quebrava o main)."""
    return {'de': round(de, 2), 'ate': round(ate, 2), 'palavras': len(sel), 'sem_dado': motivo, '_sel': sel}


def medidas(pal, f0, db, de, ate, origem=None, idioma='pt', duracao=None):
    """As medidas das palavras que começam em [de, ate) (em segundos do áudio).

    R20 (revisão 26/12/2026): `origem` é o segundo do áudio em que f0[0] e db[0] estão (o --de do programa).
    Antes as janelas usavam o próprio início como origem e reliam o começo do sinal. Sem origem, vale `de`.
    `duracao`: a duração da janela para as medidas sobre o tempo total (padrão ate − de).
    """
    if origem is None:
        origem = de
    sel = [p for p in pal if biblia_comum.dentro(p['ini'], de, ate)]
    if len(sel) < MIN_PALAVRAS:
        return sem_dado(de, ate, sel, f'menos de {MIN_PALAVRAS} palavras na janela')
    fim_janela = de + (duracao if duracao is not None else ate - de)
    for g in frases(sel):
        tons = [p['f0'] for p in g if not np.isnan(p['f0'])]
        vols = [p['db'] for p in g if not np.isnan(p['db'])]
        mt = np.median(tons) if tons else np.nan
        mv = np.median(vols) if vols else np.nan
        for p in g:
            p['tom_na_frase'] = st(p['f0'], mt) if tons and not np.isnan(p['f0']) else np.nan
            p['vol_na_frase'] = p['db'] - mv if vols and not np.isnan(p['db']) else np.nan
        tons_st = [st(t, mt) for t in tons]
        for p in g:
            p['arco_da_frase'] = (max(tons_st) - min(tons_st)) if len(tons_st) >= 3 else np.nan
    inicio, fim = sel[0]['ini'], max(p['fim'] for p in sel)
    span = fim - inicio
    op = ocupacao_e_pausas(sel, de, fim_janela)   # R23: pausas pela união, igualdade conta
    pausas = op['pausas']
    falando = span - sum(pausas)
    if falando <= 0:
        return sem_dado(de, ate, sel, 'as palavras da janela não têm duração')
    minutos = falando / 60
    # tom de todos os quadros com voz dentro das palavras (R20: índice pela origem do sinal, não pela janela)
    quadros = []
    for p in sel:
        i0 = max(int(round((p['ini'] - origem) * 100)), 0)
        i1 = min(int(round((p['fim'] - origem) * 100)) + 1, len(f0))
        if i1 > i0:
            quadros.append(f0[i0:i1])
    fq = np.concatenate(quadros) if quadros else np.array([])
    fq = fq[~np.isnan(fq)]
    med = float(np.median(fq)) if len(fq) else np.nan
    sq = st(fq, med) if len(fq) else np.array([np.nan])
    pulos = [abs(st(b['f0'], a_['f0'])) for a_, b in zip(sel, sel[1:])
             if not np.isnan(a_['f0']) and not np.isnan(b['f0']) and b['ini'] - a_['fim'] < FIM_DE_FRASE]
    arcos = [g[0]['arco_da_frase'] for g in frases(sel) if not np.isnan(g[0].get('arco_da_frase', np.nan))]
    # R22: sem regra de sílabas para o idioma, as medidas de sílaba ficam vazias (não se inventa número)
    tem_sil = all(p.get('sil') is not None for p in sel)
    if tem_sil:
        n_sil = sum(p['sil'] for p in sel)
        por_sil = np.array([p['dur'] / max(p['sil'], 1) for p in sel])
        med_sil = float(np.median(por_sil))
        alongadas = [p for p in sel if p['dur'] / max(p['sil'], 1) >= ALONGAMENTO * med_sil and p['dur'] >= 0.25]
    else:
        n_sil, alongadas = None, []
    longas = [p for p in sel if p['dur'] >= CURTA]
    enf_tom = [p for p in longas if p.get('tom_na_frase', np.nan) >= ENFASE_TOM]
    enf_vol = [p for p in longas if p.get('vol_na_frase', np.nan) >= ENFASE_VOLUME]
    enfase = [p for p in longas if p in enf_tom or p in enf_vol]
    em_ligacao = [p for p in enfase if limpa(p['texto']) in LIGACAO]
    ritmos = [sum(p['sil'] for p in g) / (g[-1]['fim'] - g[0]['ini'])
              for g in frases(sel) if tem_sil and len(g) >= 3 and g[-1]['fim'] > g[0]['ini']]
    vols = np.array([p['db'] for p in sel if not np.isnan(p['db'])])
    falas = [p for p in sel if p['fala']]
    narr = [p for p in sel if not p['fala']]

    def tom_med(ps):
        t = [p['f0'] for p in ps if not np.isnan(p['f0'])]
        return float(np.median(t)) if len(t) >= 3 else np.nan

    def vol_med(ps):
        v = [p['db'] for p in ps if not np.isnan(p['db'])]
        return float(np.median(v)) if len(v) >= 3 else np.nan

    tf, tn = tom_med(falas), tom_med(narr)
    finais = []
    for g in frases(sel):
        com_tom = [p for p in g if not np.isnan(p.get('tom_na_frase', np.nan))]
        if len(com_tom) >= 3:
            finais.append(com_tom[-1]['tom_na_frase'])
    trocas = []
    for k, trecho in enumerate(trechos_de_fala(sel)):
        tf_k = tom_med(trecho) if len(trecho) >= 3 else (
            float(np.median([p['f0'] for p in trecho if not np.isnan(p['f0'])]))
            if any(not np.isnan(p['f0']) for p in trecho) else np.nan)
        perto = [p for p in narr if abs(p['ini'] - trecho[0]['ini']) <= 10]
        tn_k = tom_med(perto)
        if not np.isnan(tf_k) and not np.isnan(tn_k):
            trocas.append(abs(st(tf_k, tn_k)))
    cp = medir_periodos(sel)

    def mediana(v, casas=1):
        return round(float(np.median(v)), casas) if v else np.nan

    dur_janela = fim_janela - de
    articulacao = round(n_sil / falando, 2) if tem_sil and falando > 0 else None
    return {
        'de': round(inicio, 2), 'ate': round(fim, 2), 'palavras': len(sel),
        'janela_de': round(de, 3), 'janela_ate': round(fim_janela, 3),
        'idioma': idioma,
        'silabas_aproximadas': True,   # R22: contador por regras; não comparar idiomas sem calibrar
        'silabas_motivo': None if tem_sil else f'sem regra de sílabas calibrada para o idioma {idioma!r}',
        'palavras_por_minuto': round(len(sel) / (span / 60), 0) if span > 0 else None,
        # R22: articulação = sílabas por segundo FALANDO (sem as pausas >= 0,25 s); o nome antigo fica igual a ela
        'articulacao_silabas_por_segundo': articulacao,
        'silabas_por_segundo': articulacao,
        # R22: sílabas sobre a duração TOTAL da janela (com pausas, começo e cauda)
        'silabas_por_segundo_no_total': round(n_sil / dur_janela, 2) if tem_sil and dur_janela > 0 else None,
        # R23: união dos intervalos, sobreposição e pausas de começo e cauda à parte
        'ocupacao_pct': round(100 * op['ocupacao'], 1) if op['ocupacao'] is not None else None,
        'sobreposicao_s': round(op['sobreposicao_s'], 3) if op['sobreposicao_s'] is not None else None,
        'pausa_inicio_s': round(op['pausa_inicio_s'], 3),
        'pausa_cauda_s': round(op['pausa_cauda_s'], 3),
        'pausa_limite_s': PAUSA,
        'pausa_limite_inclui_igual': True,
        'pausas_por_minuto': round(len(pausas) / (span / 60), 1) if span > 0 else None,
        'pausa_mediana_s': round(float(np.median(pausas)), 2) if pausas else 0.0,
        'pausa_maior_s': round(max(pausas), 2) if pausas else 0.0,
        'tom_mediano_hz': round(med, 0),
        'faixa_do_tom_st': round(float(np.percentile(sq, 95) - np.percentile(sq, 5)), 1),
        'desvio_do_tom_st': round(float(np.std(sq)), 1),
        'pulo_entre_palavras_st': round(float(np.mean(pulos)), 1) if pulos else np.nan,
        'arco_da_frase_st': round(float(np.mean(arcos)), 1) if arcos else np.nan,
        'faixa_de_volume_db': round(float(np.percentile(vols, 90) - np.percentile(vols, 10)), 1),
        'enfases_por_minuto': round(len(enfase) / minutos, 1),
        'enfases_de_tom_por_minuto': round(len(enf_tom) / minutos, 1),
        'enfases_de_volume_por_minuto': round(len(enf_vol) / minutos, 1),
        'enfases_em_ligacao_pct': round(100 * len(em_ligacao) / len(enfase), 0) if enfase else np.nan,
        'variacao_do_ritmo_pct': round(100 * float(np.std(ritmos) / np.mean(ritmos)), 0) if len(ritmos) >= 3 else np.nan,
        'silabas_por_palavra': round(n_sil / len(sel), 2) if tem_sil else None,
        'alongamentos_por_minuto': round(len(alongadas) / minutos, 1) if tem_sil else None,
        'final_da_frase_st': round(float(np.median(finais)), 1) if finais else np.nan,
        'frases_que_sobem_no_fim_pct': round(100 * np.mean(np.array(finais) >= 2), 0) if finais else np.nan,
        'falas_pct_das_palavras': round(100 * len(falas) / len(sel), 0),
        'troca_de_voz_nas_falas_st': round(float(np.mean(trocas)), 1) if trocas else np.nan,
        'falas_com_voz_trocada_pct': round(100 * np.mean(np.array(trocas) >= 3), 0) if trocas else np.nan,
        'falas_tom_st': round(float(st(tf, tn)), 1) if not np.isnan(tf) and not np.isnan(tn) else np.nan,
        'falas_volume_db': (round(vol_med(falas) - vol_med(narr), 1)
                            if not np.isnan(vol_med(falas)) and not np.isnan(vol_med(narr)) else np.nan),
        'periodos': cp['periodos'],
        'comeco_do_periodo_st': mediana(cp['comecos']),
        'comecos_que_sobem_pct': (round(100 * np.mean(np.array(cp['comecos']) >= ENFASE_TOM), 0)
                                  if cp['comecos'] else np.nan),
        'salto_ao_comecar_st': mediana(cp['saltos']),
        'volume_do_comeco_db': mediana(cp['volumes']),
        'fim_do_periodo_st': mediana(cp['finais']),
        'periodos_que_sobem_no_fim_pct': (round(100 * np.mean(np.array(cp['finais']) >= 2), 0)
                                          if cp['finais'] else np.nan),
        'pausa_entre_periodos_s': mediana(cp['pausas'], 2),
        '_sel': sel,
    }


NOMES = [
    ('palavras_por_minuto', 'palavras por minuto'),
    ('articulacao_silabas_por_segundo', 'articulação: sílabas por segundo, sem as pausas (aproximado)'),
    ('silabas_por_segundo_no_total', 'sílabas por segundo sobre a duração total (aproximado)'),
    ('ocupacao_pct', 'ocupação da janela pela fala, união (%)'),
    ('sobreposicao_s', 'sobreposição entre palavras (s)'),
    ('pausa_inicio_s', 'pausa do começo, à parte (s)'),
    ('pausa_cauda_s', 'pausa da cauda, à parte (s)'),
    ('pausas_por_minuto', 'pausas (0,25 s ou mais, igual conta) por minuto'),
    ('pausa_mediana_s', 'pausa mediana (s)'),
    ('pausa_maior_s', 'maior pausa (s)'),
    ('tom_mediano_hz', 'tom mediano (Hz)'),
    ('faixa_do_tom_st', 'faixa do tom (semitons)'),
    ('desvio_do_tom_st', 'desvio do tom (semitons)'),
    ('pulo_entre_palavras_st', 'pulo de tom entre palavras (semitons)'),
    ('arco_da_frase_st', 'sobe e desce dentro da frase (semitons)'),
    ('faixa_de_volume_db', 'faixa de volume entre palavras (dB)'),
    ('enfases_por_minuto', 'ênfases por minuto'),
    ('enfases_de_tom_por_minuto', '  de tom (3 semitons acima da frase)'),
    ('enfases_de_volume_por_minuto', '  de volume (4 dB acima da frase)'),
    ('enfases_em_ligacao_pct', '  em palavras de ligação (%)'),
    ('alongamentos_por_minuto', 'palavras esticadas por minuto'),
    ('variacao_do_ritmo_pct', 'variação do ritmo entre frases (%)'),
    ('silabas_por_palavra', 'sílabas por palavra (do texto)'),
    ('final_da_frase_st', 'final da frase em relação a ela (semitons)'),
    ('frases_que_sobem_no_fim_pct', 'frases que sobem no fim (%)'),
    ('falas_pct_das_palavras', 'falas entre aspas (% das palavras)'),
    ('troca_de_voz_nas_falas_st', 'troca de voz em cada fala (semitons)'),
    ('falas_com_voz_trocada_pct', 'falas com a voz trocada, 3 semitons ou mais (%)'),
    ('falas_tom_st', 'tom das falas em relação à narração (semitons)'),
    ('falas_volume_db', 'volume das falas em relação à narração (dB)'),
    ('periodos', 'períodos (da maiúscula até o ponto)'),
    ('comeco_do_periodo_st', 'começo do período: tom acima do período (semitons)'),
    ('comecos_que_sobem_pct', 'começos 3 semitons ou mais acima do período (%)'),
    ('salto_ao_comecar_st', 'salto do tom do fim do anterior ao começo (semitons)'),
    ('volume_do_comeco_db', 'começo do período: volume acima do período (dB)'),
    ('fim_do_periodo_st', 'fim do período: tom em relação ao período (semitons)'),
    ('periodos_que_sobem_no_fim_pct', 'períodos que sobem no fim (%)'),
    ('pausa_entre_periodos_s', 'pausa mediana entre períodos (s)'),
]


def limpar(m):
    return {k: v for k, v in m.items() if k != '_sel'}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('audio')
    ap.add_argument('palavras')
    ap.add_argument('--de', type=float, default=0.0)
    ap.add_argument('--ate', type=float, default=None)
    ap.add_argument('--janela', type=float, default=None)
    ap.add_argument('--exemplos', type=int, default=0)
    ap.add_argument('--json', default=None)
    ap.add_argument('--idioma', default=None,
                    help='idioma da fala para contar sílabas (R22); padrão: o do arquivo de fala, senão pt')
    ap.add_argument('--palavra', type=int, default=None,
                    help='mostra a palavra de índice I (base 0); índice inexistente para com erro (R19)')
    a = ap.parse_args(argv)
    pal, idioma_arq = ler_palavras(a.palavras, com_idioma=True)
    idioma = a.idioma or idioma_arq or 'pt'
    pal = marcar_falas(pal)
    if a.palavra is not None:
        p = biblia_comum.palavra_por_indice(pal, a.palavra)   # R19: recusa índice fora da fala
        print(f"palavra {a.palavra}: {p['texto']!r} de {p['ini']:.3f} a {p['fim']:.3f} s")
    y = ler_audio(a.audio, a.de, a.ate)
    fim_audio = a.de + len(y) / SR
    # R19: fala vazia é aceita (sem dado); sem --ate, a janela vai até o fim do áudio ou da última palavra + 0,5 s
    ate = a.ate if a.ate is not None else (pal[-1]['fim'] + 0.5 if pal else fim_audio)
    pal = [p for p in pal if biblia_comum.dentro(p['ini'], a.de, ate)]
    if len(y) > 2048:
        f0, db = quadros_de_tom_e_volume(y)
    else:
        f0, db = np.array([]), np.array([])
    medir_palavras(pal, f0, db, a.de, idioma)
    dur_total = min(ate, fim_audio) - a.de
    total = medidas(pal, f0, db, a.de, ate, origem=a.de, idioma=idioma, duracao=dur_total)
    saida = {'audio': os.path.basename(a.audio), 'idioma': idioma, 'versao_comum': biblia_comum.VERSAO,
             'total': limpar(total)}
    print(f"{os.path.basename(a.audio)}: de {total['de']} a {total['ate']} s, {total['palavras']} palavras")
    if 'sem_dado' in total:
        print(f"  sem dado: {total['sem_dado']}")
    else:
        for k, nome in NOMES:
            print(f'  {nome:<48} {total[k]}')
    if a.janela:
        saida['janelas'] = []
        t = a.de
        while t < ate:
            fim_j = min(t + a.janela, ate)
            # R20: a origem do sinal é sempre a.de (onde f0[0] está), qualquer que seja a janela
            m = medidas(pal, f0, db, t, fim_j, origem=a.de, idioma=idioma,
                        duracao=max(0.0, min(fim_j, fim_audio) - t))
            saida['janelas'].append(limpar(m))
            t += a.janela
        cab = ['de', 'palavras_por_minuto', 'tom_mediano_hz', 'pausas_por_minuto', 'faixa_do_tom_st',
               'pulo_entre_palavras_st', 'arco_da_frase_st', 'faixa_de_volume_db', 'enfases_por_minuto',
               'alongamentos_por_minuto', 'falas_tom_st']
        print('  janelas: ' + ' | '.join(cab))
        for m in saida['janelas']:
            if 'sem_dado' in m:
                print(f"   {m['de']} | sem dado: {m['sem_dado']}")
            else:
                print('   ' + ' | '.join(str(m.get(k)) for k in cab))
    if a.exemplos and 'sem_dado' not in total:
        sel = total['_sel']
        sel = [p for p in sel if p['dur'] >= CURTA]
        nota = sorted(sel, key=lambda p: -(np.nan_to_num(p.get('tom_na_frase', 0)) / ENFASE_TOM
                                           + np.nan_to_num(p.get('vol_na_frase', 0)) / ENFASE_VOLUME))
        print('  palavras mais enfatizadas (tempo, tom e volume em relação à frase, duração):')
        for p in nota[:a.exemplos]:
            print(f"   {p['ini']:7.2f} {p['texto']:<16} {p.get('tom_na_frase', np.nan):+5.1f} st "
                  f"{p.get('vol_na_frase', np.nan):+5.1f} dB {p['dur']:.2f} s")
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump(saida, f, ensure_ascii=False, indent=1, default=float)
    return saida


if __name__ == '__main__':
    main()
