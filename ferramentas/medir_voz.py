# Uso: python3 -I ferramentas/medir_voz.py AUDIO PALAVRAS.json [--de S] [--ate S] [--janela S]
#                                          [--exemplos N] [--json SAIDA.json]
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
# PALAVRAS.json é a transcrição da ElevenLabs (transcrever.py, com "words") ou o alinhamento da
# narração gerada (with-timestamps, com "characters").
# --janela 120 mede também cada trecho de 2 minutos. --exemplos N lista as N palavras mais
# enfatizadas. Para uma voz com música por baixo, meça a voz separada pelo Demucs (vocals.wav).
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

SR = 16000
PASSO = 160            # 10 ms entre um quadro e o seguinte
PAUSA = 0.25           # a partir daqui, o silêncio entre duas palavras conta como pausa
FIM_DE_FRASE = 0.2     # silêncio que separa duas frases
ENFASE_TOM = 3.0       # semitons acima da mediana da frase
ENFASE_VOLUME = 4.0    # dB acima da mediana da frase
ALONGAMENTO = 1.8      # duração de cada sílaba em relação à mediana
CURTA = 0.08           # palavras mais curtas que isso não contam como ênfase (o tom delas é incerto)
VOGAIS = re.compile(r'[aeiouyáéíóúâêôãõàü]+', re.I)
# palavras de ligação: artigos, preposições e conjunções (ênfase nelas costuma soar estranha)
LIGACAO = set('a o as os um uns uma umas de da do das dos em no na nos nas e ou que pra pro pras pros '
              'para por pelo pela pelos pelas com se mas como ao aos à às num numa'.split())


def silabas(texto):
    return max(1, len(VOGAIS.findall(texto)))


def ler_palavras(arq):
    with open(arq, encoding='utf-8') as f:
        d = json.load(f)
    if 'words' in d:
        return [{'texto': w['text'], 'ini': float(w['start']), 'fim': float(w['end'])}
                for w in d['words'] if w.get('type') == 'word']
    from montagem import palavras_do_alinhamento, sem_marcas
    return [{'texto': p['texto'], 'ini': p['ini'], 'fim': p['fim']}
            for p in palavras_do_alinhamento(sem_marcas(d))]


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


def medir_palavras(pal, f0, db, de):
    topo = np.percentile(db, 98)
    for p in pal:
        a = max(int(round((p['ini'] - de) * 100)), 0)
        b = min(int(round((p['fim'] - de) * 100)) + 1, len(db))
        p['dur'] = p['fim'] - p['ini']
        p['sil'] = silabas(p['texto'])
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


