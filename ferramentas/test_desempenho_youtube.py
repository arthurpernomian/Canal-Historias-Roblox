import json

import pytest

import desempenho_youtube as dy
import youtube as yt

VIDEOS = [{'id': 'a', 'titulo': 'PRESO NO ARMÁRIO | Animação Roblox', 'privacidade': 'public', 'visualizacoes': 8165},
          {'id': 'b', 'titulo': 'Outro', 'privacidade': 'public', 'visualizacoes': 100}]


def test_campos_separados_e_escolha_indisponivel_sem_studio():
    linhas = dy.juntar(VIDEOS, {'a': {'averageViewPercentage': 60.56, 'averageViewDuration': 30}},
                       janela='2026-12-01 a 2026-12-26', data='2026-12-26')
    a = linhas[0]
    assert a['percentual_medio_visto_pct'] == 60.56 and a['duracao_media_vista_s'] == 30
    m = a['metricas']
    # R11: só com o percentual médio visto, a escolha no feed fica indisponível (não vira 60,56)
    assert m['escolha_no_feed']['valor'] == dy.INDISPONIVEL
    assert m['visualizacoes_engajadas']['valor'] == dy.INDISPONIVEL
    assert m['percentual_medio_visto']['janela'] == '2026-12-01 a 2026-12-26'
    assert m['percentual_medio_visto']['superficie'] == dy.SUPERFICIE_API and m['percentual_medio_visto']['data']
    texto = json.dumps(linhas, ensure_ascii=False).lower()
    assert 'ficou para ver' not in texto and 'retencao' not in texto


def test_escolha_do_studio_entra_com_a_propria_janela_e_superficie():
    escolha = {'janela': '7 dias após postar', 'data': '2026-12-20', 'superficie': 'feed de Shorts',
               'fonte': 'Studio, export', 'videos': {'a': 71.0}}
    a = dy.juntar(VIDEOS, {}, janela='28 dias', escolha=escolha)[0]
    assert a['escolha_no_feed_pct'] == 71.0
    assert a['metricas']['escolha_no_feed']['janela'] == '7 dias após postar'
    assert a['metricas']['percentual_medio_visto']['valor'] == dy.INDISPONIVEL
    g = dy.comparar_grupos(dy.juntar(VIDEOS, {}, escolha=escolha), 'tem_roblox')
    assert g['True']['escolha_no_feed_pct'] == 71.0 and g['False']['escolha_no_feed_pct'] is None


def test_relatorio_sem_rede_com_respostas_simuladas(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(dy, 'RAIZ', str(tmp_path))
    monkeypatch.setattr(yt, 'token_de_acesso', lambda canal: 'tok')
    monkeypatch.setattr(yt, 'canal_do_token', lambda t: {'titulo': 'Kromoverso', 'uploads': 'UU'})
    monkeypatch.setattr(yt, 'videos_do_canal', lambda t, u: VIDEOS)
    monkeypatch.setattr(yt, 'estatisticas_por_video', lambda t, i, f: {'a': {'averageViewPercentage': 60.56}})

    def recusa(*a, **k):
        raise yt.ErroYouTube('métrica desconhecida')
    monkeypatch.setattr(yt, '_json', recusa)
    assert dy.main(['KROMOVERSO', '--dias', '7']) == 0
    out = capsys.readouterr().out
    assert 'engajadas indisponíveis' in out and '% médio visto' in out
    gravado = json.load(open(next((tmp_path / 'referencias' / 'dados' / 'desempenho').iterdir()), encoding='utf-8'))
    assert gravado['videos'][0]['metricas']['escolha_no_feed']['valor'] == dy.INDISPONIVEL
    assert '7 dias' in gravado['janela']


def hipotese(tmp_path, **mudar):
    k = dict(descricao='título em maiúsculas aumenta o percentual visto', fator='título 3 a 6 palavras em maiúsculas',
             metrica='percentual_medio_visto', janela_dias=7, publico='Brasil, todos', superficie='feed de Shorts',
             melhora_minima=5.0, base=60.0, publicar_em='2026-12-28T12:00', agora='2026-12-26T10:00')
    k.update(mudar)
    return dy.registrar_hipotese(str(tmp_path / 'h.json'), **k)


def test_hipotese_so_antes_de_postar_e_sem_reescrever(tmp_path):
    with pytest.raises(SystemExit):
        hipotese(tmp_path, agora='2026-12-28T12:30')      # depois da postagem
    with pytest.raises(SystemExit):
        hipotese(tmp_path, metrica='retencao')            # métrica que não existe
    with pytest.raises(SystemExit):
        hipotese(tmp_path, publico='')
    h = hipotese(tmp_path)
    assert h['registrada_em'].startswith('2026-12-26') and json.load(open(tmp_path / 'h.json'))['melhora_minima'] == 5.0
    with pytest.raises(SystemExit):
        hipotese(tmp_path)                                # não reescreve


def test_avaliar_hipotese(tmp_path):
    h = hipotese(tmp_path)
    base = {'metrica': 'percentual_medio_visto', 'janela_dias': 7, 'superficie': 'feed de Shorts',
            'publico': 'Brasil, todos', 'publicado_em': ['2026-12-28T12:00']}
    # 1 vídeo, mesmo com +10: não prova causa
    assert dy.avaliar_hipotese(h, {**base, 'teste': [70.0]})['veredito'] == 'inconclusivo'
    assert dy.avaliar_hipotese(h, {**base, 'teste': [68.0, 66.0]})['veredito'] == 'sustenta'
    assert dy.avaliar_hipotese(h, {**base, 'teste': [61.0, 62.0]})['veredito'] == 'não sustenta'
    assert dy.avaliar_hipotese(h, {**base, 'teste': [70.0, 72.0], 'controle': [69.0, 69.0]})['veredito'] == 'não sustenta'
    assert dy.avaliar_hipotese(h, {**base, 'teste': [dy.INDISPONIVEL, 70.0]})['veredito'] == 'inconclusivo'
    r = dy.avaliar_hipotese(h, {**base, 'janela_dias': 28, 'teste': [70.0, 70.0]})
    assert r['veredito'] == 'inválido'
    r = dy.avaliar_hipotese(h, {**base, 'publicado_em': ['2026-12-20T12:00'], 'teste': [70.0, 70.0]})
    assert r['veredito'] == 'inválido'
