"""A conversa com o YouTube: autorização, envio, thumbnail, legenda, playlist e estatísticas.

Só usa a biblioteca padrão do Python. As chaves vêm das variáveis do ambiente
(`YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_TOKEN_<CANAL>`) e nunca são impressas.
As regras de cada campo estão em `cerebro/postagem.md`.
"""
import datetime as dt
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from zoneinfo import ZoneInfo

BRASILIA = ZoneInfo('America/Sao_Paulo')
API = 'https://www.googleapis.com/youtube/v3'
UPLOAD = 'https://www.googleapis.com/upload/youtube/v3'
ANALYTICS = 'https://youtubeanalytics.googleapis.com/v2/reports'
PEDACO = 8 * 1024 * 1024  # 8 MB por pedaço no envio do vídeo

# Os horários aprovados (cerebro/postagem.md, parte 1): dia da semana (0 = segunda) e hora.
HORARIOS = {
    'longo': [(1, 17), (3, 17), (6, 10)],
    'short': [(d, h) for d in range(7) for h in (12, 18)],  # todo dia 12h e 18h [usuário, 10/12/2026]
}
HORA_LONGO_FERIAS = 14
TITULO_MAX = 90  # o limite do canal [usuário, 05/12/2026]; o do YouTube é 100


class ErroYouTube(Exception):
    pass


# ---------------------------------------------------------------- horários

def de_ferias(dia):
    """Férias escolares: de 20/12 ao fim de janeiro (o começo de fevereiro conta como aulas) e julho."""
    return (dia.month == 12 and dia.day >= 20) or dia.month == 1 or dia.month == 7


def horarios_do_dia(tipo, dia):
    horas = [h for (d, h) in HORARIOS[tipo] if d == dia.weekday()]
    if tipo == 'longo' and horas and de_ferias(dia):
        horas = [HORA_LONGO_FERIAS]
    return horas


def proximo_horario(tipo, depois_de, ocupados=()):
    """O próximo horário aprovado, pelo menos 2 h depois de `depois_de` (Brasília), fora de `ocupados`."""
    limite = depois_de.astimezone(BRASILIA) + dt.timedelta(hours=2)
    dia = limite.date()
    ocupados = {o.astimezone(BRASILIA) for o in ocupados}
    for _ in range(60):
        for h in horarios_do_dia(tipo, dia):
            quando = dt.datetime(dia.year, dia.month, dia.day, h, tzinfo=BRASILIA)
            if quando >= limite and quando not in ocupados:
                return quando
        dia += dt.timedelta(days=1)
    raise ErroYouTube('nenhum horário livre nos próximos 60 dias')


def ler_hora(texto):
    """'2026-12-08T17:00' (Brasília) ou com fuso explícito -> datetime com fuso."""
    quando = dt.datetime.fromisoformat(texto)
    if quando.tzinfo is None:
        quando = quando.replace(tzinfo=BRASILIA)
    return quando


def rfc3339(quando):
    return quando.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# ---------------------------------------------------------------- o pacote

def corpo_do_video(pacote, publicar_em):
    """O recurso `video` do videos.insert, com os campos fixos de cerebro/postagem.md, parte 2."""
    return {
        'snippet': {
            'title': pacote['titulo'],
            'description': pacote['descricao'],
            'tags': pacote.get('tags', []),
            'categoryId': '1',
            'defaultLanguage': 'pt-BR',
            'defaultAudioLanguage': 'pt-BR',
        },
        'status': {
            'privacyStatus': 'private',
            'publishAt': rfc3339(publicar_em),
            'selfDeclaredMadeForKids': False,
            'containsSyntheticMedia': False,
            'license': 'youtube',
            'embeddable': True,
        },
        'paidProductPlacementDetails': {'hasPaidProductPlacement': False},
    }


PARTES = 'snippet,status,paidProductPlacementDetails'


