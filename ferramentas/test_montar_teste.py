# Testes do montar_teste.py que não precisam de narração nem de vídeo.
# Rode com: python3 -I -m pytest -q ferramentas/test_montar_teste.py
import os

import numpy as np
import pytest
from PIL import Image

from montar_teste import (H, RAIZ, TELA, colar_peca_fundindo, desenhar_nota, desenhar_tela, desenhar_titulo,
                          faixas_da_legenda,
                          Video, grupos_das_camadas, montar_plano, pastas_das_pecas)


def _saturacao(img):
    return float(np.asarray(img.convert('HSV'))[..., 1].mean())


def test_saturacao_do_cenario(tmp_path):
    Image.new('RGB', (64, 36), (200, 120, 100)).save(tmp_path / 'f.png')
    pasta = str(tmp_path)
    como_esta = montar_plano(pasta, None, {'fundo': 'f.png'})
    mais_viva = montar_plano(pasta, None, {'fundo': 'f.png'}, {'saturacao': 1.5})
    plano_manda = montar_plano(pasta, None, {'fundo': 'f.png', 'saturacao': 1.0}, {'saturacao': 1.5})
    assert _saturacao(mais_viva['parada']) > _saturacao(como_esta['parada']) + 20
    assert _saturacao(plano_manda['parada']) == pytest.approx(_saturacao(como_esta['parada']))


def _vermelhos(img):
    a = np.asarray(img.convert('RGB')).astype(int)
    return int(((a[..., 0] > 180) & (a[..., 1] < 90) & (a[..., 2] < 90)).sum())


def test_nota_vai_sendo_escrita():
    c = {'tipo': 'nota', 'x': 0.5, 'y': 0.5, 'tamanho': 0.2, 'duracao': 0.4}
    contagens = []
    for tl in (-0.1, 0.0, 0.1, 0.2, 0.4, 1.0):
        tela = Image.new('RGBA', TELA, (255, 255, 255, 255))
        desenhar_nota(tela, c, tl)
        contagens.append(_vermelhos(tela))
    assert contagens[0] == contagens[1] == 0
    assert contagens[2] < contagens[3] < contagens[4]
    assert contagens[4] == contagens[5] > 0


