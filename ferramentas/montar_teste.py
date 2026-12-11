# Uso: python3 -I ferramentas/montar_teste.py PASTA [--json NOME] [--pecas PASTA_DAS_PECAS] [--previa]
#
# Monta um vídeo de teste (B') de um trecho do roteiro, seguindo PASTA/montagem.json (ou
# PASTA/NOME, com --json, para guardar duas versões na mesma pasta):
# - narração da ElevenLabs com tempos por palavra (gerada com ferramentas/narrar.py); as
#   pausas são encurtadas e o ritmo vai para as sílabas por segundo pedidas (ou para as
#   palavras por minuto); as pausas de suspense entram no ponto mais quieto, sem estalo;
#   compressor opcional, para o volume da voz ficar parelho como nos vídeos de referência;
#   trechos da gravação zerados ("silenciar" no "narracao"), para tirar um som fora do texto;
# - um corte por linha do roteiro, com o cenário, as peças do Kromo e as inserções, ou dois,
#   na linha que tem "divide" (o segundo corte entra numa palavra da linha);
# - legenda de uma palavra por vez, com as palavras-chave em vermelho; na do vídeo modelo,
#   em minúsculas, como a do Custki ("legenda": "fonte", "caixa", "tamanho", "borda",
#   "linha_de_base"; veja faixas_da_legenda);
# - música por baixo da voz, com as paradas da coluna Som ("música para N s": a música
#   some do fim da linha até N s depois); com várias músicas ("musicas" no json), a coluna
#   Som troca de música ("música: cidade"); os efeitos da coluna Som que têm som pronto (no
#   começo do plano, ou numa palavra da linha: "efeitos_em": {"trovão": "perigoso"} no plano;
#   com {"trovão": {"quando": "do ano", "no_fim": true}}, na pausa depois da palavra);
# - um trecho que pega mais de um bloco do roteiro ("trechos": [{"bloco": ..., "linhas": N}, ...]),
#   com uma gravação por bloco ("audio" e "alinhamento" do "narracao" em listas, emendadas com
#   "entre_gravacoes" s de silêncio entre elas);
# - fala de megafone ou de alto-falante só no trecho entre aspas das linhas pedidas;
# - camadas que aparecem numa palavra da narração ("quando"; com "no_fim": true, quando a palavra
#   termina; vale também para as ações das peças), relógio que anda, número no
#   telão, X vermelho, carimbo, Kromo zumbi, lembrança, rebobinar e o clarão do relâmpago
#   ("clarao");
# - movimento das peças com curvas de animação (movimento.py): chaves, entrada, pulo, susto,
#   andar, virar, sair, respirar, balançar de zumbi, pulinhos na fala e troca de expressão no
#   meio do plano; desfoque de movimento nas peças rápidas; zoom e pan da câmera com curva;
# - câmera da receita medida ("camera" no json): soco no corte e deriva lenta de zoom e pan;
#   com "profundidade" (1,5 = 50% a mais), os personagens recortados andam mais que o
#   cenário, como numa câmera de verdade (cada plano pode ter a sua; 1 desliga);
# - cores do cenário mais vivas ("cor": {"saturacao": 1.6}; cada plano pode ter a sua);
# - peças de outros personagens: "folhas" no json, com as pastas das folhas 2x2 com fundo
#   transparente (os nomes das peças estão no FOLHAS do avatar_pecas.py);
# - volume final de -14 LUFS.
# Com "base": "cerebro/modelo/montagem-base.json" no json, a receita do canal (câmera, cor,
# legenda, tratamento da voz, música) vem de lá, e o json do vídeo só escreve o que é dele.
# No fim, grava VIDEO-medidas.json (cortes, plano mediano, música, volume, palavras por minuto),
# que o ferramentas/conferir_padrao.py compara com os alvos do canal.
# --previa salva só um quadro do meio de cada plano em PASTA/previa/, para conferir rápido.
# Sem --pecas, as peças do Kromo são geradas com ferramentas/avatar_pecas.py.
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from scipy import signal

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from montagem import (envelope_da_musica, faixas_de_musica, hora_no_instante,  # noqa: E402
                      janela_do_zoom, janelas_da_legenda, juntar_com_base, mapear, marcar_chaves,
                      palavras_do_alinhamento, palavras_entre_aspas, planos,
                      primeira_palavra_com, primeira_palavra_das_linhas, sem_marcas, silencios,
                      tempo_rebobinado, texto_na_tela, trechos_mantidos)
from movimento import (CURVAS, batidas_da_fala, bezier, camera_de_perto, camera_no_instante,  # noqa: E402
                       distancia_entre_poses, pecas_no_instante, pose, tem_movimento)
from roteiro_medir import ler_linhas  # noqa: E402
from medir_voz import silabas  # noqa: E402

W, H, QPS, SR = 1920, 1080, 30, 48000
PROPORCAO = None  # None: o recorte tem a proporção da imagem (16:9); nos Shorts, 9/16
TELA = (2304, 1296)  # cada plano é montado 20% maior que o vídeo, para o zoom não perder nitidez
TELA_EM_PE = (1296, 2304)  # nos Shorts com imagens em pé: 20% maior que 1080 x 1920
FONTE = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
# As fontes que a legenda pode usar ("fonte" na parte "legenda" do montagem.json). A Montserrat
# Black (licença SIL OFL, em ferramentas/fontes/) é a do vídeo modelo: redonda e larga, como a
# do Custki.
FONTES = {'Inter Black': FONTE,
          'Montserrat Black': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes',
                                           'Montserrat-Black.ttf')}  # o AQUI ainda não existe
VERMELHO = (235, 35, 40)
# Desfoque de movimento: quanto do tempo de um quadro o "obturador" fica aberto (0 desliga).
# 0,32 é o valor que o tutorial usou (Blender, EEVEE). Cada peça pode mudar com "obturador".
OBTURADOR = 0.32
# Silêncio entre duas palavras que conta como pausa ao medir o ritmo em sílabas por segundo
# (o mesmo do medir_voz.py).
PAUSA_QUE_CONTA = 0.25


# ---------- som ----------

def ler_audio(arq, canais=1):
    bruto = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-f', 'f32le', '-ac', str(canais),
                            '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(bruto, np.float32).astype(np.float64)
    return y if canais == 1 else y.reshape(-1, canais)


def juntar(y, trechos, fade=0.005):
    nf, partes = int(fade * SR), []
    for a, b in trechos:
        p = y[int(round(a * SR)):int(round(b * SR))].copy()
        if len(p) > 2 * nf:
            p[:nf] *= np.linspace(0, 1, nf)
            p[-nf:] *= np.linspace(1, 0, nf)
        partes.append(p)
    return np.concatenate(partes)


def mudar_ritmo(y, fator, tmp):
    if abs(fator - 1) < 0.005:
        return y
    a, b = os.path.join(tmp, 'ritmo-a.wav'), os.path.join(tmp, 'ritmo-b.wav')
    sf.write(a, y, SR, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f'rubberband=tempo={fator:.4f}', b],
                   check=True)
    return sf.read(b)[0]


def ponto_mais_quieto(y, a, b, janela=0.01):
    """A amostra mais quieta entre os instantes a e b (em segundos): onde cortar a voz."""
    i0, i1, n = max(int(a * SR), 0), min(int(b * SR), len(y)), int(janela * SR)
    if i1 - i0 <= n:
        return (i0 + i1) // 2
    energia = np.convolve(y[i0:i1] ** 2, np.ones(n), 'valid')
    return i0 + int(np.argmin(energia)) + n // 2


def abrir_pausa(y, k, duracao, fade=0.02):
    """Põe `duracao` segundos de silêncio na amostra k, com a voz sumindo e voltando em `fade`
    segundos dos dois lados (sem estalo)."""
    nf = int(fade * SR)
    antes, depois = y[:k].copy(), y[k:].copy()
    if len(antes) > nf:
        antes[-nf:] *= np.linspace(1, 0, nf)
    if len(depois) > nf:
        depois[:nf] *= np.linspace(0, 1, nf)
    return np.concatenate([antes, np.zeros(int(duracao * SR)), depois])


def nivel_db(y, k, janela=0.03):
    """Volume (dB em relação ao pico do áudio) em volta da amostra k."""
    n = int(janela * SR)
    seg = y[max(k - n, 0):k + n]
    return 20 * np.log10(np.sqrt((seg ** 2).mean()) / (np.abs(y).max() + 1e-12) + 1e-12)


def comprimir_voz(y, cfg, tmp):
    """Compressor de voz, como nos vídeos do YouTube: as palavras fracas sobem e as fortes
    descem, e a voz fica com o volume parelho. cfg = true ou {"limiar_db", "razao",
    "ataque_ms", "soltura_ms"}."""
    c = {'limiar_db': -30.0, 'razao': 4.0, 'ataque_ms': 4.0, 'soltura_ms': 70.0}
    if isinstance(cfg, dict):
        c.update(cfg)
    a, b = os.path.join(tmp, 'comp-a.wav'), os.path.join(tmp, 'comp-b.wav')
    pico = np.abs(y).max() or 1.0
    sf.write(a, y / pico * 0.9, SR, subtype='FLOAT')
    filtro = (f"acompressor=threshold={c['limiar_db']}dB:ratio={c['razao']}:attack={c['ataque_ms']}"
              f":release={c['soltura_ms']}:knee=4,alimiter=limit=0.95:level=false")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', filtro, b], check=True)
    return sf.read(b)[0]


def fator_do_ritmo(pal, cfg):
    """Quanto acelerar a voz (acima de 1, acelera; abaixo, freia), entre 0,85 e 1,25: até
    cfg['silabas_por_segundo'] de fala, sem contar as pausas de PAUSA_QUE_CONTA ou mais, ou até
    cfg['ppm'] palavras por minuto. cfg['fator_maximo'] troca o limite de 1,25 (nos Shorts, a voz
    precisa de mais para chegar às 215 palavras por minuto da receita)."""
    maximo = cfg.get('fator_maximo', 1.25)
    fala = pal[-1]['fim'] - pal[0]['ini']
    if cfg.get('silabas_por_segundo'):
        lacunas = [b['ini'] - a['fim'] for a, b in zip(pal, pal[1:])]
        falando = fala - sum(g for g in lacunas if g >= PAUSA_QUE_CONTA)
        ritmo = sum(silabas(p['texto']) for p in pal) / falando
        return min(max(cfg['silabas_por_segundo'] / ritmo, 0.85), maximo)
    return min(max(fala / (len(pal) * 60 / cfg['ppm']), 0.85), maximo)