def conferir_pacote(pacote, agora, raiz='.'):
    """Os problemas do pacote antes de postar: (erros, avisos). Com erro, não posta."""
    erros, avisos = [], []
    titulo = pacote.get('titulo', '')
    desc = pacote.get('descricao', '')
    tipo = pacote.get('tipo', 'longo')
    if not titulo:
        erros.append('falta o título')
    if len(titulo) > TITULO_MAX:
        erros.append(f'título com {len(titulo)} caracteres; o limite do canal é {TITULO_MAX} '
                     '(cerebro/postagem.md, parte 3)')
    for campo, texto in (('título', titulo), ('descrição', desc)):
        if '<' in texto or '>' in texto:
            erros.append(f'a {campo} tem "<" ou ">", que o YouTube recusa')
    if len(desc.encode('utf-8')) > 5000:
        erros.append('descrição com mais de 5.000 bytes')
    if sum(len(t) + 1 for t in pacote.get('tags', [])) > 500:
        erros.append('tags com mais de 500 caracteres no total')
    hashtags = re.findall(r'(?<!\w)#\w+', desc)
    if len(hashtags) > 15:
        erros.append(f'{len(hashtags)} hashtags; com mais de 15 o YouTube ignora todas')
    elif len(hashtags) != 3:
        avisos.append(f'{len(hashtags)} hashtags; o padrão é 3, no fim da descrição')
    if pacote.get('musicas') and 'CC BY' not in desc:
        erros.append('falta o crédito da música (a licença CC BY exige)')
    if pacote.get('canal') is None:
        erros.append('falta o canal (o nome da variável YT_TOKEN_<CANAL>)')
    video = pacote.get('video')
    if not video or not os.path.isfile(os.path.join(raiz, video)):
        erros.append(f'o arquivo do vídeo não existe: {video}')
    thumb = pacote.get('thumbnail')
    if thumb:
        caminho = os.path.join(raiz, thumb)
        if not os.path.isfile(caminho):
            erros.append(f'a thumbnail não existe: {thumb}')
        elif os.path.getsize(caminho) > 2 * 1024 * 1024:
            erros.append('thumbnail com mais de 2 MB (o limite do YouTube)')
    elif tipo == 'longo':
        avisos.append('sem thumbnail: o YouTube escolhe um quadro do vídeo')
    srt = pacote.get('legenda_srt')
    if srt and not os.path.isfile(os.path.join(raiz, srt)):
        erros.append(f'a legenda não existe: {srt}')
    quando = pacote.get('publicar_em')
    if quando and quando != 'proximo':
        q = ler_hora(quando)
        folga = pacote.get('folga_min', 120)  # 2 h é a regra; menos só com pedido do usuário (anotar no pacote)
        if q < agora + dt.timedelta(minutes=folga):
            erros.append('a hora marcada tem que ser pelo menos ' + ('2 h' if folga == 120 else f'{folga} min') + ' depois do envio')
        elif folga < 120:
            avisos.append(f'folga de só {folga} min (pedido do usuário): as verificações de direitos podem terminar depois de abrir')
        if q.astimezone(BRASILIA).hour not in horarios_do_dia(tipo, q.astimezone(BRASILIA).date()):
            avisos.append('a hora marcada está fora dos horários aprovados')
    if not pacote.get('aprovado'):
        erros.append('o pacote ainda não foi aprovado pelo usuário ("aprovado": true)')
    return erros, avisos


def srt_de_palavras(palavras, max_palavras=7, max_s=3.0):
    """Legenda .srt a partir de [{'palavra', 'inicio', 'fim'}], em blocos curtos."""
    def tempo(s):
        ms = int(round(s * 1000))
        return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    blocos, atual = [], []
    for p in palavras:
        if atual and (len(atual) >= max_palavras or p['fim'] - atual[0]['inicio'] > max_s):
            blocos.append(atual)
            atual = []
        atual.append(p)
        if p['palavra'].rstrip().endswith(('.', '!', '?')):
            blocos.append(atual)
            atual = []
    if atual:
        blocos.append(atual)
    linhas = []
    for i, b in enumerate(blocos, 1):
        texto = ' '.join(p['palavra'].strip() for p in b)
        linhas += [str(i), f"{tempo(b[0]['inicio'])} --> {tempo(b[-1]['fim'])}", texto, '']
    return '\n'.join(linhas)


# ---------------------------------------------------------------- a rede

def _abrir(pedido, tentativas=4):
    for n in range(tentativas):
        try:
            with urllib.request.urlopen(pedido, timeout=120) as r:
                corpo = r.read()
                return r.status, dict(r.headers), corpo
        except urllib.error.HTTPError as e:
            corpo = e.read()
            if e.code == 308:
                return 308, dict(e.headers), corpo
            if e.code in (500, 502, 503, 504) and n < tentativas - 1:
                time.sleep(2 ** n * 3)
                continue
            try:
                msg = json.loads(corpo)['error']['message']
            except Exception:
                msg = corpo[:300].decode('utf-8', 'replace')
            raise ErroYouTube(f'{e.code}: {msg}') from None
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if n < tentativas - 1:
                time.sleep(2 ** n * 3)
                continue
            raise