def medidas(pal, f0, db, de, ate):
    """As medidas das palavras que começam entre de e ate (em segundos do áudio)."""
    sel = [p for p in pal if de <= p['ini'] < ate]
    if len(sel) < 5:
        return None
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
    inicio, fim = sel[0]['ini'], sel[-1]['fim']
    span = fim - inicio
    lacunas = [b['ini'] - a['fim'] for a, b in zip(sel, sel[1:])]
    pausas = [g for g in lacunas if g >= PAUSA]
    falando = span - sum(pausas)
    minutos = falando / 60
    # tom de todos os quadros com voz dentro das palavras
    a = max(int(round((inicio - de) * 100)), 0)
    quadros = []
    for p in sel:
        i0 = max(int(round((p['ini'] - de) * 100)), 0)
        i1 = min(int(round((p['fim'] - de) * 100)) + 1, len(f0))
        quadros.append(f0[i0:i1])
    fq = np.concatenate(quadros) if quadros else np.array([])
    fq = fq[~np.isnan(fq)]
    med = float(np.median(fq)) if len(fq) else np.nan
    sq = st(fq, med) if len(fq) else np.array([np.nan])
    pulos = [abs(st(b['f0'], a_['f0'])) for a_, b in zip(sel, sel[1:])
             if not np.isnan(a_['f0']) and not np.isnan(b['f0']) and b['ini'] - a_['fim'] < FIM_DE_FRASE]
    arcos = [g[0]['arco_da_frase'] for g in frases(sel) if not np.isnan(g[0].get('arco_da_frase', np.nan))]
    por_sil = np.array([p['dur'] / p['sil'] for p in sel])
    med_sil = float(np.median(por_sil))
    alongadas = [p for p in sel if p['dur'] / p['sil'] >= ALONGAMENTO * med_sil and p['dur'] >= 0.25]
    longas = [p for p in sel if p['dur'] >= CURTA]
    enf_tom = [p for p in longas if p.get('tom_na_frase', np.nan) >= ENFASE_TOM]
    enf_vol = [p for p in longas if p.get('vol_na_frase', np.nan) >= ENFASE_VOLUME]
    enfase = [p for p in longas if p in enf_tom or p in enf_vol]
    em_ligacao = [p for p in enfase if limpa(p['texto']) in LIGACAO]
    ritmos = [sum(p['sil'] for p in g) / (g[-1]['fim'] - g[0]['ini'])
              for g in frases(sel) if len(g) >= 3 and g[-1]['fim'] > g[0]['ini']]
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

    return {
        'de': round(inicio, 2), 'ate': round(fim, 2), 'palavras': len(sel),
        'palavras_por_minuto': round(len(sel) / (span / 60), 0),
        'silabas_por_segundo': round(sum(p['sil'] for p in sel) / falando, 2),
        'pausas_por_minuto': round(len(pausas) / (span / 60), 1),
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
        'silabas_por_palavra': round(sum(p['sil'] for p in sel) / len(sel), 2),
        'alongamentos_por_minuto': round(len(alongadas) / minutos, 1),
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
    ('silabas_por_segundo', 'sílabas por segundo, sem as pausas'),
    ('pausas_por_minuto', 'pausas (0,25 s ou mais) por minuto'),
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio')
    ap.add_argument('palavras')
    ap.add_argument('--de', type=float, default=0.0)
    ap.add_argument('--ate', type=float, default=None)
    ap.add_argument('--janela', type=float, default=None)
    ap.add_argument('--exemplos', type=int, default=0)
    ap.add_argument('--json', default=None)
    a = ap.parse_args()
    pal = marcar_falas(ler_palavras(a.palavras))
    ate = a.ate if a.ate is not None else pal[-1]['fim'] + 0.5
    pal = [p for p in pal if a.de <= p['ini'] < ate]
    y = ler_audio(a.audio, a.de, ate)
    f0, db = quadros_de_tom_e_volume(y)
    medir_palavras(pal, f0, db, a.de)
    total = medidas(pal, f0, db, a.de, ate)
    saida = {'audio': os.path.basename(a.audio), 'total': {k: v for k, v in total.items() if k != '_sel'}}
    print(f"{os.path.basename(a.audio)}: de {total['de']} a {total['ate']} s, {total['palavras']} palavras")
    for k, nome in NOMES:
        print(f'  {nome:<48} {total[k]}')
    if a.janela:
        saida['janelas'] = []
        t = a.de
        while t < ate:
            m = medidas(pal, f0, db, t, min(t + a.janela, ate))
            if m:
                saida['janelas'].append({k: v for k, v in m.items() if k != '_sel'})
            t += a.janela
        cab = ['de', 'palavras_por_minuto', 'pausas_por_minuto', 'faixa_do_tom_st', 'pulo_entre_palavras_st',
               'arco_da_frase_st', 'faixa_de_volume_db', 'enfases_por_minuto', 'alongamentos_por_minuto',
               'falas_tom_st']
        print('  janelas: ' + ' | '.join(cab))
        for m in saida['janelas']:
            print('   ' + ' | '.join(str(m[k]) for k in cab))
    if a.exemplos:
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


if __name__ == '__main__':
    main()