def test_fusao_de_duas_pecas_no_meio_fica_misturada(tmp_path):
    Image.new('RGBA', (40, 80), (255, 0, 0, 255)).save(tmp_path / 'a.png')
    Image.new('RGBA', (40, 80), (0, 0, 255, 255)).save(tmp_path / 'b.png')
    c = {'tipo': 'peca', 'peca': 'a', 'x': 0.5, 'base': 0.9, 'altura': 0.5, 'obturador': 0}
    pose = {'x': 0.5, 'base': 0.9, 'altura': 0.5, 'angulo': 0.0, 'esticar': 1.0, 'sobe': 0.0, 'lx': 1.0}
    tela = Image.new('RGBA', TELA, (0, 0, 0, 255))
    colar_peca_fundindo(tela, None, str(tmp_path), c, [pose], [('a', 0.5), ('b', 0.5)])
    r, g, b, _ = tela.getpixel((TELA[0] // 2, round(0.65 * TELA[1])))
    assert abs(r - 128) < 6 and g < 6 and abs(b - 128) < 6


def _telao(cinza):
    """Um cenário claro com um telão cinza-escuro no meio (como o da cena 3, que é cinza 55) e
    uma sombra mais escura num canto dele (lá, só um pedacinho passa de 50)."""
    fundo = Image.new('RGBA', TELA, (120, 170, 230, 255))
    fundo.paste((cinza, cinza, cinza, 255), (TELA[0] // 4, TELA[1] // 4, 3 * TELA[0] // 4, 3 * TELA[1] // 4))
    fundo.paste((40, 40, 40, 255), (TELA[0] // 4, TELA[1] // 4, TELA[0] // 4 + 60, TELA[1] // 4 + 60))
    return fundo


def _tem_numero(tela):
    meio = tela.crop((TELA[0] * 3 // 8, TELA[1] * 3 // 8, TELA[0] * 5 // 8, TELA[1] * 5 // 8))
    return _vermelhos(meio) + int((np.asarray(meio.convert('L')) > 240).sum()) > 1000


def test_numero_no_telao_mais_claro_aparece_com_o_limiar_certo():
    fundo = _telao(55)
    c = {'tipo': 'tela', 'numero': '10', 'caixa': [0.25, 0.25, 0.75, 0.75], 'mascara_escura': True}
    sem_limiar = fundo.copy()
    desenhar_tela(sem_limiar, dict(c), 1.0, fundo)
    com_limiar = fundo.copy()
    desenhar_tela(com_limiar, dict(c, limiar=65), 1.0, fundo)
    assert not _tem_numero(sem_limiar)
    assert _tem_numero(com_limiar)


def test_titulo_sem_contorno_nem_sombra_nao_tem_preto():
    c = {'tipo': 'titulo', 'texto': 'FESTA', 'x': 0.5, 'y': 0.5, 'tamanho': 0.2, 'cor': [30, 100, 220]}
    com = Image.new('RGBA', TELA, (250, 240, 180, 255))
    desenhar_titulo(com, c)
    sem = Image.new('RGBA', TELA, (250, 240, 180, 255))
    desenhar_titulo(sem, dict(c, contorno=[255, 255, 255], sombra=False))
    pretos = lambda img: int((np.asarray(img.convert('L')) < 40).sum())
    assert pretos(com) > 1000
    assert pretos(sem) == 0


def test_pecas_de_outras_pastas_entram_na_lista():
    assert pastas_das_pecas({}) == [os.path.join(RAIZ, 'producao', 'avatar', 'oficial')]
    assert pastas_das_pecas({'folhas': ['roteiros/01-zero-vira-zumbi/imagens']}) == [
        os.path.join(RAIZ, 'producao', 'avatar', 'oficial'),
        os.path.join(RAIZ, 'roteiros/01-zero-vira-zumbi/imagens')]


def test_ponto_mais_quieto_acha_o_silencio_entre_as_palavras():
    from montar_teste import SR, ponto_mais_quieto
    t = np.arange(int(0.6 * SR)) / SR
    y = 0.5 * np.sin(2 * np.pi * 220 * t)
    y[int(0.40 * SR):int(0.43 * SR)] = 0.0
    k = ponto_mais_quieto(y, 0.2, 0.55)
    assert int(0.40 * SR) <= k <= int(0.43 * SR)


def test_abrir_pausa_poe_silencio_com_a_voz_sumindo_aos_poucos():
    from montar_teste import SR, abrir_pausa
    y = np.ones(SR)
    k = SR // 2
    z = abrir_pausa(y, k, 0.25)
    assert len(z) == len(y) + int(0.25 * SR)
    assert np.all(z[k:k + int(0.25 * SR)] == 0)
    assert z[k - 1] < 0.01 and z[k - int(0.02 * SR) - 1] == 1.0
    assert z[k + int(0.25 * SR)] < 0.01 and z[-1] == 1.0


def _palavras(texto, ini, passo, gap_depois=None):
    pal, t = [], ini
    for i, w in enumerate(texto.split()):
        pal.append({'texto': w, 'ini': t, 'fim': t + passo})
        t += passo + (gap_depois[1] if gap_depois and i == gap_depois[0] else 0.0)
    return pal


def test_fator_do_ritmo_acelera_a_voz_lenta_e_freia_a_rapida():
    from montar_teste import fator_do_ritmo
    # 10 palavras de 2 sílabas em 4 s: 5 sílabas por segundo; a meta 7 acelera (7 / 5 = 1,4, limitado a 1,25)
    lenta = _palavras(' '.join(['casa'] * 10), 0.0, 0.4)
    assert fator_do_ritmo(lenta, {'silabas_por_segundo': 7.0}) == pytest.approx(1.25)
    # 7 sílabas por segundo: não mexe
    certa = _palavras(' '.join(['casa'] * 7), 0.0, 2 / 7)
    assert fator_do_ritmo(certa, {'silabas_por_segundo': 7.0}) == pytest.approx(1.0)
    # 7,7 sílabas por segundo: freia um pouco (7 / 7,7)
    rapida = _palavras(' '.join(['casa'] * 7), 0.0, 2 / 7.7)
    assert fator_do_ritmo(rapida, {'silabas_por_segundo': 7.0}) == pytest.approx(7 / 7.7)


def test_fator_do_ritmo_nao_conta_as_pausas_longas():
    from montar_teste import fator_do_ritmo
    # 7 sílabas por segundo falando, com uma pausa de 1 s no meio: continua 1,0
    pal = _palavras(' '.join(['casa'] * 7), 0.0, 2 / 7, gap_depois=(3, 1.0))
    assert fator_do_ritmo(pal, {'silabas_por_segundo': 7.0}) == pytest.approx(1.0)
    # pelo jeito antigo (palavras por minuto), a pausa conta
    assert fator_do_ritmo(pal, {'ppm': 230}) != pytest.approx(1.0)


# ---------- o trecho que pega dois blocos do roteiro (o primeiro minuto) ----------

def _gravacao(pasta, nome, palavras, dur):
    """Uma gravação de mentira: um tom de `dur` segundos e o alinhamento por letra, no formato da
    ElevenLabs, com as palavras (texto, início, fim)."""
    import json
    import soundfile as sf
    from montar_teste import SR
    t = np.arange(int(dur * SR)) / SR
    sf.write(os.path.join(pasta, nome + '.wav'), 0.3 * np.sin(2 * np.pi * 200 * t), SR)
    car, ini, fim = [], [], []
    for k, (w, a, b) in enumerate(palavras):
        if k:
            car.append(' ')
            ini.append(a)
            fim.append(a)
        passo = (b - a) / len(w)
        for j, c in enumerate(w):
            car.append(c)
            ini.append(a + j * passo)
            fim.append(a + (j + 1) * passo)
    with open(os.path.join(pasta, nome + '.json'), 'w', encoding='utf-8') as f:
        json.dump({'characters': car, 'character_start_times_seconds': ini,
                   'character_end_times_seconds': fim}, f)


def test_duas_gravacoes_viram_uma_com_os_tempos_seguidos(tmp_path):
    from montar_teste import SR, ler_gravacoes
    _gravacao(tmp_path, 'a', [('Nesta', 0.1, 0.5), ('cidade.', 0.6, 1.1)], 1.5)
    _gravacao(tmp_path, 'b', [('Primeiro,', 0.05, 0.6)], 1.0)
    y, pal = ler_gravacoes(str(tmp_path), {'audio': ['a.wav', 'b.wav'],
                                           'alinhamento': ['a.json', 'b.json'], 'entre_gravacoes': 0.5})
    assert len(y) == int(1.5 * SR) + int(0.5 * SR) + int(1.0 * SR)
    assert [p['texto'] for p in pal] == ['Nesta', 'cidade.', 'Primeiro,']
    # os tempos da primeira gravação não mudam
    so_a = ler_gravacoes(str(tmp_path), {'audio': 'a.wav', 'alinhamento': 'a.json'})[1]
    assert [(p['ini'], p['fim']) for p in pal[:2]] == [(p['ini'], p['fim']) for p in so_a]
    # a segunda gravação começa depois da primeira inteira e do silêncio entre as duas
    assert pal[2]['ini'] == pytest.approx(1.5 + 0.5 + 0.05, abs=1e-3)
    assert np.all(y[int(1.5 * SR) + 10:int(2.0 * SR) - 10] == 0)


def test_uma_gravacao_so_continua_como_antes(tmp_path):
    from montar_teste import ler_gravacoes
    _gravacao(tmp_path, 'a', [('Nesta', 0.1, 0.5)], 1.0)
    y, pal = ler_gravacoes(str(tmp_path), {'audio': 'a.wav', 'alinhamento': 'a.json'})
    assert [p['texto'] for p in pal] == ['Nesta'] and pal[0]['ini'] == pytest.approx(0.1)


def test_silenciar_zera_o_trecho_sem_estalo_e_sem_mudar_o_tamanho():
    from montar_teste import SR, silenciar_trechos
    y = np.ones(SR)
    z = silenciar_trechos(y, [(0.2, 0.5)], fade=0.01)
    assert len(z) == len(y) and np.all(y == 1)  # o original não muda
    assert np.all(z[int(0.21 * SR) + 1:int(0.49 * SR) - 1] == 0)
    assert np.all(z[:int(0.2 * SR)] == 1) and np.all(z[int(0.5 * SR) + 1:] == 1)
    # a voz some e volta aos poucos, dentro do trecho: nenhum degrau
    assert np.abs(np.diff(z)).max() < 0.01


def test_silenciar_vale_so_para_a_gravacao_pedida(tmp_path):
    from montar_teste import SR, ler_gravacoes
    _gravacao(tmp_path, 'a', [('Nesta', 0.1, 0.5)], 1.5)
    _gravacao(tmp_path, 'b', [('Primeiro,', 0.05, 0.6)], 1.0)
    cfg = {'audio': ['a.wav', 'b.wav'], 'alinhamento': ['a.json', 'b.json'], 'entre_gravacoes': 0.5}
    y0, pal0 = ler_gravacoes(str(tmp_path), cfg)
    y, pal = ler_gravacoes(str(tmp_path), dict(cfg, silenciar=[{'gravacao': 2, 'de': 0.2, 'ate': 0.4}]))
    assert len(y) == len(y0) and pal == pal0  # os tempos das palavras não mudam
    comeco_b = int(2.0 * SR)
    assert np.all(y[comeco_b + int(0.22 * SR):comeco_b + int(0.38 * SR)] == 0)
    assert np.array_equal(y[:comeco_b], y0[:comeco_b])  # a primeira gravação fica igual
    # sem "gravacao", vale a primeira
    y1, _ = ler_gravacoes(str(tmp_path), dict(cfg, silenciar=[{'de': 0.2, 'ate': 0.4}]))
    assert np.all(y1[int(0.22 * SR):int(0.38 * SR)] == 0) and np.array_equal(y1[comeco_b:], y0[comeco_b:])


ROTEIRO_DE_DOIS_BLOCOS = """## Parte 1

### 0:00 · Gancho

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
| 0:00 | Um. | a | |
| 0:01 | Dois. | b | |

### 0:05 · Mundo

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
| 0:05 | Três. | c | |
| 0:06 | Quatro. | d | |
"""


def test_linhas_de_dois_blocos_seguidos():
    from montar_teste import linhas_dos_trechos
    m = {'trechos': [{'bloco': '0:00 · Gancho', 'linhas': 2}, {'bloco': '0:05 · Mundo', 'linhas': 1}]}
    assert [x['narracao'] for x in linhas_dos_trechos(ROTEIRO_DE_DOIS_BLOCOS, m)] == ['Um.', 'Dois.', 'Três.']
    # o jeito antigo, com um bloco só
    antigo = {'bloco': '0:05 · Mundo', 'linhas': 2}
    assert [x['narracao'] for x in linhas_dos_trechos(ROTEIRO_DE_DOIS_BLOCOS, antigo)] == ['Três.', 'Quatro.']
    # pedir mais linhas do que o bloco tem é erro, com o nome do bloco
    with pytest.raises(SystemExit, match='Mundo'):
        linhas_dos_trechos(ROTEIRO_DE_DOIS_BLOCOS, {'trechos': [{'bloco': '0:05 · Mundo', 'linhas': 3}]})


def test_trovao_tem_estalo_e_ronco_grave_que_passa_do_fim_da_linha():
    from montar_teste import EFEITOS, SR
    e = EFEITOS['trovão'](0.5, np.random.default_rng(1))
    assert len(e) >= int(2.0 * SR)
    janela = int(0.1 * SR)
    rms = [np.sqrt(np.mean(e[i:i + janela] ** 2)) for i in range(0, len(e) - janela, janela)]
    assert int(np.argmax(rms)) <= 1                      # o mais forte é o estalo, logo no começo
    assert rms[-1] < 0.2 * max(rms)                       # e vai sumindo
    ronco = e[int(0.4 * SR):]
    espectro = np.abs(np.fft.rfft(ronco)) ** 2
    freqs = np.fft.rfftfreq(len(ronco), 1 / SR)
    assert espectro[freqs < 300].sum() / espectro.sum() > 0.8   # o ronco é grave
    # o estalo (a faixa da fala, 1 a 4 kHz) some em 0,3 s: não cobre a frase seguinte
    from scipy import signal
    agudo = signal.sosfiltfilt(signal.butter(4, [1000, 4000], btype='bandpass', fs=SR, output='sos'), e)
    comeco = np.sqrt(np.mean(agudo[:int(0.1 * SR)] ** 2))
    depois = np.sqrt(np.mean(agudo[int(0.3 * SR):int(0.6 * SR)] ** 2))
    assert depois < 0.05 * comeco


def test_instante_da_palavra_no_comeco_ou_no_fim_da_expressao():
    from montar_teste import instante_da_palavra
    pal = [dict(texto=t, ini=a, fim=b) for t, a, b in
           [('o', 0.0, 0.1), ('dia', 0.15, 0.4), ('do', 0.5, 0.6), ('ano.', 0.65, 0.9), ('As', 1.5, 1.6)]]
    assert instante_da_palavra(pal, 'do ano', 0, 4) == 0.5
    assert instante_da_palavra(pal, 'do ano', 0, 4, no_fim=True) == 0.9   # na pausa depois da frase
    assert instante_da_palavra(pal, 'dia', 0, 4, no_fim=True) == 0.4
    assert instante_da_palavra(pal, 'As', 0, 4) is None                    # a palavra é da linha seguinte


def test_relampago_clareia_a_imagem_so_nos_clarões():
    from montar_teste import H, W, relampago
    img = Image.new('RGB', (W, H), (40, 60, 90))
    claro = relampago(img, 0.02, {})
    assert np.asarray(claro).mean() > np.asarray(img).mean() + 40
    assert np.asarray(relampago(img, 0.10, {})).mean() == pytest.approx(np.asarray(img).mean())
    assert np.asarray(relampago(img, 0.5, {})).mean() == pytest.approx(np.asarray(img).mean())
    # os clarões podem ser outros
    assert np.asarray(relampago(img, 0.5, {'claroes': [[0.45, 0.55]]})).mean() > np.asarray(img).mean() + 40


# ---------- uma linha do roteiro em dois cortes ("divide") ----------

def _palavras_seguidas(frase):
    return [dict(texto=t, ini=float(k), fim=k + 0.5) for k, t in enumerate(frase.split())]


def test_dividir_um_plano_em_dois_cortes_na_palavra():
    from montar_teste import dividir_planos
    pal = _palavras_seguidas('A diretora pegou o megafone: “Alguém espalhou um gabarito. Outra linha.')
    planos = [{'fundo': 'a.png', 'centro': [0.5, 0.42], 'rebobinar': {'duracao': 1.0}, 'tremor': 0.3,
               'camadas': [{'tipo': 'carimbo', 'quando': 'gabarito'}],
               'divide': {'em': 'Alguém', 'antes': {'zoom': [1.3, 1.35], 'camadas': []},
                          'depois': {'centro': [0.6, 0.3]}}},
              {'fundo': 'b.png'}]
    pv, iv, lv = dividir_planos(planos, pal, [0, 9])
    assert iv == [0, 5, 9] and lv == [0, 0, 1]
    assert pv[0] == {'fundo': 'a.png', 'centro': [0.5, 0.42], 'rebobinar': {'duracao': 1.0}, 'tremor': 0.3,
                     'zoom': [1.3, 1.35], 'camadas': []}
    # a segunda metade fica com o resto do plano, sem o rebobinar nem o tremor do começo da linha
    assert pv[1] == {'fundo': 'a.png', 'centro': [0.6, 0.3], 'camadas': [{'tipo': 'carimbo', 'quando': 'gabarito'}]}
    assert pv[2] == {'fundo': 'b.png'}
    assert 'divide' in planos[0]  # o plano do json não muda


def test_dividir_pede_uma_palavra_da_propria_linha_depois_da_primeira():
    from montar_teste import dividir_planos
    pal = _palavras_seguidas('A diretora pegou o megafone: “Alguém espalhou um gabarito. Outra linha.')
    for em in ('Outra', 'A', 'banana'):
        with pytest.raises(SystemExit):
            dividir_planos([{'fundo': 'a.png', 'divide': {'em': em}}, {'fundo': 'b.png'}], pal, [0, 9])
    sem_divisao = [{'fundo': 'a.png'}, {'fundo': 'b.png'}]
    assert dividir_planos(sem_divisao, pal, [0, 9]) == (sem_divisao, [0, 9], [0, 1])


def test_pulinhos_da_fala_ficam_no_corte_em_que_a_palavra_cai():
    from montar_teste import batidas_dos_cortes
    assert batidas_dos_cortes([[0.1, 0.5, 1.2, 1.6], [2.1]], [0, 0, 1],
                              [(0.0, 1.0), (1.0, 2.0), (2.0, 3.0)]) == [[0.1, 0.5], [1.2, 1.6], [2.1]]


LEGENDA_DO_MODELO = {'fonte': 'Montserrat Black', 'caixa': 'baixa', 'tamanho': 0.076,
                     'linha_de_base': 0.90, 'borda': 0.12, 'chaves': ['ZUMBI']}


def test_legenda_do_modelo_tem_o_pe_das_letras_na_linha_de_base():
    faixas, y0 = faixas_da_legenda([{'texto': 'ano'}], LEGENDA_DO_MODELO)
    tinta = np.where(np.asarray(faixas[0])[..., 3].max(axis=1) > 0)[0]
    borda = round(round(0.076 * H) * 0.12)
    # "ano" não tem perna: o pé das letras fica na linha de base, e só a borda passa dela
    assert abs(y0 + tinta.max() - (0.90 * H + borda)) <= 3
    assert y0 + tinta.max() < H


def test_legenda_do_modelo_em_minusculas_e_mais_baixa_que_em_maiusculas():
    minusc, y0 = faixas_da_legenda([{'texto': 'ano'}], LEGENDA_DO_MODELO)
    maiusc, _ = faixas_da_legenda([{'texto': 'ano'}], {**LEGENDA_DO_MODELO, 'caixa': 'alta'})
    topo = lambda img: np.where(np.asarray(img)[..., 3].max(axis=1) > 0)[0].min()
    assert topo(minusc[0]) > topo(maiusc[0]) + 10


def test_legenda_do_modelo_pinta_a_chave_de_vermelho_em_qualquer_caixa():
    faixas, _ = faixas_da_legenda([{'texto': 'Zumbi!'}, {'texto': 'gente'}], LEGENDA_DO_MODELO)
    assert _vermelhos(faixas[0]) > 500
    assert _vermelhos(faixas[1]) == 0


CAMERA_DO_MODELO = {'zoom_base': 1.06, 'deriva_zoom': 0.02, 'deriva_pan': 0.006, 'soco': 0.025,
                    'soco_duracao': 0.2}
PECA_PARADA = {'tipo': 'peca', 'peca': 'p', 'x': 0.5, 'base': 0.9, 'altura': 0.5}


def test_grupos_das_camadas_so_separa_quando_a_ordem_fica_igual():
    tit = {'tipo': 'titulo', 'texto': 'A'}
    clarao = {'tipo': 'clarao'}
    assert grupos_das_camadas({'camadas': [tit, PECA_PARADA, clarao]}) == ['fundo', 'perto', 'depois']
    assert grupos_das_camadas({'camadas': [clarao, PECA_PARADA]}) == ['fundo', 'perto']
    assert grupos_das_camadas({'camadas': [PECA_PARADA, tit]}) is None          # o título ficaria embaixo
    assert grupos_das_camadas({'camadas': [tit]}) is None                       # sem personagem
    assert grupos_das_camadas({'camadas': [dict(PECA_PARADA, frente_abaixo_de=0.7)]}) is None
    assert grupos_das_camadas({'camadas': [PECA_PARADA], 'cartao': {}}) is None


def _video_de_um_plano(tmp_path, fator):
    Image.new('RGB', (64, 36), (240, 240, 240)).save(tmp_path / 'f.png')
    pecas = tmp_path / 'pecas'
    pecas.mkdir(exist_ok=True)
    Image.new('RGBA', (40, 80), (220, 0, 0, 255)).save(pecas / 'p.png')
    pl = {'fundo': 'f.png', 'camadas': [PECA_PARADA]}
    st = montar_plano(str(tmp_path), str(pecas), pl, None, fator)
    m = {'camera': dict(CAMERA_DO_MODELO, profundidade=fator), 'planos': [pl]}
    return Video(m, [(0.0, 2.4)], [st], str(pecas), [[]], [], [], 0), st


def _vermelho(img):
    a = np.asarray(img.convert('RGB')).astype(int)
    xs = np.nonzero(((a[..., 0] > 150) & (a[..., 1] < 80)).any(axis=0))[0]
    return (xs.min() + xs.max()) / 2, xs.max() - xs.min() + 1


def test_profundidade_o_personagem_anda_mais_que_o_cenario(tmp_path):
    v1, st1 = _video_de_um_plano(tmp_path, 1.0)
    v15, st15 = _video_de_um_plano(tmp_path, 1.5)
    assert 'perto' not in st1 and 'perto' in st15
    assert _vermelhos(st15['parada']) == 0                  # o personagem não fica no cenário
    # no começo do plano, as duas câmeras são iguais
    assert np.abs(np.asarray(v1.quadro(0.0), int) - np.asarray(v15.quadro(0.0), int)).mean() < 0.5
    x1a, l1a = _vermelho(v1.quadro(0.5))
    x1b, l1b = _vermelho(v1.quadro(2.39))
    x15a, l15a = _vermelho(v15.quadro(0.5))
    x15b, l15b = _vermelho(v15.quadro(2.39))
    assert abs(x1b - x1a) > 10                               # a deriva anda uns 20 px
    assert abs(x15b - x15a) == pytest.approx(1.5 * abs(x1b - x1a), rel=0.15)
    assert (l15b / l15a - 1) == pytest.approx(1.5 * (l1b / l1a - 1), rel=0.25)


def test_short_em_pe_nao_estica_a_imagem_deitada(tmp_path, monkeypatch):
    import montar_teste as mt
    monkeypatch.setattr(mt, 'TELA', mt.TELA_EM_PE)
    # uma imagem 2:3 (o que o ChatGPT entrega em pé): metade esquerda preta, metade direita branca
    im = Image.new('RGB', (1024, 1536), (0, 0, 0))
    im.paste((255, 255, 255), (512, 0, 1024, 1536))
    im.save(tmp_path / 'em-pe.png')
    f = mt.carregar_fundo(str(tmp_path), 'em-pe.png')
    assert f.size == mt.TELA_EM_PE
    a = np.asarray(f.convert('L')).astype(int)
    meio = mt.TELA_EM_PE[0] // 2
    # cortou as bordas pelo meio: a divisa preto/branco continua no centro, sem esticar
    assert a[:, meio - 20].mean() < 10 and a[:, meio + 20].mean() > 245


def test_video_longo_continua_esticando_como_antes(tmp_path):
    import montar_teste as mt
    Image.new('RGB', (1536, 1024), (10, 20, 30)).save(tmp_path / 'deitada.png')
    f = mt.carregar_fundo(str(tmp_path), 'deitada.png')
    assert f.size == mt.TELA


def test_cobrir_corta_a_imagem_alta_demais_por_cima_e_por_baixo():
    import montar_teste as mt
    im = Image.new('RGB', (900, 2400), (0, 0, 0))
    assert mt.cobrir(im, (1296, 2304)).size == (1296, 2304)


def test_mudar_tom_sobe_a_frequencia_e_encurta():
    import numpy as np
    from montar_teste import SR, mudar_tom
    t = np.arange(SR) / SR
    y = np.sin(2 * np.pi * 400 * t)
    z = mudar_tom(y, 12)  # uma oitava acima
    assert abs(len(z) - SR // 2) <= 1
    espectro = np.abs(np.fft.rfft(z))
    pico = np.argmax(espectro) * SR / len(z)
    assert abs(pico - 800) < 5
    assert mudar_tom(y, 0) is y