def token_de_acesso(canal):
    """Troca o refresh token do canal por um token de acesso (vale 1 hora)."""
    var = 'YT_TOKEN_' + canal.upper()
    faltam = [v for v in ('YT_CLIENT_ID', 'YT_CLIENT_SECRET', var) if not os.environ.get(v)]
    if faltam:
        raise ErroYouTube('faltam variáveis no ambiente: ' + ', '.join(faltam))
    dados = urllib.parse.urlencode({
        'client_id': os.environ['YT_CLIENT_ID'],
        'client_secret': os.environ['YT_CLIENT_SECRET'],
        'refresh_token': os.environ[var],
        'grant_type': 'refresh_token',
    }).encode()
    _, _, corpo = _abrir(urllib.request.Request('https://oauth2.googleapis.com/token', dados))
    return json.loads(corpo)['access_token']


def _json(metodo, url, token, corpo=None):
    dados = None if corpo is None else json.dumps(corpo).encode()
    pedido = urllib.request.Request(url, dados, method=metodo, headers={
        'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'})
    _, _, resp = _abrir(pedido)
    return json.loads(resp) if resp else {}


def canal_do_token(token):
    r = _json('GET', f'{API}/channels?part=snippet,contentDetails&mine=true', token)
    if not r.get('items'):
        raise ErroYouTube('o token não abre nenhum canal')
    c = r['items'][0]
    return {'id': c['id'], 'titulo': c['snippet']['title'],
            'uploads': c['contentDetails']['relatedPlaylists']['uploads']}


def enviar_video(token, caminho, corpo, avisar=print):
    """Envio resumível, em pedaços de 8 MB. Devolve o id do vídeo."""
    tamanho = os.path.getsize(caminho)
    pedido = urllib.request.Request(
        f'{UPLOAD}/videos?uploadType=resumable&part={PARTES}&notifySubscribers=true',
        json.dumps(corpo).encode(), method='POST', headers={
            'Authorization': 'Bearer ' + token,
            'Content-Type': 'application/json; charset=UTF-8',
            'X-Upload-Content-Length': str(tamanho),
            'X-Upload-Content-Type': 'video/mp4'})
    _, cab, _ = _abrir(pedido)
    sessao = cab.get('Location') or cab.get('location')
    enviado = 0
    with open(caminho, 'rb') as f:
        while True:
            f.seek(enviado)
            pedaco = f.read(PEDACO)
            fim = enviado + len(pedaco) - 1
            req = urllib.request.Request(sessao, pedaco, method='PUT', headers={
                'Content-Length': str(len(pedaco)),
                'Content-Range': f'bytes {enviado}-{fim}/{tamanho}'})
            status, cab, resp = _abrir(req)
            if status in (200, 201):
                return json.loads(resp)['id']
            faixa = cab.get('Range') or cab.get('range')
            enviado = int(faixa.split('-')[1]) + 1 if faixa else 0
            avisar(f'  enviado {enviado * 100 // tamanho}%')


def _multipart(meta, arquivo, tipo):
    limite = uuid.uuid4().hex
    with open(arquivo, 'rb') as f:
        conteudo = f.read()
    corpo = (f'--{limite}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n'
             + json.dumps(meta) + f'\r\n--{limite}\r\nContent-Type: {tipo}\r\n\r\n').encode()
    corpo += conteudo + f'\r\n--{limite}--\r\n'.encode()
    return corpo, f'multipart/related; boundary={limite}'


def definir_thumbnail(token, video_id, arquivo):
    tipo = 'image/png' if arquivo.lower().endswith('.png') else 'image/jpeg'
    with open(arquivo, 'rb') as f:
        dados = f.read()
    req = urllib.request.Request(f'{UPLOAD}/thumbnails/set?videoId={video_id}&uploadType=media',
                                 dados, method='POST', headers={
                                     'Authorization': 'Bearer ' + token, 'Content-Type': tipo})
    _abrir(req)


def enviar_legenda(token, video_id, srt, nome='Português'):
    meta = {'snippet': {'videoId': video_id, 'language': 'pt-BR', 'name': nome}}
    corpo, tipo = _multipart(meta, srt, 'application/octet-stream')
    req = urllib.request.Request(f'{UPLOAD}/captions?part=snippet&uploadType=multipart', corpo,
                                 method='POST', headers={'Authorization': 'Bearer ' + token,
                                                         'Content-Type': tipo})
    _abrir(req)


