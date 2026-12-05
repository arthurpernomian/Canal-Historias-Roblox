"""Posta um vídeo no YouTube a partir de um pacote (postagem.json), seguindo cerebro/postagem.md.

    python3 -I ferramentas/postar_youtube.py roteiros/PASTA/postagem.json            # só confere e mostra
    python3 -I ferramentas/postar_youtube.py roteiros/PASTA/postagem.json --canal    # confere também o canal do token (só leitura)
    python3 -I ferramentas/postar_youtube.py roteiros/PASTA/postagem.json --confirmar

Sem --confirmar nada é enviado. Com --confirmar, só posta se o pacote tiver
"aprovado": true (o usuário aprovou título, descrição, thumbnail e hora).
Sobe como privado com agendamento, põe a thumbnail, a legenda e a playlist,
confere que ficou agendado no canal certo e grava o resultado no pacote.
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube as yt  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('pacote')
    ap.add_argument('--canal', action='store_true', help='confere o canal do token (só leitura)')
    ap.add_argument('--confirmar', action='store_true', help='envia de verdade')
    a = ap.parse_args(argv)

    with open(a.pacote, encoding='utf-8') as f:
        pacote = json.load(f)
    if pacote.get('resultado', {}).get('video_id'):
        print(f"Este pacote já foi postado: https://youtu.be/{pacote['resultado']['video_id']}")
        return 1
    agora = dt.datetime.now(dt.timezone.utc)
    erros, avisos = yt.conferir_pacote(pacote, agora, RAIZ)
    tipo = pacote.get('tipo', 'longo')

    print(f"Canal: {pacote.get('canal')}   Tipo: {tipo}")
    print(f"Título ({len(pacote.get('titulo', ''))} caracteres): {pacote.get('titulo')}")
    print(f"Traços do título: {yt.tracos_do_titulo(pacote.get('titulo', ''))}")
    print(f"Vídeo: {pacote.get('video')}   Thumbnail: {pacote.get('thumbnail')}   Legenda: {pacote.get('legenda_srt')}")
    print(f"Playlist: {pacote.get('playlist')}")
    quando = pacote.get('publicar_em')
    if quando and quando != 'proximo':
        print('Publica em:', yt.ler_hora(quando).astimezone(yt.BRASILIA).strftime('%d/%m/%Y %H:%M (Brasília)'))
    else:
        print('Publica em: o próximo horário aprovado livre (decidido na hora do envio)')
    for x in avisos:
        print('  aviso:', x)
    for x in erros:
        print('  ERRO:', x)

    token = None
    if a.canal or a.confirmar:
        token = yt.token_de_acesso(pacote['canal'])
        canal = yt.canal_do_token(token)
        print(f"O token abre o canal: {canal['titulo']} ({canal['id']})")
        esperado = pacote.get('canal_titulo')
        if esperado and canal['titulo'] != esperado:
            print(f'  ERRO: o pacote é para "{esperado}"')
            return 1
    if not a.confirmar:
        print('\nNada foi enviado (use --confirmar depois da aprovação).')
        return 1 if erros else 0
    if erros:
        print('\nNão enviado: corrija os erros acima.')
        return 1

    if not quando or quando == 'proximo':
        ocupados = yt.agendados(token, canal['uploads'])
        publicar_em = yt.proximo_horario(tipo, agora, ocupados)
    else:
        publicar_em = yt.ler_hora(quando)
    print('Agendando para', publicar_em.astimezone(yt.BRASILIA).strftime('%d/%m/%Y %H:%M (Brasília)'))

    corpo = yt.corpo_do_video(pacote, publicar_em)
    video_id = yt.enviar_video(token, os.path.join(RAIZ, pacote['video']), corpo)
    resultado = {'video_id': video_id, 'enviado_em': agora.isoformat(), 'publicar_em': yt.rfc3339(publicar_em)}
    pacote['resultado'] = resultado
    _gravar(a.pacote, pacote)  # já grava o id, para nunca enviar duas vezes
    print(f'Vídeo enviado: https://youtu.be/{video_id}')

    passos = []
    if pacote.get('thumbnail'):
        passos.append(('thumbnail', lambda: yt.definir_thumbnail(token, video_id, os.path.join(RAIZ, pacote['thumbnail']))))
    if pacote.get('legenda_srt'):
        passos.append(('legenda', lambda: yt.enviar_legenda(token, video_id, os.path.join(RAIZ, pacote['legenda_srt']))))
    if pacote.get('playlist'):
        passos.append(('playlist', lambda: yt.por_na_playlist(token, yt.playlist_por_nome(token, pacote['playlist']), video_id)))
    for nome, fazer in passos:
        try:
            fazer()
            resultado[nome] = 'ok'
        except yt.ErroYouTube as e:
            resultado[nome] = f'erro: {e}'
        print(f'  {nome}: {resultado[nome]}')

    estado = yt.estado_do_video(token, video_id)
    resultado['conferido'] = estado
    ok = estado['canal'] == canal['id'] and estado['privacidade'] == 'private' and estado['publicar_em']
    print('Conferido:', 'agendado no canal certo' if ok else f'ATENÇÃO: {estado}')
    _gravar(a.pacote, pacote)
    return 0 if ok else 1


def _gravar(caminho, pacote):
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(pacote, f, ensure_ascii=False, indent=1)
        f.write('\n')


if __name__ == '__main__':
    sys.exit(main())