def silenciar_trechos(y, trechos, fade=0.012):
    """Zera os trechos (de, até), em segundos, sem mudar o tamanho do áudio nem o tempo das
    palavras: tira um som que a voz fez e que não está no texto (um "hum" ou um "ãh" grave antes
    de uma palavra, um respiro forte). A voz some e volta em `fade` segundos, dentro do trecho,
    sem estalo."""
    y = np.array(y, dtype=float, copy=True)
    nf = int(round(fade * SR))
    for a, b in trechos:
        i0, i1 = max(int(round(a * SR)), 0), min(int(round(b * SR)), len(y))
        if i1 <= i0:
            continue
        f = min(nf, (i1 - i0) // 2)
        g = np.zeros(i1 - i0)
        if f:
            g[:f] = np.linspace(1, 0, f + 1)[1:]
            g[-f:] = np.linspace(0, 1, f + 1)[:-1]
        y[i0:i1] *= g
    return y


def ler_gravacoes(pasta, cfg):
    """A voz e as palavras da narração (cfg['audio'] e cfg['alinhamento']). Com listas, são várias
    gravações, uma depois da outra (um trecho que pega dois blocos do roteiro, por exemplo): elas
    são emendadas com cfg['entre_gravacoes'] segundos de silêncio (0,5), e os tempos das palavras
    de cada uma andam junto. A pausa que se ouve ali sai depois, como as outras.
    cfg['silenciar'] = [{"gravacao": 1, "de": 3.905, "ate": 4.2, "o_que": "..."}]: zera esses
    trechos da gravação (contando do 1; sem "gravacao", a primeira), nos tempos da gravação como
    veio, antes do tratamento (silenciar_trechos)."""
    audios, alinhamentos = cfg['audio'], cfg['alinhamento']
    audios = [audios] if isinstance(audios, str) else audios
    alinhamentos = [alinhamentos] if isinstance(alinhamentos, str) else alinhamentos
    if len(audios) != len(alinhamentos):
        raise SystemExit('narracao: o número de áudios e o de alinhamentos têm de ser iguais')
    for s in cfg.get('silenciar', []):
        if not 1 <= s.get('gravacao', 1) <= len(audios) or not s['de'] < s['ate']:
            raise SystemExit(f'narracao: o trecho de "silenciar" {s} não existe nas gravações')
    entre = np.zeros(int(round(cfg.get('entre_gravacoes', 0.5) * SR)))
    vozes, pal, t = [], [], 0.0
    for k, (arq, alin) in enumerate(zip(audios, alinhamentos)):
        if k:
            vozes.append(entre)
            t += len(entre) / SR
        y = ler_audio(os.path.join(pasta, arq))
        y = silenciar_trechos(y, [(s['de'], s['ate']) for s in cfg.get('silenciar', [])
                                  if s.get('gravacao', 1) == k + 1])
        with open(os.path.join(pasta, alin), encoding='utf-8') as f:
            palavras = palavras_do_alinhamento(sem_marcas(json.load(f)))
        for p in palavras:
            p['ini'], p['fim'] = p['ini'] + t, p['fim'] + t
        vozes.append(y)
        pal += palavras
        t += len(y) / SR
    return np.concatenate(vozes), pal


def preparar_narracao(pasta, cfg, narracoes, tmp, avisos=None):
    """cfg['pausas'] = {"14": 0.5}: antes da linha 14 (contando do 1), a pausa fica com
    0,5 s, nem mais nem menos (para o suspense). A pausa entra no ponto mais quieto entre as
    duas palavras, com a voz sumindo e voltando aos poucos; se ali não há silêncio (a voz
    emendou as palavras), vai um aviso: a palavra de antes pode soar cortada.
    cfg['silabas_por_segundo'] = 7.0: o ritmo vai para 7 sílabas por segundo de fala (sem
    contar as pausas), no lugar das palavras por minuto (cfg['ppm']).
    cfg['compressor'] = true: deixa o volume da voz parelho (comprimir_voz).
    cfg['tratamento']: o caminho novo, sem compressor nem esticador (preparar_tratada)."""
    avisos = [] if avisos is None else avisos
    y, pal = ler_gravacoes(pasta, cfg)
    inicios = primeira_palavra_das_linhas(narracoes, [p['texto'] for p in pal])
    pausas = {inicios[int(k) - 1]: float(v) for k, v in cfg.get('pausas', {}).items()}
    if cfg.get('tratamento'):
        y, pal, fator = preparar_tratada(y, pal, pausas, cfg, tmp, avisos)
        return y, pal, inicios, fator
    excecoes = [((pal[i - 1]['fim'] + pal[i]['ini']) / 2, v) for i, v in pausas.items()]
    trechos = trechos_mantidos(silencios(y, SR, cfg.get('limiar_db', -38.0)), len(y) / SR,
                               cfg['max_pausa'], excecoes)
    y = juntar(y, trechos)
    for p in pal:
        p['ini'], p['fim'] = mapear(p['ini'], trechos), mapear(p['fim'], trechos)
    for i, alvo in sorted(pausas.items(), reverse=True):
        falta = alvo - (pal[i]['ini'] - pal[i - 1]['fim'])
        if falta > 0.005:
            k = ponto_mais_quieto(y, pal[i - 1]['fim'] - 0.02, pal[i]['ini'] + 0.02)
            if nivel_db(y, k) > -30:
                linha = inicios.index(i) + 1
                avisos.append(f'a pausa antes da linha {linha} ("{pal[i]["texto"]}") cai no meio da fala: '
                              f'a voz emendou "{pal[i - 1]["texto"]} {pal[i]["texto"]}" e a palavra de antes '
                              'pode soar cortada; peça a pausa no texto da narração')
            y = abrir_pausa(y, k, falta)
            for p in pal[i:]:
                p['ini'], p['fim'] = p['ini'] + falta, p['fim'] + falta
    fator = fator_do_ritmo(pal, cfg)
    y = mudar_ritmo(y, fator, tmp)
    if cfg.get('compressor'):
        y = comprimir_voz(y, cfg['compressor'], tmp)
    zero = max(pal[0]['ini'] / fator - 0.1, 0.0)
    y = y[int(zero * SR):]
    for p in pal:
        p['ini'], p['fim'] = p['ini'] / fator - zero, p['fim'] / fator - zero
    return y, pal, inicios, fator


def indices_dos_periodos(pal):
    """Os períodos da narração (medir_voz.periodos), como listas de índices das palavras."""
    from medir_voz import periodos
    pos = {id(p): i for i, p in enumerate(pal)}
    return [[pos[id(p)] for p in g] for g in periodos(pal)]


def preparar_tratada(y, pal, pausas, cfg, tmp, avisos):
    """O tratamento da voz (cfg['tratamento'], veja tratar_voz.py), nesta ordem:
    1. o realce do tom no começo dos períodos da narração (PSOLA, só no trecho realçado) e a
       velocidade (cfg['silabas_por_segundo'] ou cfg['ppm'], pelo atempo; sem nenhum dos dois,
       a voz fica na velocidade em que veio). "realce_do_comeco": {"tom_st": 3.0, "maximo_st": 3.0}: as 2
       primeiras palavras de cada período (de 4 palavras ou mais, fora das falas entre aspas)
       sobem até ficar tom_st semitons acima do tom mediano do período, no máximo maximo_st; o
       período que já começa com um pico de teto_st semitons (6) fica como está;
    2. as pausas, já na velocidade nova, para o tempo pedido ser o que se ouve:
       cfg['pausa_entre_periodos'] entre um período e o seguinte; as pausas de suspense
       (cfg['pausas']) com o valor pedido, quando ele é maior; as reticências de dentro do
       período com até cfg['pausa_reticencias']; as outras, até cfg['max_pausa'];
    3. o volume das palavras igualado ("forca", "limite_db"; "medida": "pico", a sílaba mais
       forte de cada palavra, ou "media", a palavra inteira), com "volume_db" a mais nas 2
       primeiras palavras de cada período da narração ("realce_do_comeco": {"volume_db": 1.5});
    4. passa-altas ("passa_altas_hz", 70 Hz).
    Devolve (voz, palavras, fator)."""
    import tratar_voz as tv
    from medir_voz import marcar_falas
    tr = cfg['tratamento'] if isinstance(cfg['tratamento'], dict) else {}
    rc = tr.get('realce_do_comeco', {})
    marcar_falas(pal)
    grupos = indices_dos_periodos(pal)
    narracao = [g for g in grupos if len(g) >= 4 and not pal[g[0]]['fala']]
    realces = []
    if rc.get('tom_st'):
        tons, picos = tv.tom_das_palavras(y, SR, pal)
        realces = tv.realces_dos_comecos(pal, tons, narracao, rc['tom_st'], rc.get('maximo_st', 3.0),
                                         picos, rc.get('teto_st', 6.0))
    fator = fator_do_ritmo(pal, cfg) if (cfg.get('silabas_por_segundo') or cfg.get('ppm')) else 1.0
    y, _ = tv.realcar_comecos(y, SR, realces)
    y = tv.mudar_velocidade(y, SR, fator, tmp)
    for p in pal:
        p['ini'], p['fim'] = p['ini'] / fator, p['fim'] / fator
    alvos = {}
    if cfg.get('pausa_entre_periodos'):
        alvos = {g[0]: float(cfg['pausa_entre_periodos']) for g in grupos[1:]}
    for i, v in pausas.items():
        alvos[i] = max(alvos.get(i, 0.0), v)
    limites = [((pal[i - 1]['fim'] + pal[i]['ini']) / 2, v) for i, v in alvos.items()]
    if cfg.get('pausa_reticencias'):
        limites += [((pal[i - 1]['fim'] + pal[i]['ini']) / 2, float(cfg['pausa_reticencias']))
                    for i in range(1, len(pal))
                    if i not in alvos and pal[i - 1]['texto'].rstrip('"”').endswith(('...', '…'))]
    trechos = trechos_mantidos(silencios(y, SR, cfg.get('limiar_db', -38.0)), len(y) / SR,
                               cfg['max_pausa'], limites)
    y = juntar(y, trechos)
    for p in pal:
        p['ini'], p['fim'] = mapear(p['ini'], trechos), mapear(p['fim'], trechos)
    for i, alvo in sorted(alvos.items(), reverse=True):
        falta = alvo - (pal[i]['ini'] - pal[i - 1]['fim'])
        if falta > 0.005:
            k = ponto_mais_quieto(y, pal[i - 1]['fim'] - 0.02, pal[i]['ini'] + 0.02)
            if nivel_db(y, k, janela=0.005) > -30:
                avisos.append(f'a pausa antes de "{pal[i]["texto"]}" cai no meio da fala: a voz emendou '
                              f'"{pal[i - 1]["texto"]} {pal[i]["texto"]}" e a palavra de antes pode soar '
                              'cortada; peça a pausa no texto da narração')
            y = abrir_pausa(y, k, falta)
            for p in pal[i:]:
                p['ini'], p['fim'] = p['ini'] + falta, p['fim'] + falta
    extras = {i: float(rc['volume_db']) for g in narracao for i in g[:2]} if rc.get('volume_db') else {}
    # o tamanho de palavra curta vale pela palavra como veio, igual em qualquer velocidade
    y, _ = tv.nivelar(y, SR, pal, tr.get('forca', 0.7), tr.get('limite_db', 6.0), extras,
                      medida=tr.get('medida', 'pico'), curta=tv.CURTA / fator)
    y = tv.passa_altas(y, SR, tr.get('passa_altas_hz', 70))
    y = y / (np.abs(y).max() or 1.0) * 0.9
    zero = max(pal[0]['ini'] - 0.1, 0.0)
    y = y[int(zero * SR):]
    for p in pal:
        p['ini'], p['fim'] = p['ini'] - zero, p['fim'] - zero
    return y, pal, fator


def rms_db_na_fala(y, pal, janela=4096):
    k = len(y) // janela
    r = np.sqrt((y[:k * janela].reshape(k, janela) ** 2).mean(axis=1))
    t = (np.arange(k) + 0.5) * janela / SR
    fala = np.zeros(k, bool)
    for p in pal:
        fala |= (t >= p['ini']) & (t <= p['fim'])
    return 20 * np.log10(np.median(r[fala]) + 1e-12)


FILTROS_DE_VOZ = {
    # alto-falante de corredor: faixa de telefone, um pouco de distorção e eco
    'alto-falante': {'faixa': (450, 3400), 'distorcao': 2.5, 'ecos': ((0.08, 0.35), (0.16, 0.2), (0.26, 0.1))},
    # megafone na quadra: faixa mais estreita, mais distorção, eco do pátio
    'megafone': {'faixa': (550, 3000), 'distorcao': 4.0, 'ecos': ((0.11, 0.3), (0.23, 0.12))},
}


def voz_no_alto_falante(voz, a, b, cauda=0.35, tipo='alto-falante'):
    """Troca a voz entre a e b (segundos) pela mesma voz saindo de um alto-falante ou de um
    megafone (FILTROS_DE_VOZ)."""
    f = FILTROS_DE_VOZ[tipo]
    ia, ib = int(a * SR), int(b * SR)
    ic = min(int((b + cauda) * SR), len(voz))
    seco = np.zeros(ic - ia)
    seco[:ib - ia] = voz[ia:ib]
    z = signal.sosfilt(signal.butter(4, list(f['faixa']), btype='bandpass', fs=SR, output='sos'), seco)
    z = np.tanh(f['distorcao'] * z / (np.abs(z).max() + 1e-12))
    eco = z.copy()
    for atraso, ganho in f['ecos']:
        d = int(atraso * SR)
        eco[d:] += ganho * z[:-d]
    eco *= np.sqrt(np.mean(voz[ia:ib] ** 2)) / (np.sqrt(np.mean(eco[:ib - ia] ** 2)) + 1e-12)
    nf, nc = int(0.015 * SR), int(0.1 * SR)
    eco[:nf] *= np.linspace(0, 1, nf)
    eco[-nc:] *= np.linspace(1, 0, nc)
    seca = np.ones(len(voz))
    seca[ia:ib] = 0
    seca[ia:ia + nf] = np.linspace(1, 0, nf)
    seca[ib - nf:ib] = np.linspace(0, 1, nf)
    saida = voz * seca
    saida[ia:ic] += eco
    return saida


def efeito_chiado_de_alto_falante(dur, rng):
    """Chiado com estalos e zumbido de rede, com um clique ao ligar e outro ao desligar."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    chiado = signal.sosfilt(signal.butter(2, [1500, 7000], btype='bandpass', fs=SR, output='sos'),
                            rng.standard_normal(n))
    chiado *= 0.06 / (np.abs(chiado).max() + 1e-12) * (0.75 + 0.25 * np.sin(2 * np.pi * 3.1 * t))
    k = np.arange(300)
    for i in rng.integers(0, max(n - 300, 1), size=int(dur * 18)):
        chiado[i:i + 300] += (rng.uniform(0.1, 0.35) * rng.choice([-1, 1]) * np.exp(-k / 25)
                              * rng.standard_normal(300))[:len(chiado[i:i + 300])]
    chiado += 0.02 * np.sin(2 * np.pi * 60 * t) + 0.015 * np.sin(2 * np.pi * 120 * t)
    nk = int(0.05 * SR)
    kk = np.arange(nk) / SR
    clique = 0.5 * np.sin(2 * np.pi * 95 * kk) * np.exp(-kk / 0.012)
    for pos in (0, n - nk):
        chiado[pos:pos + nk] += clique
    nf = int(0.03 * SR)
    chiado[-nf:] *= np.linspace(1, 0, nf)
    return chiado


def _ressonador(x, freq, largura):
    """Filtro de uma ressonância (frequência e largura de banda em Hz)."""
    r = math.exp(-math.pi * largura / SR)
    th = 2 * math.pi * freq / SR
    return signal.lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], x)


def efeito_gemido_de_zumbi(dur, rng):
    """Um "uuuuhh" grave e arrastado: pulsos de voz que descem de tom, passando por
    ressonâncias de vogal que vão de U para Ó, com um pouco de rouquidão e de ar."""
    d = 1.5
    n = int(d * SR)
    t = np.arange(n) / SR
    f0 = 118 - 30 * (t / d) + 3 * np.sin(2 * np.pi * 5.2 * t) + rng.normal(0, 1.2, n).cumsum() / 400
    fase = 2 * np.pi * np.cumsum(f0) / SR
    fonte = (np.sin(fase) + 0.55 * np.sin(2 * fase) + 0.35 * np.sin(3 * fase) + 0.22 * np.sin(4 * fase)
             + 0.15 * np.sin(5 * fase) + 0.1 * np.sin(6 * fase) + 0.3 * np.sin(fase / 2))
    fonte += 0.25 * signal.sosfilt(signal.butter(2, 2500, fs=SR, output='sos'), rng.standard_normal(n))
    meio = n // 2
    saida = np.zeros(n)
    for (fa, fb, larg, ganho) in ((330, 520, 90, 1.0), (780, 950, 110, 0.6), (2400, 2500, 160, 0.15)):
        parte1 = _ressonador(fonte[:meio], fa, larg)
        parte2 = _ressonador(fonte[meio:], fb, larg)
        saida += ganho * np.concatenate([parte1, parte2])
    env = np.minimum(t / 0.25, 1) * np.minimum((d - t) / 0.5, 1)
    saida = saida * np.clip(env, 0, 1)
    return saida / (np.abs(saida).max() + 1e-12) * 0.5


def efeito_rangido_longo(dur, rng):
    """Rangido de porta (ou de pescoço de zumbi): estalinhos em série, ora devagar, ora
    rápido, cada um fazendo vibrar a madeira."""
    d = max(min(dur, 3.0), 1.2)
    n = int(d * SR)
    t = np.arange(n) / SR
    taxa = 14 + 40 * np.sin(np.pi * t / d) ** 2 + 6 * np.sin(2 * np.pi * 1.3 * t)
    fase = np.cumsum(taxa) / SR
    pulsos = np.zeros(n)
    marcas = np.nonzero(np.diff(np.floor(fase)) > 0)[0]
    pulsos[marcas] = rng.uniform(0.5, 1.0, len(marcas))
    saida = np.zeros(n)
    for freq, larg, ganho in ((620, 60, 1.0), (1250, 90, 0.7), (2300, 140, 0.45), (3900, 220, 0.2)):
        saida += ganho * _ressonador(pulsos, freq * rng.uniform(0.97, 1.03), larg)
    env = np.minimum(t / 0.08, 1) * np.minimum((d - t) / 0.2, 1)
    saida *= np.clip(env, 0, 1)
    return saida / (np.abs(saida).max() + 1e-12) * 0.5


def tique_taque(dur, intervalo=0.5):
    """Tique-taque de relógio: um estalo agudo e um mais grave, alternados."""
    n = int(dur * SR)
    saida = np.zeros(n)
    k = np.arange(int(0.03 * SR)) / SR
    rng = np.random.default_rng(3)
    for j, inicio in enumerate(np.arange(0, dur, intervalo)):
        ruido = rng.standard_normal(len(k)) * np.exp(-k / 0.004)
        faixa = (2500, 6000) if j % 2 == 0 else (1200, 3200)
        e = signal.sosfilt(signal.butter(2, list(faixa), btype='bandpass', fs=SR, output='sos'), ruido)
        i = int(inicio * SR)
        saida[i:i + len(e)] += e[:n - i]
    return saida / (np.abs(saida).max() + 1e-12) * 0.5


def efeito_trovao(dur, rng):
    """Trovão de desenho, em 2,4 s: três estalos seguidos ("crá-crá-crá", 300 a 6000 Hz, que
    somem em 0,3 s), um baque grave e um ronco que rola e vai sumindo (60 a 500 Hz, passa do
    fim da linha, por baixo da seguinte). O estalo é mais fraco que o ronco, para assustar de
    brincadeira. Ponha na pausa depois da frase ("efeitos_em" com "no_fim"): em cima de uma
    palavra, o estalo cobre a palavra."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    ruido = rng.standard_normal(n)
    estalo = sum(ruido * np.where(t >= t0, np.exp(-(t - t0) / 0.035), 0) * 0.75 ** k
                 for k, t0 in enumerate((0.0, 0.035, 0.08)))
    estalo = signal.sosfilt(signal.butter(2, [300, 6000], btype='bandpass', fs=SR, output='sos'), estalo)
    baque = signal.sosfilt(signal.butter(4, 300, btype='lowpass', fs=SR, output='sos'),
                           rng.standard_normal(n)) * np.exp(-t / 0.18)
    marrom = np.cumsum(rng.standard_normal(n))
    marrom = signal.sosfilt(signal.butter(4, [60, 500], btype='bandpass', fs=SR, output='sos'), marrom)
    rola = 0.65 + 0.35 * np.sin(2 * np.pi * 1.4 * t + 0.6) * np.sin(2 * np.pi * 0.55 * t + 1.3)
    ronco = marrom * np.clip(t / 0.12, 0, 1) * np.exp(-t / 0.9) * rola

    def pico1(x):
        return x / (np.abs(x).max() + 1e-12)
    e = 0.5 * pico1(estalo) + 0.5 * pico1(baque) + pico1(ronco)
    e *= np.clip((t[-1] - t) / 0.08, 0, 1)
    return e / (np.abs(e).max() + 1e-12) * 0.5


EFEITOS = {'chiado de alto-falante': efeito_chiado_de_alto_falante,
           'gemido de zumbi': efeito_gemido_de_zumbi,
           'rangido longo': efeito_rangido_longo,
           'trovão': efeito_trovao}
# volume de cada efeito em relação à voz (dB); o chiado mantém o volume do primeiro teste
NIVEL_DOS_EFEITOS = {'gemido de zumbi': -9, 'rangido longo': -12, 'tique-taque': -21, 'rebobinar': -9,
                     'trovão': -6}


# Efeitos gravados (producao/efeitos.json): baixados na primeira vez para producao/efeitos/cache/
CATALOGO_DE_EFEITOS = os.path.join(RAIZ, 'producao', 'efeitos.json')
_catalogo = None


def efeito_do_catalogo(nome):
    """O item do catálogo de efeitos gravados para `nome` (com o arquivo baixado), ou None."""
    global _catalogo
    if _catalogo is None:
        _catalogo = (json.load(open(CATALOGO_DE_EFEITOS, encoding='utf-8'))['efeitos']
                     if os.path.exists(CATALOGO_DE_EFEITOS) else {})
    item = _catalogo.get(nome)
    if item is None:
        return None
    cache = os.path.join(RAIZ, 'producao', 'efeitos', 'cache')
    os.makedirs(cache, exist_ok=True)
    arq = os.path.join(cache, f"{item['id']}.mp3")
    if not os.path.exists(arq):
        r = subprocess.run(['curl', '-s', '-L', '--fail', '-o', arq, item['url']])
        if r.returncode != 0:
            return None
    return dict(item, arquivo=arq)


def mudar_tom(y, semitons):
    """Sobe (ou desce) o som `semitons` semitons tocando-o mais rápido (ou devagar): o tom e o
    timbre sobem juntos, como uma voz de criança no lugar da de adulto. O som fica mais curto."""
    if not semitons:
        return y
    fator = 2 ** (semitons / 12)
    n = int(len(y) / fator)
    pos = np.arange(n) * fator
    base = np.arange(len(y))
    if y.ndim == 1:
        return np.interp(pos, base, y)
    return np.stack([np.interp(pos, base, y[:, c]) for c in range(y.shape[1])], axis=1)


def som_do_catalogo(item, dur):
    """O efeito gravado, mono, cortado em min(ate_s, dur) segundos, com o fim sumindo em 0,15 s."""
    y = mudar_tom(ler_audio(item['arquivo']), item.get('semitons', 0))
    ini = np.argmax(np.abs(y) > 0.01 * np.abs(y).max())  # tira o silêncio do começo
    y = y[ini:ini + int(min(item.get('ate_s', 3.0), dur) * SR)].copy()
    nf = min(int(0.15 * SR), len(y))
    y[-nf:] *= np.linspace(1, 0, nf)
    return y


def efeito_rebobinar(mistura, a, dur, de=4.0):
    """Som de fita rebobinando: os `de` segundos antes de `a`, de trás para frente e
    acelerados para caber em `dur` segundos (fica agudo), com um chiado de motor."""
    ia = int(a * SR)
    trecho = mistura[max(ia - int(de * SR), 0):ia][::-1]
    n = int(dur * SR)
    idx = np.linspace(0, len(trecho) - 1, n).astype(int)
    rapido = trecho[idx]
    rapido = signal.sosfilt(signal.butter(2, [250, 7000], btype='bandpass', fs=SR, output='sos'), rapido, axis=0)
    t = np.arange(n) / SR
    rng = np.random.default_rng(5)
    motor = signal.sosfilt(signal.butter(2, [1800, 5000], btype='bandpass', fs=SR, output='sos'),
                           rng.standard_normal(n)) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t))
    rapido = rapido / (np.abs(rapido).max() + 1e-12) + 0.35 * (motor / (np.abs(motor).max() + 1e-12))[:, None]
    env = np.clip(np.minimum(t / 0.05, (dur - t) / 0.15), 0, 1)
    return rapido * env[:, None]