def playlist_por_nome(token, nome, criar=True):
    pagina = ''
    while True:
        r = _json('GET', f'{API}/playlists?part=snippet&mine=true&maxResults=50{pagina}', token)
        for p in r.get('items', []):
            if p['snippet']['title'] == nome:
                return p['id']
        if not r.get('nextPageToken'):
            break
        pagina = '&pageToken=' + r['nextPageToken']
    if not criar:
        return None
    r = _json('POST', f'{API}/playlists?part=snippet,status', token, {
        'snippet': {'title': nome, 'defaultLanguage': 'pt-BR'}, 'status': {'privacyStatus': 'public'}})
    return r['id']


def por_na_playlist(token, playlist_id, video_id):
    _json('POST', f'{API}/playlistItems?part=snippet', token, {
        'snippet': {'playlistId': playlist_id, 'resourceId': {'kind': 'youtube#video', 'videoId': video_id}}})


def estado_do_video(token, video_id):
    r = _json('GET', f'{API}/videos?part=status,snippet&id={video_id}', token)
    if not r.get('items'):
        raise ErroYouTube('o vídeo não aparece no canal')
    v = r['items'][0]
    return {'canal': v['snippet']['channelId'], 'privacidade': v['status']['privacyStatus'],
            'publicar_em': v['status'].get('publishAt'), 'titulo': v['snippet']['title']}


def agendados(token, uploads):
    """As horas já marcadas no canal (vídeos privados com publishAt), para não repetir horário."""
    r = _json('GET', f'{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={uploads}', token)
    ids = ','.join(i['contentDetails']['videoId'] for i in r.get('items', []))
    if not ids:
        return []
    v = _json('GET', f'{API}/videos?part=status&id={ids}', token)
    return [dt.datetime.fromisoformat(i['status']['publishAt'].replace('Z', '+00:00'))
            for i in v.get('items', []) if i['status'].get('publishAt')]


# ---------------------------------------------------------------- desempenho

METRICAS = ('views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,'
            'likes,comments,shares,subscribersGained')


def videos_do_canal(token, uploads, limite=200):
    ids, pagina = [], ''
    while len(ids) < limite:
        r = _json('GET', f'{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={uploads}{pagina}', token)
        ids += [i['contentDetails']['videoId'] for i in r.get('items', [])]
        if not r.get('nextPageToken'):
            break
        pagina = '&pageToken=' + r['nextPageToken']
    videos = []
    for i in range(0, len(ids), 50):
        r = _json('GET', f"{API}/videos?part=snippet,statistics,contentDetails,status&id={','.join(ids[i:i+50])}", token)
        for v in r.get('items', []):
            videos.append({
                'id': v['id'], 'titulo': v['snippet']['title'],
                'publicado': v['snippet']['publishedAt'],
                'privacidade': v['status']['privacyStatus'],
                'duracao': v['contentDetails']['duration'],
                'visualizacoes': int(v['statistics'].get('viewCount', 0)),
                'curtidas': int(v['statistics'].get('likeCount', 0)),
                'comentarios': int(v['statistics'].get('commentCount', 0)),
            })
    return videos


def estatisticas_por_video(token, inicio, fim):
    """Relatório do YouTube Analytics, um item por vídeo (precisa do escopo yt-analytics.readonly)."""
    q = urllib.parse.urlencode({'ids': 'channel==MINE', 'startDate': inicio, 'endDate': fim,
                                'metrics': METRICAS, 'dimensions': 'video', 'sort': '-views',
                                'maxResults': 200})
    r = _json('GET', f'{ANALYTICS}?{q}', token)
    nomes = [c['name'] for c in r.get('columnHeaders', [])]
    return {linha[0]: dict(zip(nomes[1:], linha[1:])) for linha in r.get('rows', [])}


def tracos_do_titulo(titulo):
    """O que se compara entre os títulos no teste (cerebro/postagem.md, parte 3)."""
    maiusculas = [p for p in re.findall(r'\b[^\W\d_]{2,}\b', titulo) if p.isupper()]
    return {
        'caracteres': len(titulo),
        'tem_roblox': 'roblox' in titulo.lower(),
        'palavras_em_maiusculas': len(maiusculas),
        'tem_emoji': bool(re.search('[\U0001F300-\U0001FAFF☀-➿]', titulo)),
        'tem_pergunta': '?' in titulo,
    }
