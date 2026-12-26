import datetime as dt
import json

import youtube as yt
from desempenho_youtube import comparar_por, juntar

B = yt.BRASILIA


def pacote(tmp_path, **mudar):
    (tmp_path / 'v.mp4').write_bytes(b'x')
    p = {'canal': 'KROMOVERSO', 'tipo': 'longo', 'video': 'v.mp4', 'aprovado': True,
         'titulo': 'VIREI ZUMBI??! Nesta cidade, quem tira ZERO se transforma!🧟 | Animação Roblox',
         'descricao': 'Gancho\n\nMúsica: "X", Kevin MacLeod, licença CC BY 4.0\n\n#historia #animacao #kromoverso',
         'musicas': ['X'], 'publicar_em': '2026-12-08T17:00'}
    p.update(mudar)
    return p


AGORA = dt.datetime(2026, 12, 6, 12, 0, tzinfo=B)


def test_pacote_certo_sem_erro(tmp_path):
    erros, avisos = yt.conferir_pacote(pacote(tmp_path), AGORA, str(tmp_path))
    assert erros == []
    assert any('thumbnail' in a for a in avisos)


def test_erros_do_pacote(tmp_path):
    p = pacote(tmp_path, titulo='x' * 91, aprovado=False, descricao='<b>', publicar_em='2026-12-06T13:00')
    erros, _ = yt.conferir_pacote(p, AGORA, str(tmp_path))
    texto = ' | '.join(erros)
    assert '90' in texto and 'aprovado' in texto and '<' in texto and '2 h' in texto and 'CC BY' in texto


def test_video_que_falta(tmp_path):
    erros, _ = yt.conferir_pacote(pacote(tmp_path, video='nao.mp4'), AGORA, str(tmp_path))
    assert any('não existe' in e for e in erros)


def test_corpo_com_campos_fixos(tmp_path):
    c = yt.corpo_do_video(pacote(tmp_path), yt.ler_hora('2026-12-08T17:00'))
    assert c['status']['privacyStatus'] == 'private'
    assert c['status']['publishAt'] == '2026-12-08T20:00:00Z'  # 17h de Brasília
    assert c['status']['selfDeclaredMadeForKids'] is False
    assert c['snippet']['categoryId'] == '1' and c['snippet']['defaultAudioLanguage'] == 'pt-BR'
    assert c['paidProductPlacementDetails']['hasPaidProductPlacement'] is False


def test_proximo_horario_longo():
    # domingo 06/12, meio-dia -> terça 08/12 17h
    assert yt.proximo_horario('longo', AGORA) == dt.datetime(2026, 12, 8, 17, tzinfo=B)
    # com a terça ocupada -> quinta 10/12 17h
    ocupado = [dt.datetime(2026, 12, 8, 17, tzinfo=B)]
    assert yt.proximo_horario('longo', AGORA, ocupado) == dt.datetime(2026, 12, 10, 17, tzinfo=B)


def test_proximo_horario_ferias_e_short():
    # domingo 20/12 (férias): o longo de domingo passa para as 14h
    assert yt.proximo_horario('longo', dt.datetime(2026, 12, 20, 9, tzinfo=B)) == dt.datetime(2026, 12, 20, 14, tzinfo=B)
    assert yt.proximo_horario('short', AGORA) == dt.datetime(2026, 12, 6, 18, tzinfo=B)  # Shorts todo dia 12h e 18h


def test_proximo_horario_respeita_2_horas():
    # terça 08/12 16h30: as 18h ficam a menos de 2 h -> quarta 09/12 12h
    assert yt.proximo_horario('short', dt.datetime(2026, 12, 8, 16, 30, tzinfo=B)) == dt.datetime(2026, 12, 9, 12, tzinfo=B)
    # quarta 09/12 16h30: 18h fica a menos de 2 h -> quinta 10/12 12h
    assert yt.proximo_horario('short', dt.datetime(2026, 12, 9, 16, 30, tzinfo=B)) == dt.datetime(2026, 12, 10, 12, tzinfo=B)


def test_srt():
    palavras = [{'palavra': w, 'inicio': i * 0.5, 'fim': i * 0.5 + 0.4} for i, w in enumerate('eu tirei zero. e agora?'.split())]
    s = yt.srt_de_palavras(palavras)
    assert s.startswith('1\n00:00:00,000 --> 00:00:01,400\neu tirei zero.\n')
    assert '2\n00:00:01,500 --> 00:00:02,400\ne agora?' in s


def test_tracos_do_titulo():
    t = yt.tracos_do_titulo('NUNCA tire ZERO aqui! Quem tira ZERO vira ZUMBI🧟 | Animação Roblox')
    assert t['tem_roblox'] and t['tem_emoji'] and t['palavras_em_maiusculas'] == 4 and t['caracteres'] == 66


def test_comparar_por_roblox():
    videos = [{'id': 'a', 'titulo': 'X | Animação Roblox', 'privacidade': 'public', 'visualizacoes': 100},
              {'id': 'b', 'titulo': 'Y sem a marca', 'privacidade': 'public', 'visualizacoes': 50},
              {'id': 'c', 'titulo': 'Z Roblox', 'privacidade': 'private', 'visualizacoes': 0}]
    linhas = juntar(videos, {'a': {'averageViewPercentage': 40.0}})
    r = comparar_por(linhas, 'tem_roblox')
    assert r == {'True': {'videos': 1, 'visualizacoes_media': 100.0, 'percentual_medio_visto_pct': 40.0},
                 'False': {'videos': 1, 'visualizacoes_media': 50.0, 'percentual_medio_visto_pct': None}}
    json.dumps(r)