def itens_do_som(som):
    return [x.strip() for x in som.split(';') if x.strip()]


def nivel_rms(x):
    return np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12


def carregar_musica(pasta, cfg, n):
    arq = os.path.join(pasta, cfg['arquivo'])
    if not os.path.exists(arq):
        os.makedirs(os.path.dirname(arq), exist_ok=True)  # a pasta das músicas fica fora do git
        subprocess.run(['curl', '-s', '-L', '--fail', '-o', arq, cfg['url']], check=True)
    mus = ler_audio(arq, canais=2)[int(cfg.get('comeco', 0) * SR):]
    if len(mus) < n:
        mus = np.tile(mus, (n // len(mus) + 1, 1))
    return mus[:n]


def instante_da_palavra(pal, q, desde, ate, no_fim=False):
    """O instante de um "quando" com palavra: o começo da palavra ou expressão `q` na linha (as
    palavras de `desde` até antes de `ate`), ou, com `no_fim`, o fim da última palavra dela,
    para o efeito cair na pausa depois da frase. None se a linha não tem `q`."""
    i = primeira_palavra_com([p['texto'] for p in pal], q, desde=desde, ate=ate)
    if i is None:
        return None
    return pal[i + len(q.split()) - 1]['fim'] if no_fim else pal[i]['ini']


def montar_som(pasta, m, linhas, voz, pal, inicios, tempos, total):
    n = int(round(total * SR))
    voz = np.pad(voz, (0, max(0, n - len(voz))))[:n]
    fim_da_linha = [pal[(inicios + [len(pal)])[i + 1] - 1]['fim'] for i in range(len(linhas))]
    for i in m.get('voz_alto_falante', []):
        voz = voz_no_alto_falante(voz, pal[inicios[i]]['ini'] - 0.03, fim_da_linha[i] + 0.03)
    for tipo in ('megafone', 'alto-falante'):
        for linha in m.get(tipo, []):
            i = linha - 1
            trechos = palavras_entre_aspas(linhas[i]['narracao']) or [(0, (inicios + [len(pal)])[i + 1] - inicios[i] - 1)]
            for p0, p1 in trechos:
                voz = voz_no_alto_falante(voz, pal[inicios[i] + p0]['ini'] - 0.03,
                                          pal[inicios[i] + p1]['fim'] + 0.03, tipo=tipo)
    nivel_voz = 10 ** (rms_db_na_fala(voz, pal) / 20)

    def pos(e, nome):
        return e / nivel_rms(e[np.abs(e) > 0.02 * np.abs(e).max()]) * nivel_voz * 10 ** (NIVEL_DOS_EFEITOS[nome] / 20)

    musicas = m.get('musicas') or {'principal': m['musica']}
    trocas, efeitos, paradas, avisos, rng = [], np.zeros(n), [], [], np.random.default_rng(7)
    rebobinar = []
    for i, linha in enumerate(linhas):
        for item in itens_do_som(linha['som']):
            par = re.match(r'música para (\d+(?:[.,]\d+)?)\s*s', item)
            if par:
                paradas.append((fim_da_linha[i], fim_da_linha[i] + float(par.group(1).replace(',', '.'))))
            elif item.startswith('música:'):
                nome = next((k for k in musicas if k in item), None)
                if nome is None:
                    avisos.append(f'música sem arquivo: {item}')
                    continue
                atraso = m['planos'][i].get('rebobinar', {}).get('duracao', 0) if any(
                    'rebobinar' in x for x in itens_do_som(linha['som'])) else 0
                trocas.append((0.0 if i == 0 else tempos[i][0] + atraso, nome))
            elif item.startswith('efeito:'):
                nome = item.split(':', 1)[1].strip()
                if nome == 'rebobinar':
                    rebobinar.append((tempos[i][0], m['planos'][i].get('rebobinar', {}).get('duracao', 1.0)))
                    continue
                arquivo = efeito_do_catalogo(nome)
                if nome not in EFEITOS and arquivo is None:
                    avisos.append(f'efeito sem som pronto: {nome}')
                    continue
                a = tempos[i][0]
                # "efeitos_em": {"trovão": "perigoso"} no plano: o efeito entra nessa palavra da
                # linha; {"trovão": {"quando": "do ano", "no_fim": true}}: quando ela termina
                em = m['planos'][i].get('efeitos_em', {}).get(nome)
                if em:
                    em = {'quando': em} if isinstance(em, str) else em
                    a = instante_da_palavra(pal, em['quando'], inicios[i], (inicios + [len(pal)])[i + 1],
                                            em.get('no_fim', False))
                    if a is None:
                        raise SystemExit(f'plano {i + 1}: não achei "{em["quando"]}" na linha (efeitos_em)')
                    a += em.get('atraso', 0.0)
                if nome in EFEITOS:
                    e = EFEITOS[nome](fim_da_linha[i] + 0.2 - a, rng)
                    if nome in NIVEL_DOS_EFEITOS:
                        e = pos(e, nome)
                else:
                    e = som_do_catalogo(arquivo, max(fim_da_linha[i] + 0.4 - a, 0.5))
                    e = e / nivel_rms(e[np.abs(e) > 0.02 * np.abs(e).max()]) * nivel_voz * 10 ** (arquivo['nivel_db'] / 20)
                ia = int(a * SR)
                efeitos[ia:ia + len(e)] += e[:n - ia]
    if not trocas or min(t for t, _ in trocas) > 0:
        # sem troca no começo, abre com a primeira música da lista (a que vinha tocando)
        trocas.append((0.0, next(iter(musicas))))

    geral = m.get('musica_geral', m.get('musica', {}))
    mus = np.zeros((n, 2))
    for nome, a, b in faixas_de_musica(sorted(trocas), total):
        cfg = {**geral, **musicas[nome]}
        ia, ib = int(a * SR), int(b * SR)
        faixa = carregar_musica(pasta, cfg, ib - ia)
        faixa = signal.sosfilt(signal.butter(2, cfg.get('passa_altas_hz', 180), btype='highpass', fs=SR,
                                             output='sos'), faixa, axis=0)
        ganho = 20 * np.log10(nivel_voz) - cfg.get('abaixo_da_voz_db', 15) - 20 * np.log10(nivel_rms(faixa.mean(axis=1)))
        faixa *= 10 ** (ganho / 20)
        env = np.ones(len(faixa))
        nf_in, nf_out = int((0.3 if a > 0 else 0.0) * SR), int(0.05 * SR)
        if nf_in:
            env[:nf_in] = np.linspace(0, 1, nf_in)
        if b < total:
            env[-nf_out:] = np.minimum(env[-nf_out:], np.linspace(1, 0, nf_out))
        mus[ia:ib] += faixa * env[:, None]
        if cfg.get('tique_taque'):
            tt = pos(tique_taque(b - a), 'tique-taque')
            efeitos[ia:ia + len(tt)] += tt[:n - ia]
    mus *= envelope_da_musica(n, SR, paradas, fim_some=m.get('final', 1.2))[:, None]
    medido = rms_db_na_fala(voz, pal) - rms_db_na_fala(mus.mean(axis=1), pal)
    mistura = mus + (voz + efeitos)[:, None]
    for a, dur in rebobinar:
        e = efeito_rebobinar(mistura, a, dur)
        e = e / nivel_rms(e) * nivel_voz * 10 ** (NIVEL_DOS_EFEITOS['rebobinar'] / 20)
        ia = int(a * SR)
        mistura[ia:ia + len(e)] += e[:n - ia]
    return mistura, paradas, avisos, medido


def normalizar(entrada, saida, alvo=-14.0):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', entrada, '-af',
                        f'loudnorm=I={alvo}:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True, check=True)
    med = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
    filtro = (f"loudnorm=I={alvo}:TP=-1.5:LRA=11:measured_I={med['input_i']}:"
              f"measured_TP={med['input_tp']}:measured_LRA={med['input_lra']}:"
              f"measured_thresh={med['input_thresh']}:offset={med['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', entrada, '-af', filtro, '-ar', str(SR), saida],
                   check=True)


def lufs(arq):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', arq, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True, check=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])


# ---------- imagem ----------

def fonte(tamanho):
    return ImageFont.truetype(FONTE, max(8, round(tamanho)))


def cobrir(im, tamanho):
    """A imagem no `tamanho` sem distorcer: se a proporção for outra (uma imagem deitada num
    Short em pé, por exemplo), corta o excesso das bordas, pelo meio, antes de redimensionar."""
    w, h = im.size
    alvo = tamanho[0] / tamanho[1]
    if abs(w / h - alvo) > 0.02 * alvo:
        if w / h > alvo:
            nw = round(h * alvo)
            im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = round(w / alvo)
            im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize(tamanho, Image.LANCZOS) if im.size != tuple(tamanho) else im


def carregar_fundo(pasta, arq):
    im = Image.open(os.path.join(pasta, arq)).convert('RGB')
    if TELA != TELA_EM_PE:  # vídeos longos: como sempre foi (a imagem é esticada até 16:9)
        return (im.resize(TELA, Image.LANCZOS) if im.size != TELA else im).convert('RGBA')
    # Shorts em pé: nunca esticar. O ChatGPT entrega 1024 x 1536 (2:3); para 9:16 saem uns 8%
    # de cada lado, por isso os prompts pedem o importante longe das bordas da esquerda e da direita
    w, h = im.size
    if abs(w / h - TELA[0] / TELA[1]) > 0.02 * TELA[0] / TELA[1]:
        print(f'aviso: {arq} tem {w}x{h}; para ficar 9:16, cortei as bordas pelo meio')
    return cobrir(im, TELA).convert('RGBA')


def montar_cartao(fundo, c):
    base = fundo.convert('RGB').filter(ImageFilter.GaussianBlur(40))
    base = Image.eval(base, lambda v: int(v * 0.45)).convert('RGBA')
    esc = c.get('escala', 0.74)
    w, h = round(TELA[0] * esc), round(TELA[1] * esc)
    x, y = (TELA[0] - w) // 2, round(c.get('y', 0.03) * TELA[1])
    sombra = Image.new('RGBA', TELA, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle((x + 10, y + 16, x + w + 10, y + h + 16), fill=(0, 0, 0, 150))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(18)))
    base.alpha_composite(fundo.resize((w, h), Image.LANCZOS), (x, y))
    return base


PELE_ZUMBI = np.array([150, 196, 122])  # verde-claro acinzentado, como os zumbis dos cenários


def zumbificar(peca, faixa=(0.27, 0.64)):
    """Kromo zumbi (provisório, até existir a versão oficial): pinta de verde a pele do rosto.
    Só mexe na faixa do rosto do busto, para não pintar o curativo do capuz, que também é
    cor de pele."""
    a = np.asarray(peca).astype(float)
    hsv = np.asarray(peca.convert('RGB').convert('HSV')).astype(float)
    h = a.shape[0]
    ys = np.arange(h)[:, None] / h
    pele = ((hsv[..., 0] >= 5) & (hsv[..., 0] <= 33) & (hsv[..., 1] >= 50) & (hsv[..., 2] >= 50)
            & (ys >= faixa[0]) & (ys <= faixa[1]))
    peso = np.asarray(Image.fromarray((pele * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))) / 255.0
    luz = hsv[..., 2:3] / 229.0
    verde = np.clip(PELE_ZUMBI * luz, 0, 255)
    a[..., :3] = a[..., :3] * (1 - peso[..., None]) + verde * peso[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


_PECAS = {}


def preparar_peca(pecas, c, alt):
    """A peça recortada, com alt pixels de altura, já zumbi, espelhada e com o tom pedidos.
    Fica guardada, para as peças que se mexem não serem refeitas a cada quadro."""
    chave = (pecas, c['peca'], round(alt), bool(c.get('zumbi')), bool(c.get('espelhar')),
             tuple(c.get('tom', ())))
    if chave not in _PECAS:
        peca = Image.open(os.path.join(pecas, c['peca'] + '.png')).convert('RGBA')
        alfa = np.asarray(peca)[:, :, 3]
        ys, xs = np.nonzero(alfa > 10)
        peca = peca.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        peca = peca.resize((round(peca.width * alt / peca.height), round(alt)), Image.LANCZOS)
        if c.get('zumbi'):
            peca = zumbificar(peca)
        if c.get('espelhar'):
            peca = peca.transpose(Image.FLIP_LEFT_RIGHT)
        if 'tom' in c:
            a = np.asarray(peca).astype(float)
            a[:, :, :3] *= np.array(c['tom'])
            peca = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        _PECAS[chave] = peca
    return _PECAS[chave]


def compor(tela, img, x, y):
    """Cola img (RGBA) com o canto de cima à esquerda em (x, y), cortando o que sai da tela."""
    x, y = round(x), round(y)
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + img.width, tela.width), min(y + img.height, tela.height)
    if x1 > x0 and y1 > y0:
        tela.alpha_composite(img.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


def sombra_no_chao(tela, cx, chao, largura, altura_peca, sobe=0.0):
    """A sombra fica no chão; quando a peça sobe, ela diminui e clareia."""
    f = 1 - min(sobe / 0.25, 0.6)
    sw, sh, borda = largura * 0.62 * f, altura_peca * 0.05 * f, 42
    img = Image.new('RGBA', (round(sw + 2 * borda), round(sh + 2 * borda)), (0, 0, 0, 0))
    ImageDraw.Draw(img).ellipse((borda, borda, borda + sw, borda + sh), fill=(0, 0, 0, round(110 * f)))
    compor(tela, img.filter(ImageFilter.GaussianBlur(14)), cx - sw / 2 - borda, chao - sh * 0.75 - borda)


def colar_peca_em_movimento(tela, fundo, pecas, c, p, nome=None):
    """Cola a peça na pose p (movimento.pose): esticada, virada, girada pelos pés e levantada
    do chão, com a sombra no chão. p pode ser uma lista de poses: aí elas são misturadas, o
    que dá o desfoque de movimento. nome troca a peça (expressão trocada no meio do plano)."""
    if isinstance(p, list):
        if len(p) == 1:
            p = p[0]
        else:
            misturar_poses(tela, fundo, pecas, c, p, nome)
            return
    if nome and nome != c['peca']:
        c = dict(c, peca=nome)
    maior = max([c['altura']] + [k['altura'] for k in c.get('chaves', []) if 'altura' in k])
    peca = preparar_peca(pecas, c, maior * 1.15 * TELA[1])
    alt0 = p['altura'] * TELA[1]
    larg0 = peca.width * alt0 / peca.height
    img = peca.resize((max(2, round(larg0 * abs(p['lx']) / p['esticar'])), max(2, round(alt0 * p['esticar']))),
                      Image.BICUBIC)
    if p['lx'] < 0:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    cx, chao = p['x'] * TELA[0], p['base'] * TELA[1]
    pe = chao - p['sobe'] * TELA[1]
    if c.get('sombra'):
        sombra_no_chao(tela, cx, chao, larg0, alt0, p['sobe'])
    if abs(p['angulo']) > 0.01:
        h0, th = img.height, math.radians(p['angulo'])
        img = img.rotate(p['angulo'], resample=Image.BICUBIC, expand=True)
        compor(tela, img, cx - img.width / 2 - h0 / 2 * math.sin(th), pe - img.height / 2 - h0 / 2 * math.cos(th))
    else:
        compor(tela, img, cx - img.width / 2, pe - img.height)
    if 'frente_abaixo_de' in c:
        y = round(c['frente_abaixo_de'] * TELA[1])
        tela.paste(fundo.crop((0, y, TELA[0], TELA[1])), (0, y))


def media_das_camadas(tela, camadas, pesos):
    """Cola em tela a média das camadas (imagens RGBA do tamanho da tela), com os pesos e com a
    transparência levada em conta, só na região onde alguma camada tem desenho."""
    caixa = None
    for camada in camadas:
        b = camada.getbbox()
        if b:
            caixa = b if caixa is None else (min(caixa[0], b[0]), min(caixa[1], b[1]),
                                             max(caixa[2], b[2]), max(caixa[3], b[3]))
    if caixa is None:
        return
    soma = np.zeros((caixa[3] - caixa[1], caixa[2] - caixa[0], 4), np.float32)
    for camada, peso in zip(camadas, pesos):
        a = np.asarray(camada.crop(caixa)).astype(np.float32)
        a[:, :, :3] *= a[:, :, 3:4] / 255.0
        soma += a * peso
    soma /= sum(pesos)
    alfa = soma[:, :, 3:4]
    soma[:, :, :3] = np.where(alfa > 0, soma[:, :, :3] * 255.0 / np.maximum(alfa, 1e-6), 0)
    tela.alpha_composite(Image.fromarray(np.clip(soma, 0, 255).astype(np.uint8)), (caixa[0], caixa[1]))


def misturar_poses(tela, fundo, pecas, c, poses, nome):
    """Desfoque de movimento: desenha a peça em cada pose e tira a média (com a transparência
    levada em conta), só na região onde a peça passou."""
    c0 = {k: v for k, v in c.items() if k != 'frente_abaixo_de'}
    camadas = []
    for p in poses:
        camada = Image.new('RGBA', TELA, (0, 0, 0, 0))
        colar_peca_em_movimento(camada, fundo, pecas, c0, p, nome)
        camadas.append(camada)
    media_das_camadas(tela, camadas, [1.0] * len(camadas))
    if 'frente_abaixo_de' in c:
        y = round(c['frente_abaixo_de'] * TELA[1])
        tela.paste(fundo.crop((0, y, TELA[0], TELA[1])), (0, y))


def colar_peca_fundindo(tela, fundo, pecas, c, poses, mistura):
    """Troca com fusão: as duas peças na mesma pose, uma sumindo e a outra aparecendo."""
    c0 = {k: v for k, v in c.items() if k != 'frente_abaixo_de'}
    camadas = []
    for nome, _ in mistura:
        camada = Image.new('RGBA', TELA, (0, 0, 0, 0))
        colar_peca_em_movimento(camada, fundo, pecas, c0, poses, nome)
        camadas.append(camada)
    media_das_camadas(tela, camadas, [peso for _, peso in mistura])
    if 'frente_abaixo_de' in c:
        y = round(c['frente_abaixo_de'] * TELA[1])
        tela.paste(fundo.crop((0, y, TELA[0], TELA[1])), (0, y))


def poses_do_quadro(c, tl, batidas=()):
    """As poses que entram no quadro: uma só, ou várias seguidas quando a peça anda rápido
    (desfoque de movimento, pelo "obturador")."""
    p = pose(c, tl, batidas)
    obt = c.get('obturador', OBTURADOR)
    if not obt:
        return [p]
    abre = tl - obt / QPS
    passo = distancia_entre_poses(pose(c, abre, batidas), p, TELA)
    if passo < 2.0:
        return [p]
    n = min(10, max(3, math.ceil(passo / 4)))
    return [pose(c, abre + (tl - abre) * i / (n - 1), batidas) for i in range(n)]


def colar_peca(tela, fundo, pecas, c):
    peca = preparar_peca(pecas, c, c['altura'] * TELA[1])
    cx, base = c['x'] * TELA[0], c['base'] * TELA[1]
    camada = Image.new('RGBA', TELA, (0, 0, 0, 0))
    if c.get('sombra'):
        sw, sh = peca.width * 0.62, peca.height * 0.05
        ImageDraw.Draw(camada).ellipse((cx - sw / 2, base - sh * 0.75, cx + sw / 2, base + sh * 0.25),
                                       fill=(0, 0, 0, 110))
        camada = camada.filter(ImageFilter.GaussianBlur(14))
    camada.paste(peca, (round(cx - peca.width / 2), round(base - peca.height)), peca)
    tela.alpha_composite(camada)
    if 'frente_abaixo_de' in c:
        y = round(c['frente_abaixo_de'] * TELA[1])
        tela.paste(fundo.crop((0, y, TELA[0], TELA[1])), (0, y))


def desenhar_ranking(tela, c):
    larg, Ht = round(c['largura'] * TELA[0]), TELA[1]
    f_tit, f_lin = fonte(Ht * 0.04), fonte(Ht * 0.036)
    pad, alt_tit, alt_lin = round(Ht * 0.022), round(Ht * 0.07), round(Ht * 0.058)
    alt = pad * 2 + alt_tit + alt_lin * len(c['linhas'])
    painel = Image.new('RGBA', (larg, alt), (0, 0, 0, 0))
    d = ImageDraw.Draw(painel)
    d.rounded_rectangle((0, 0, larg - 1, alt - 1), radius=pad, fill=(16, 20, 36, 225),
                        outline=(255, 255, 255, 70), width=3)
    d.text((larg / 2, pad + alt_tit / 2), c['titulo'], font=f_tit, fill='white', anchor='mm')
    y = pad + alt_tit
    for pos, nome, nota in c['linhas']:
        meio = y + alt_lin / 2
        if not nome.strip('. '):
            d.text((larg / 2, meio), '• • •', font=f_lin, fill=(170, 175, 190), anchor='mm')
        else:
            if nome == c.get('destaque'):
                d.rounded_rectangle((pad / 2, y + 4, larg - pad / 2, y + alt_lin - 4), radius=10,
                                    fill=VERMELHO + (235,))
            d.text((pad * 1.2, meio), pos, font=f_lin, fill='white', anchor='lm')
            d.text((pad * 1.2 + larg * 0.2, meio), nome, font=f_lin, fill='white', anchor='lm')
            d.text((larg - pad * 1.2, meio), nota, font=f_lin, fill='white', anchor='rm')
        y += alt_lin
    tela.alpha_composite(painel, (round(c['x'] * TELA[0]), round(c['y'] * Ht)))


def desenhar_titulo(tela, c, tl=1.0):
    """Texto grande na tela. Padrão: amarelo, com contorno preto e sombra, como a legenda.
    "cor" e "contorno" trocam as cores; "sombra": false tira a sombra (para um texto impresso
    na imagem, como o nome da festa na faixa)."""
    if tl < 0:
        return
    f = fonte(c.get('tamanho', 0.09) * TELA[1] * (_pulo(tl) if c.get('pulo', 'quando' in c) else 1))
    x, y = c.get('x', 0.5) * TELA[0], c.get('y', 0.12) * TELA[1]
    borda = max(4, round(f.size * 0.1))
    if c.get('sombra', True):
        sombra = Image.new('RGBA', TELA, (0, 0, 0, 0))
        ImageDraw.Draw(sombra).text((x + borda, y + borda), c['texto'], font=f, fill=(0, 0, 0, 160),
                                    anchor='mm', stroke_width=borda, stroke_fill=(0, 0, 0, 160))
        tela.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(tela).text((x, y), c['texto'], font=f, fill=tuple(c.get('cor', (255, 214, 0))),
                              anchor='mm', stroke_width=borda, stroke_fill=tuple(c.get('contorno', (0, 0, 0))))


def desenhar_relogio(tela, c, tl=1.0):
    """Pinta por cima do mostrador de um relógio da imagem, com os ponteiros na hora pedida.
    Com "ate", os ponteiros correm até essa hora em "duracao" segundos (a partir de "quando").
    Com "aro", desenha o relógio inteiro, com borda (para quando a imagem não tem relógio)."""
    k = 2
    r = c['raio'] * TELA[1] * k
    lado = int(2 * r * (1.25 if c.get('aro') else 1)) + 8
    o = lado / 2
    img = Image.new('RGBA', (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if c.get('aro'):
        d.ellipse((o - r * 1.18, o - r * 1.18, o + r * 1.18, o + r * 1.18), fill=(40, 44, 52, 255))
    d.ellipse((o - r, o - r, o + r, o + r), fill=tuple(c.get('fundo', (214, 217, 228))) + (255,))
    tinta = tuple(c.get('tinta', (30, 34, 40))) + (255,)

    def traco(graus, de, ate, largura):
        a = math.radians(graus)
        dx, dy = math.sin(a), -math.cos(a)
        d.line((o + dx * r * de, o + dy * r * de, o + dx * r * ate, o + dy * r * ate), fill=tinta,
               width=round(r * largura))

    for i in range(12):
        traco(i * 30, 0.70, 0.86, 0.07)
    if 'ate' in c:
        total = hora_no_instante((c['hora'], c['minuto']), tuple(c['ate']), tl / c.get('duracao', 0.5))
    else:
        total = c['hora'] * 60 + c['minuto']
    hora, minuto = (total // 60) % 12, total % 60
    traco((hora + minuto / 60) * 30, -0.12, 0.50, 0.11)
    traco(minuto * 6, -0.12, 0.76, 0.075)
    d.ellipse((o - r * 0.1, o - r * 0.1, o + r * 0.1, o + r * 0.1), fill=tinta)
    # um pouco desfocado, como o resto da imagem
    img = img.resize((lado // k, lado // k), Image.BILINEAR).filter(ImageFilter.GaussianBlur(0.7))
    tela.alpha_composite(img, (round(c['cx'] * TELA[0] - img.width / 2),
                               round(c['cy'] * TELA[1] - img.height / 2)))


def _caixa(c):
    x0, y0, x1, y1 = c['caixa']
    return round(x0 * TELA[0]), round(y0 * TELA[1]), round(x1 * TELA[0]), round(y1 * TELA[1])


def _pulo(tl, de=1.3, dur=0.15):
    """Escala de um "pulo" na tela: começa maior e assenta em 1, com a curva "Estalo"
    (rápida no começo e macia no fim, como uma batida)."""
    return de + (1 - de) * bezier(CURVAS['estalo'], tl / dur)


def mascara_do_telao(fundo, caixa, limiar=50):
    """Onde o telão aparece de verdade dentro da caixa: a maior área escura. Assim o que
    passa no telão fica atrás de quem está na frente dele (a diretora, o megafone)."""
    from scipy import ndimage
    x0, y0, x1, y1 = caixa
    cinza = np.asarray(fundo.convert('L').crop(caixa)).astype(int)
    rotulos, n = ndimage.label(cinza < limiar)
    if n == 0:
        return None
    maior = 1 + int(np.argmax(ndimage.sum(cinza < limiar, rotulos, range(1, n + 1))))
    m = ndimage.binary_closing(rotulos == maior, iterations=3)
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))


def desenhar_tela(tela, c, tl=1.0, fundo=None):
    """O que aparece no telão: um número grande ou uma folha de gabarito. "centro" põe o
    conteúdo no meio da parte que aparece; "mascara_escura" pinta só sobre o telão escuro (o que for
    mais escuro que "limiar", de 0 a 255; o padrão é 50, e o telão da cena 3 do vídeo 01 pede 65)."""
    x0, y0, x1, y1 = _caixa(c)
    w, h = x1 - x0, y1 - y0
    cx, cy = c.get('centro', ((x0 + x1) / 2 / TELA[0], (y0 + y1) / 2 / TELA[1]))
    mx, my = cx * TELA[0] - x0, cy * TELA[1] - y0
    img = Image.new('RGBA', (w, h), tuple(c.get('fundo', (18, 20, 26))) + (255,))
    d = ImageDraw.Draw(img)
    if 'numero' in c:
        f = fonte(h * c.get('altura_do_numero', 0.78) * _pulo(tl))
        brilho = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(brilho).text((mx, my), c['numero'], font=f, fill=VERMELHO + (255,), anchor='mm')
        img.alpha_composite(brilho.filter(ImageFilter.GaussianBlur(h * 0.05)))
        img.alpha_composite(brilho.filter(ImageFilter.GaussianBlur(h * 0.015)))
        d.text((mx, my), c['numero'], font=f, fill='white', anchor='mm')
    elif c.get('gabarito'):
        fw, fh = round(h * 0.82 * 0.75), round(h * 0.82)
        folha = Image.new('RGBA', (fw, fh), (250, 250, 246, 255))
        fd = ImageDraw.Draw(folha)
        fd.text((fw / 2, fh * 0.09), 'GABARITO', font=fonte(fh * 0.075), fill=(30, 34, 40), anchor='mm')
        r = fh * 0.028
        letras = 'ABCD'
        rng = np.random.default_rng(11)
        for i in range(10):
            y = fh * (0.2 + i * 0.075)
            fd.text((fw * 0.16, y), f'{i + 1}', font=fonte(fh * 0.04), fill=(60, 64, 70), anchor='mm')
            marcada = rng.integers(0, 4)
            for j, letra in enumerate(letras):
                x = fw * (0.32 + j * 0.16)
                fd.ellipse((x - r, y - r, x + r, y + r), outline=(60, 64, 70), width=max(2, round(r * 0.18)),
                           fill=(30, 34, 40) if j == marcada else None)
        img.alpha_composite(folha, (round(mx - fw / 2), round(my - fh / 2)))
    if c.get('mascara_escura') and fundo is not None:
        if '_mascara' not in c:
            c['_mascara'] = mascara_do_telao(fundo, (x0, y0, x1, y1), c.get('limiar', 50))
        if c['_mascara'] is not None:
            img.putalpha(c['_mascara'])
    tela.alpha_composite(img, (x0, y0))


def desenhar_carimbo(tela, c, tl=1.0):
    """Carimbo vermelho torto, que bate na tela."""
    f = fonte(c.get('tamanho', 0.12) * TELA[1] * _pulo(tl, 1.6, 0.12))
    texto = c['texto']
    l, t, r, b = f.getbbox(texto)
    pad = f.size * 0.25
    img = Image.new('RGBA', (round(r - l + 2 * pad), round(b - t + 2 * pad)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((4, 4, img.width - 5, img.height - 5), radius=round(pad * 0.6),
                        outline=VERMELHO + (255,), width=max(4, round(f.size * 0.09)))
    d.text((img.width / 2, img.height / 2), texto, font=f, fill=VERMELHO + (255,), anchor='mm')
    img = img.rotate(c.get('angulo', 12), resample=Image.BICUBIC, expand=True)
    tela.alpha_composite(img, (round(c['x'] * TELA[0] - img.width / 2), round(c['y'] * TELA[1] - img.height / 2)))


def desenhar_nota(tela, c, tl=1.0):
    """Nota escrita à mão com caneta vermelha: um zero que vai sendo desenhado ("duracao", 0,35 s),
    começando em cima e girando como a mão escreve, um pouco torto ("angulo"). "x" e "y" são o
    centro e "tamanho" é a altura do zero (frações da tela). Com "circulo": true, a caneta ainda
    faz uma volta maior em torno do zero."""
    dur = c.get('duracao', 0.35)
    k = bezier(CURVAS['ease out'], min(max(tl / dur, 0.0), 1.0)) if dur > 0 else 1.0
    if k <= 0:
        return
    alt = c.get('tamanho', 0.2) * TELA[1]
    larg = alt * 0.68
    grossura = max(3, round(alt * c.get('grossura', 0.085)))
    lado = round(alt * (1.9 if c.get('circulo') else 1.25))
    img = Image.new('RGBA', (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    meio = lado / 2
    caixa = (meio - larg / 2, meio - alt / 2, meio + larg / 2, meio + alt / 2)
    giro = 380 * min(k * (1.6 if c.get('circulo') else 1.0), 1.0)
    d.arc(caixa, start=-80 - giro, end=-80, fill=VERMELHO + (255,), width=grossura)
    if c.get('circulo') and k > 0.62:
        g2 = 360 * (k - 0.62) / 0.38
        r = alt * 0.85
        d.arc((meio - r * 0.95, meio - r * 0.8, meio + r * 0.95, meio + r * 0.8), start=-100 - g2, end=-100,
              fill=VERMELHO + (255,), width=max(3, round(grossura * 0.7)))
    img = img.rotate(c.get('angulo', -8), resample=Image.BICUBIC, expand=True)
    tela.alpha_composite(img, (round(c['x'] * TELA[0] - img.width / 2), round(c['y'] * TELA[1] - img.height / 2)))


def desenhar_xis(tela, c, tl=1.0):
    """X vermelho riscado em dois traços, com contorno branco."""
    lado = c.get('tamanho', 0.6) * TELA[1]
    cx, cy = c['x'] * TELA[0], c['y'] * TELA[1]
    larg = round(lado * 0.13)
    img = Image.new('RGBA', TELA, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    tracos = [((cx - lado / 2, cy - lado / 2), (cx + lado / 2, cy + lado / 2)),
              ((cx + lado / 2, cy - lado / 2), (cx - lado / 2, cy + lado / 2))]
    for j, ((ax, ay), (bx, by)) in enumerate(tracos):
        u = min(max((tl - j * 0.12) / 0.12, 0.0), 1.0)
        if u <= 0:
            continue
        ponta = (ax + (bx - ax) * u, ay + (by - ay) * u)
        d.line(((ax, ay), ponta), fill=(255, 255, 255, 255), width=larg + round(lado * 0.05))
    for j, ((ax, ay), (bx, by)) in enumerate(tracos):
        u = min(max((tl - j * 0.12) / 0.12, 0.0), 1.0)
        if u <= 0:
            continue
        ponta = (ax + (bx - ax) * u, ay + (by - ay) * u)
        d.line(((ax, ay), ponta), fill=VERMELHO + (255,), width=larg)
    tela.alpha_composite(img)


_VINHETA = {}


def efeito_lembranca(img):
    """Cara de lembrança: quase sem cor, tom de foto antiga e bordas escuras."""
    rgb = np.asarray(img.convert('RGB')).astype(np.float32)
    cinza = rgb.mean(axis=2, keepdims=True)
    rgb = 0.3 * rgb + 0.7 * cinza * np.array([1.12, 0.97, 0.78], np.float32)
    h, w = rgb.shape[:2]
    if (h, w) not in _VINHETA:
        yy, xx = np.mgrid[0:h, 0:w]
        dist = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
        _VINHETA[(h, w)] = np.clip(1.12 - 0.5 * dist, 0.3, 1).astype(np.float32)[..., None]
    rgb *= _VINHETA[(h, w)]
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))


def relampago(img, tl, c):
    """O clarão do relâmpago (camada "clarao"): a imagem fica quase branca nos instantes de
    c['claroes'] (segundos desde o começo da camada; o padrão são dois clarões rápidos), com
    c['forca'] de branco (0,55). Fora dos clarões, a imagem fica como está."""
    for a, b in c.get('claroes', [[0.0, 0.06], [0.13, 0.2]]):
        if a <= tl < b:
            branco = Image.new(img.mode, img.size, (255,) * len(img.getbands()))
            return Image.blend(img, branco, c.get('forca', 0.55))
    return img


ANIMADAS = {'xis', 'carimbo', 'nota', 'clarao'}


_HUD = {}
CORES_DO_HUD = {'branco': (255, 255, 255), 'vermelho': (255, 59, 48), 'verde': (52, 214, 90), 'amarelo': (255, 214, 0)}


def desenhar_hud(img, h):
    """O contador ou placar fixo na tela (como o placar do Custki): não anda com a câmera e fica
    por baixo só da legenda. h: {"texto": "10 h", "cor": "branco" | "vermelho" | "verde" | "amarelo",
    "x": 0.5, "y": 0.11, "tamanho": 0.052}; x e y são o meio da placa, em fração do vídeo."""
    chave = (h['texto'], h.get('cor', 'branco'), h.get('tamanho', 0.052), img.size)
    if chave not in _HUD:
        f = fonte(h.get('tamanho', 0.052) * img.size[1])
        e, s, d, b = f.getbbox(h['texto'])
        mx, my = round(f.size * 0.55), round(f.size * 0.32)
        placa = Image.new('RGBA', (d - e + 2 * mx, f.size + 2 * my), (0, 0, 0, 0))
        des = ImageDraw.Draw(placa)
        des.rounded_rectangle((0, 0, placa.width - 1, placa.height - 1), radius=placa.height // 2,
                              fill=(16, 16, 22, 215), outline=(255, 255, 255, 235), width=max(3, f.size // 14))
        des.text((placa.width / 2, placa.height / 2), h['texto'], font=f, anchor='mm',
                 fill=CORES_DO_HUD[h.get('cor', 'branco')] + (255,))
        _HUD[chave] = placa
    placa = _HUD[chave]
    img.paste(placa, (round(h.get('x', 0.5) * img.size[0] - placa.width / 2),
                      round(h.get('y', 0.11) * img.size[1] - placa.height / 2)), placa)


def eh_animada(c):
    return (c['tipo'] in ANIMADAS or 'quando' in c or (c['tipo'] == 'relogio' and 'ate' in c) or c.get('pulo')
            or (c['tipo'] == 'peca' and tem_movimento(c)))


def desenhar_camada(tela, fundo, pecas, c, tl=1.0, batidas=()):
    if c['tipo'] == 'peca':
        if tem_movimento(c):
            mistura = pecas_no_instante(c, tl)
            if len(mistura) == 1:
                colar_peca_em_movimento(tela, fundo, pecas, c, poses_do_quadro(c, tl, batidas), mistura[0][0])
            else:
                colar_peca_fundindo(tela, fundo, pecas, c, poses_do_quadro(c, tl, batidas), mistura)
        else:
            colar_peca(tela, fundo, pecas, c)
    elif c['tipo'] == 'ranking':
        desenhar_ranking(tela, c)
    elif c['tipo'] == 'titulo':
        desenhar_titulo(tela, c, tl)
    elif c['tipo'] == 'relogio':
        desenhar_relogio(tela, c, tl)
    elif c['tipo'] == 'tela':
        desenhar_tela(tela, c, tl, fundo)
    elif c['tipo'] == 'carimbo':
        desenhar_carimbo(tela, c, tl)
    elif c['tipo'] == 'xis':
        desenhar_xis(tela, c, tl)
    elif c['tipo'] == 'nota':
        desenhar_nota(tela, c, tl)
    elif c['tipo'] == 'clarao':
        tela.paste(relampago(tela, tl, c))
    else:
        raise ValueError(f"camada desconhecida: {c['tipo']}")


def grupos_das_camadas(pl):
    """Em que camada de profundidade fica cada camada do plano: "fundo" (o cenário, com a câmera
    da receita), "perto" (os personagens recortados, que andam mais que o cenário) ou "depois"
    (os clarões que vêm depois dos personagens e clareiam a imagem toda). None quando o plano não
    dá para separar sem mudar o que fica na frente: com "cartao", sem personagem, com
    "frente_abaixo_de" ou com outra camada depois do primeiro personagem (ela ficaria embaixo
    dele)."""
    camadas = pl.get('camadas', [])
    tipos = [c['tipo'] for c in camadas]
    if 'cartao' in pl or 'peca' not in tipos or any('frente_abaixo_de' in c for c in camadas):
        return None
    primeira = tipos.index('peca')
    if any(tp not in ('peca', 'clarao') for tp in tipos[primeira:]):
        return None
    return ['fundo' if i < primeira else 'perto' if tp == 'peca' else 'depois' for i, tp in enumerate(tipos)]


def montar_plano(pasta, pecas, pl, cor=None, profundidade=1.0):
    """A parte parada do plano (cenário e camadas fixas). As camadas animadas são desenhadas
    a cada quadro, por cima disto. cor: a parte "cor" do montagem.json; "saturacao" deixa as
    cores do cenário mais vivas (1 = como está; o plano pode ter a sua).
    profundidade: quantas vezes os personagens recortados andam o que o cenário anda (a parte
    "camera" do montagem.json; o plano pode ter a sua). Com mais de 1, os personagens ficam
    numa camada à parte ("perto"), que a câmera de perto (movimento.camera_de_perto) enquadra."""
    fundo = carregar_fundo(pasta, pl['fundo'])
    sat = pl.get('saturacao', (cor or {}).get('saturacao', 1.0))
    if sat != 1.0:
        fundo = ImageEnhance.Color(fundo.convert('RGB')).enhance(sat).convert('RGBA')
    if pl.get('desfoque'):
        fundo = fundo.filter(ImageFilter.GaussianBlur(pl['desfoque']))
    if pl.get('escurecer'):
        fundo = Image.eval(fundo.convert('RGB'), lambda v: int(v * (1 - pl['escurecer']))).convert('RGBA')
    tela = montar_cartao(fundo, pl['cartao']) if 'cartao' in pl else fundo.copy()
    camadas = pl.get('camadas', [])
    fator = pl.get('profundidade', profundidade)
    grupos = grupos_das_camadas(pl) if fator != 1 else None
    perto = Image.new('RGBA', TELA, (0, 0, 0, 0)) if grupos else None
    for i, c in enumerate(camadas):
        if not eh_animada(c):
            desenhar_camada(perto if grupos and grupos[i] == 'perto' else tela, fundo, pecas, c)
    st = {'parada': tela.convert('RGB'), 'fundo': fundo, 'animadas': [c for c in camadas if eh_animada(c)]}
    if grupos:
        st.update(perto=perto, profundidade=fator,
                  grupos=[g for c, g in zip(camadas, grupos) if eh_animada(c)])
    return st


def faixas_da_legenda(pal, cfg):
    """Uma imagem (largura do vídeo) por palavra, com a posição vertical dela.

    cfg (a parte "legenda" do montagem.json): "tamanho" (fração da altura da tela), "fonte"
    (um nome de FONTES), "caixa" ("alta" ou "baixa"), "borda" (a grossura do contorno, em
    fração do tamanho) e a posição: "linha_de_base" (onde fica o pé das letras, em fração da
    altura) ou, na legenda antiga, "altura" (o meio da faixa). "chaves": as palavras em
    vermelho."""
    tam = round(cfg.get('tamanho', 0.105) * H)
    f = ImageFont.truetype(FONTES[cfg.get('fonte', 'Inter Black')], max(8, tam))
    borda = round(tam * cfg.get('borda', 0.09))
    alt = round(tam * 2.2)
    if 'linha_de_base' in cfg:
        pe = round(alt * 0.68)
        ponto, ancora = (W / 2, pe), 'ms'
        y0 = round(cfg['linha_de_base'] * H) - pe
    else:
        ponto, ancora = (W / 2, alt / 2), 'mm'
        y0 = round(cfg.get('altura', 0.82) * H - alt / 2)
    caixa = cfg.get('caixa', 'alta')
    vermelho = marcar_chaves([p['texto'] for p in pal], cfg.get('chaves', []))
    faixas = []
    for p, v in zip(pal, vermelho):
        img = Image.new('RGBA', (W, alt), (0, 0, 0, 0))
        ImageDraw.Draw(img).text(ponto, texto_na_tela(p['texto'], caixa), font=f,
                                 fill=VERMELHO if v else 'white', anchor=ancora,
                                 stroke_width=borda, stroke_fill='black')
        faixas.append(img)
    return faixas, y0


def vhs(img, semente):
    """Cara de fita rebobinando: cores separadas, linhas, faixas tremidas e o símbolo ◀◀."""
    a = np.asarray(img).astype(np.int16)
    rng = np.random.default_rng(semente)
    sa = a.copy()
    sa[:, :, 0] = np.roll(a[:, :, 0], 9, axis=1)
    sa[:, :, 2] = np.roll(a[:, :, 2], -9, axis=1)
    for _ in range(5):
        y = rng.integers(0, a.shape[0] - 40)
        alt = rng.integers(8, 40)
        sa[y:y + alt] = np.roll(sa[y:y + alt], rng.integers(-60, 60), axis=1)
    sa[::3] = (sa[::3] * 0.78).astype(np.int16)
    sa = sa * 0.9 + rng.normal(0, 10, sa.shape)
    out = Image.fromarray(np.clip(sa, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    x, y, lado = W * 0.05, H * 0.08, H * 0.07
    for k in range(2):
        x0 = x + k * lado * 0.85
        d.polygon([(x0, y + lado / 2), (x0 + lado * 0.85, y), (x0 + lado * 0.85, y + lado)], fill='white',
                  outline='black')
    return out


class Video:
    """Desenha o quadro de cada instante: plano, zoom, camadas animadas, rebobinar e legenda."""

    def __init__(self, m, tempos, stills, pecas, inicios_camadas, janelas, faixas, y0, batidas=None):
        self.m, self.tempos, self.stills, self.pecas = m, tempos, stills, pecas
        self.inicios_camadas, self.janelas, self.faixas, self.y0 = inicios_camadas, janelas, faixas, y0
        self.batidas = batidas or [[] for _ in tempos]

    def imagem(self, t):
        tempos = self.tempos
        k = next(i for i, (a, b) in enumerate(tempos) if t < b or i == len(tempos) - 1)
        pl, (a, b) = self.m['planos'][k], tempos[k]
        rb = pl.get('rebobinar')
        if rb and t - a < rb.get('duracao', 1.0):
            antes = self.imagem(tempo_rebobinado(t, a, rb.get('duracao', 1.0), rb.get('de', 6.0)))
            return vhs(antes, int(t * 30))  # o chiado muda 30 vezes por segundo, em 30 ou 60 quadros
        st = self.stills[k]
        a_zoom = a + (rb.get('duracao', 1.0) if rb else 0)
        cam = self.m.get('camera', {})
        if PROPORCAO is not None and 'foco' in pl:  # Shorts: onde fica o meio do recorte vertical
            pl = dict(pl, centro=(pl['foco'], pl.get('centro', (0.5, 0.5))[1]))
        z, cx, cy = camera_no_instante(pl, cam, t - a_zoom, b - a_zoom, k)
        if 'perto' in st:
            img = self.com_profundidade(k, st, t, (z, cx, cy),
                                        camera_de_perto(pl, cam, t - a_zoom, b - a_zoom, k, st['profundidade']))
        else:
            if st['animadas']:
                tela = st['parada'].convert('RGBA')
                self.desenhar_animadas(k, st, tela, t)
                base = tela.convert('RGB')
            else:
                base = st['parada']
            img = base.resize((W, H), Image.BICUBIC, box=janela_do_zoom(TELA[0], TELA[1], z, cx, cy, PROPORCAO))
        if pl.get('efeito') == 'lembranca':
            img = efeito_lembranca(img)
        tremor = pl.get('tremor')
        if tremor and t - a < tremor:
            rng = np.random.default_rng(int(t * 30))  # o tremor pula 30 vezes por segundo, em 30 ou 60 quadros
            forca = 1 - (t - a) / tremor
            img = img.transform((W, H), Image.AFFINE, (1, 0, rng.uniform(-14, 14) * forca, 0, 1,
                                                      rng.uniform(-10, 10) * forca), Image.BICUBIC)
        return img

    def desenhar_animadas(self, k, st, tela, t, grupo=None):
        """Desenha em tela as camadas animadas do corte k no instante t (só as do grupo, se for
        dado: "fundo", "perto" ou "depois")."""
        grupos = st.get('grupos')
        for j, (c, inicio) in enumerate(zip(st['animadas'], self.inicios_camadas[k])):
            if grupo is not None and grupos[j] != grupo:
                continue
            tl = t - inicio
            if tl < 0 and c['tipo'] not in ('relogio',):
                continue
            desenhar_camada(tela, st['fundo'], self.pecas, c, tl, [b - inicio for b in self.batidas[k]])

    def com_profundidade(self, k, st, t, camera, camera_perto):
        """O quadro com profundidade: o cenário com a câmera da receita, os personagens com a
        câmera de perto, por cima, e os clarões que vêm depois deles na imagem toda."""
        grupos = st['grupos']
        fundo = st['parada']
        if 'fundo' in grupos:
            fundo = fundo.convert('RGBA')
            self.desenhar_animadas(k, st, fundo, t, 'fundo')
            fundo = fundo.convert('RGB')
        perto = st['perto']
        if 'perto' in grupos:
            perto = perto.copy()
            self.desenhar_animadas(k, st, perto, t, 'perto')
        img = fundo.resize((W, H), Image.BICUBIC, box=janela_do_zoom(TELA[0], TELA[1], *camera, PROPORCAO))
        if perto.getbbox():
            frente = perto.resize((W, H), Image.BICUBIC, box=janela_do_zoom(TELA[0], TELA[1], *camera_perto, PROPORCAO))
            img = Image.alpha_composite(img.convert('RGBA'), frente).convert('RGB')
        if 'depois' in grupos:
            self.desenhar_animadas(k, st, img, t, 'depois')
        return img

    def quadro(self, t):
        img = self.imagem(t)
        k = next(i for i, (_, b) in enumerate(self.tempos) if t < b or i == len(self.tempos) - 1)
        for h in self.m['planos'][k].get('hud', []):
            desenhar_hud(img, h)
        for (ini, fim), faixa in zip(self.janelas, self.faixas):
            if ini <= t < fim:
                img.paste(faixa, (0, self.y0), faixa)
                break
        return img


def inicios_das_camadas(m, stills, tempos, pal, inicios):
    """Instante em que cada camada animada começa: o começo do plano, um número de segundos
    depois dele ("quando": 0.5) ou a palavra da linha ("quando": "não tem")."""
    saida = []
    limites = inicios + [len(pal)]
    for k, st in enumerate(stills):
        lista = []
        for c in st['animadas']:
            q = c.get('quando', 0.0)
            if isinstance(q, str):
                t = instante_da_palavra(pal, q, limites[k], limites[k + 1], c.get('no_fim', False))
                if t is None:
                    raise SystemExit(f'plano {k + 1}: não achei "{q}" na linha')
                lista.append(t + c.get('atraso', 0.0))
            else:
                lista.append(tempos[k][0] + float(q) + c.get('atraso', 0.0))
        saida.append(lista)
    return saida


def resolver_acoes(stills, tempos, pal, inicios, inicios_camadas):
    """As ações das peças ("acoes": [{"tipo": "pulinho", "quando": "Duda"}]) ganham "em": os
    segundos desde o começo da camada. "quando" é uma palavra ou frase da linha (com
    "no_fim": true, o fim dela), ou segundos desde o começo do plano; "atraso" soma segundos.
    Depois, confere se as curvas e as ações
    existem, para o erro aparecer antes de montar o vídeo."""
    limites = inicios + [len(pal)]
    for k, st in enumerate(stills):
        for j, c in enumerate(st['animadas']):
            if c['tipo'] != 'peca' or not tem_movimento(c):
                continue
            resolvidas = {}
            for campo in ('acoes', 'trocas'):
                novas = []
                for a in c.get(campo, []):
                    q = a.get('quando')
                    if q is None:
                        novas.append(dict(a, em=a.get('em', 0.0)))
                        continue
                    if isinstance(q, str):
                        t = instante_da_palavra(pal, q, limites[k], limites[k + 1], a.get('no_fim', False))
                        if t is None:
                            raise SystemExit(f'plano {k + 1}: não achei "{q}" na linha')
                    else:
                        t = tempos[k][0] + float(q)
                    novas.append(dict(a, em=t + a.get('atraso', 0.0) - inicios_camadas[k][j]))
                resolvidas[campo] = novas
            st['animadas'][j] = c = dict(c, **resolvidas)
            try:
                for tl in (0.0, 0.5, 1.0, 5.0):
                    pose(c, tl, [0.2])
            except (ValueError, KeyError) as erro:
                raise SystemExit(f'plano {k + 1}, peça {c["peca"]}: {erro}')


def batidas_dos_planos(linhas, pal, inicios):
    """Para cada plano, os instantes dos pulinhos da fala: as palavras da linha, menos as que
    estão entre aspas (quando quem fala é outro personagem)."""
    limites = inicios + [len(pal)]
    saida = []
    for k, linha in enumerate(linhas):
        aspas = set()
        for p0, p1 in palavras_entre_aspas(linha['narracao']):
            aspas.update(range(limites[k] + p0, limites[k] + p1 + 1))
        saida.append(batidas_da_fala([pal[i]['ini'] for i in range(limites[k], limites[k + 1]) if i not in aspas]))
    return saida


# O que só acontece no começo da linha e não se repete no segundo corte dela.
SO_NO_COMECO_DA_LINHA = ('rebobinar', 'tremor')


def dividir_planos(planos_, pal, inicios):
    """Os cortes do vídeo: um por linha do roteiro ou, quando o plano tem "divide", dois:
    "divide": {"em": "a única", "antes": {...}, "depois": {...}}. O segundo corte entra na
    palavra (ou expressão) "em" da própria linha, depois da primeira palavra; "antes" e "depois"
    trocam o que muda em cada metade ("zoom", "centro", "camadas", "fundo"...), e o resto vem do
    plano. O segundo corte não repete o "rebobinar" nem o "tremor" do começo da linha. Só o vídeo
    muda: o som continua por linha (montar_som). Devolve (planos, primeira palavra de cada um,
    linha de cada um)."""
    limites = inicios + [len(pal)]
    textos = [p['texto'] for p in pal]
    saida, ini, linha = [], [], []
    for k, pl in enumerate(planos_):
        base = {c: v for c, v in pl.items() if c != 'divide'}
        d = pl.get('divide')
        if not d:
            saida.append(pl if 'divide' not in pl else base)
            ini.append(inicios[k])
            linha.append(k)
            continue
        i = primeira_palavra_com(textos, d['em'], desde=limites[k] + 1, ate=limites[k + 1])
        if i is None:
            raise SystemExit(f'plano {k + 1}: não achei "{d["em"]}" na linha, depois da primeira palavra (divide)')
        segunda = {c: v for c, v in base.items() if c not in SO_NO_COMECO_DA_LINHA}
        saida += [{**base, **d.get('antes', {})}, {**segunda, **d.get('depois', {})}]
        ini += [inicios[k], i]
        linha += [k, k]
    return saida, ini, linha


def batidas_dos_cortes(batidas_das_linhas, linha_do_corte, tempos):
    """Os pulinhos da fala de cada corte: os da linha dele que caem dentro do corte."""
    return [[b for b in batidas_das_linhas[linha_do_corte[k]] if a <= b < fim]
            for k, (a, fim) in enumerate(tempos)]


# ---------- tudo junto ----------

def pastas_das_pecas(m):
    """De onde saem as peças recortadas: as imagens oficiais do avatar e as pastas de "folhas" do
    montagem.json (caminhos a partir da raiz do repositório), com as folhas de outros personagens,
    como a da aluna do vídeo 01. Os nomes das peças estão no FOLHAS do avatar_pecas.py."""
    return [os.path.join(RAIZ, 'producao', 'avatar', 'oficial')] + [os.path.join(RAIZ, f) for f in m.get('folhas', [])]


def linhas_dos_trechos(texto, m):
    """As linhas do roteiro que o teste monta, na ordem: as `linhas` primeiras de cada bloco de
    m['trechos'] ([{"bloco": "0:00 · Gancho do futuro", "linhas": 17}, ...]), para um trecho que
    pega mais de um bloco, ou as de m['bloco'] (o jeito de um bloco só)."""
    todas, saida = ler_linhas(texto), []
    if m.get('linhas_do_roteiro'):  # [de, até], contando do 1 no roteiro inteiro (um bloco da narração)
        de, ate = m['linhas_do_roteiro']
        return todas[de - 1:ate]
    trechos = m.get('trechos') or [{'bloco': m['bloco'], 'linhas': m['linhas']}]
    for t in trechos:
        do_bloco = [x for x in todas if x['bloco'] == t['bloco']]
        if len(do_bloco) < t['linhas']:
            raise SystemExit(f"o bloco \"{t['bloco']}\" tem {len(do_bloco)} linhas, e o teste pede {t['linhas']}")
        saida += do_bloco[:t['linhas']]
    return saida


def main():
    global QPS
    p = argparse.ArgumentParser(description="Monta um vídeo de teste (B') de um trecho do roteiro.")
    p.add_argument('pasta')
    p.add_argument('--pecas', help='pasta com as peças (saída do avatar_pecas.py)')
    p.add_argument('--previa', action='store_true', help='só um quadro de cada plano, em PASTA/previa/')
    p.add_argument('--json', default='montagem.json', help='o arquivo da montagem, dentro da PASTA')
    p.add_argument('--qps', type=int, default=30,
                   help='quadros por segundo (padrão 30; 60 para a versão final de postar)')
    p.add_argument('--crf', type=int, default=20, help='qualidade do vídeo no libx264 (menor = melhor; padrão 20)')
    a = p.parse_args()
    QPS = a.qps
    pasta = os.path.abspath(a.pasta)
    with open(os.path.join(pasta, a.json), encoding='utf-8') as f:
        m = json.load(f)
    while 'base' in m:  # a receita do canal (cerebro/modelo/montagem-base.json), com o vídeo por cima
        base = m.pop('base')  # a receita dos Shorts tem a do canal como base, e assim por diante
        with open(os.path.join(RAIZ, base), encoding='utf-8') as f:
            m = juntar_com_base(json.load(f), m)
    global W, H, PROPORCAO, TELA
    if m.get('formato') == 'vertical':  # Shorts: 1080 x 1920
        W, H = 1080, 1920
        if m.get('imagens_em_pe'):  # as imagens já vêm em pé (9:16) e entram inteiras, sem recorte
            TELA = TELA_EM_PE
        else:  # o jeito antigo: um recorte 9:16 de cada imagem deitada (reprovado no trailer)
            PROPORCAO = W / H
    with open(os.path.join(RAIZ, m['roteiro']), encoding='utf-8') as f:
        linhas = linhas_dos_trechos(f.read(), m)
    if len(linhas) != len(m['planos']):
        raise SystemExit(f"o trecho tem {len(linhas)} linhas e a montagem, {len(m['planos'])} planos")

    with tempfile.TemporaryDirectory() as tmp:
        pecas = a.pecas
        if not pecas:
            pecas = os.path.join(tmp, 'pecas')
            subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'avatar_pecas.py'),
                            *pastas_das_pecas(m), pecas], check=True)

        avisos_da_voz = []
        voz, pal, inicios, fator = preparar_narracao(pasta, m['narracao'],
                                                     [x['narracao'] for x in linhas], tmp, avisos_da_voz)
        for av in avisos_da_voz:
            print('aviso:', av)
        total = pal[-1]['fim'] + m.get('final', 1.2)
        tempos = planos([pal[i]['ini'] for i in inicios], total, qps=QPS)  # um por linha: o som
        # os cortes do vídeo: um por linha, ou dois na linha com "divide"
        cortes, inicios_v, linha_v = dividir_planos(m['planos'], pal, inicios)
        mv = dict(m, planos=cortes)
        tempos_v = planos([pal[i]['ini'] for i in inicios_v], total, qps=QPS)
        janelas = janelas_da_legenda(pal)
        faixas, y0 = faixas_da_legenda(pal, m.get('legenda', {}))
        stills = [montar_plano(pasta, pecas, pl, m.get('cor'), m.get('camera', {}).get('profundidade', 1.0))
                  for pl in cortes]
        inicios_camadas = inicios_das_camadas(mv, stills, tempos_v, pal, inicios_v)
        resolver_acoes(stills, tempos_v, pal, inicios_v, inicios_camadas)
        video = Video(mv, tempos_v, stills, pecas, inicios_camadas, janelas, faixas, y0,
                      batidas_dos_cortes(batidas_dos_planos(linhas, pal, inicios), linha_v, tempos_v))

        if a.previa:
            nome_previa = 'previa' if a.json == 'montagem.json' else 'previa-' + os.path.splitext(a.json)[0]
            os.makedirs(os.path.join(pasta, nome_previa), exist_ok=True)
            for k, (ini, fim) in enumerate(tempos_v):
                extra = [('r', ini + 0.5 * cortes[k]['rebobinar'].get('duracao', 1.0))] \
                    if 'rebobinar' in cortes[k] else []
                for nome, t in [('a', ini + 0.6 * (fim - ini)), ('b', fim - 0.04)] + extra:
                    video.quadro(t).save(os.path.join(pasta, nome_previa, f'plano-{k + 1:02d}{nome}.jpg'),
                                         quality=85)
            print('prévia em', os.path.join(pasta, nome_previa))
            return

        mistura, paradas, avisos, medido = montar_som(pasta, m, linhas, voz, pal, inicios, tempos, total)
        bruto, final = os.path.join(tmp, 'mistura.wav'), os.path.join(tmp, 'final.wav')
        sf.write(bruto, mistura, SR, subtype='FLOAT')
        normalizar(bruto, final)

        saida = os.path.join(pasta, m.get('saida', 'teste.mp4'))
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                               '-s', f'{W}x{H}', '-r', str(QPS), '-i', '-', '-i', final,
                               '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium',
                               '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                               '-shortest', '-movflags', '+faststart', saida], stdin=subprocess.PIPE)
        for i in range(int(math.ceil(total * QPS))):
            ff.stdin.write(video.quadro(i / QPS).tobytes())
        ff.stdin.close()
        if ff.wait() != 0:
            raise SystemExit('o ffmpeg falhou')

    fala = pal[-1]['fim'] - pal[0]['ini']
    duracoes = [b - a for a, b in tempos_v]
    # o que o ferramentas/conferir_padrao.py compara com os alvos do canal (cerebro/modelo/alvos.json)
    medidas = {'video': os.path.basename(saida), 'duracao_s': round(total, 2), 'cortes': len(tempos_v),
               'cortes_por_minuto': round(len(tempos_v) / total * 60, 1),
               'plano_mediano_s': round(float(np.median(duracoes)), 2),
               'plano_mais_curto_s': round(min(duracoes), 2), 'plano_mais_longo_s': round(max(duracoes), 2),
               'palavras_por_minuto': round(len(pal) / fala * 60), 'ritmo_da_voz': round(fator, 3),
               'musica_abaixo_da_voz_db': round(medido, 1), 'lufs': round(lufs(saida), 1)}
    with open(os.path.splitext(saida)[0] + '-medidas.json', 'w', encoding='utf-8') as f:
        f.write(json.dumps(medidas, ensure_ascii=False, indent=2) + '\n')
    print(f'vídeo: {saida}')
    print(f'duração {total:.1f} s | {len(pal)} palavras em {fala:.1f} s = {medidas["palavras_por_minuto"]} '
          f'palavras por minuto (ritmo da voz x{fator:.3f})')
    print(f'{len(tempos_v)} planos = {len(tempos_v) / total * 60:.0f} cortes por minuto | plano mediano '
          f'{medidas["plano_mediano_s"]:.1f} s, mais curto {min(duracoes):.1f} s, mais longo {max(duracoes):.1f} s')
    print(f'música {medido:.1f} dB abaixo da voz | paradas da música: '
          + (', '.join(f'{x:.1f}–{y:.1f} s' for x, y in paradas) or 'nenhuma'))
    print(f'volume final: {medidas["lufs"]:.1f} LUFS')
    print('confira o padrão do canal: python3 -I ferramentas/conferir_padrao.py ' + os.path.relpath(saida, RAIZ))
    limites_v = inicios_v + [len(pal)]
    for k, (ini, fim) in enumerate(tempos_v):
        texto = ' '.join(p['texto'] for p in pal[limites_v[k]:limites_v[k + 1]])
        print(f'  plano {k + 1} (linha {linha_v[k] + 1}): {ini:5.2f}–{fim:5.2f} s  {texto[:60]}')
    for av in avisos:
        print('aviso:', av)


if __name__ == '__main__':
    main()
