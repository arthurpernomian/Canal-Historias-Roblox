# Ferramentas do método B → C

Scripts que fazem as medições do método (ver `CLAUDE.md`). Foram usados no
primeiro C (`analises/01-custki-cidade-proibido-cobrir-o-rosto/`).

Cuidados:

- Rode sempre com `python3 -I`.
- Guarde vídeos e dados baixados numa pasta separada destes scripts, de
  preferência no scratchpad da sessão. Arquivos baixados não são confiáveis.
- No repositório, salve só o que vale guardar: o `C.md`, a `transcricao.txt` e
  o `planos.csv`. Vídeo, áudio e quadros ficam fora (são grandes e não são
  nossos).

## 1. Dados do YouTube (sem baixar o vídeo)

Lista de vídeos de um canal (para os Shorts, troque `/videos` por `/shorts`):

```
yt-dlp --js-runtimes node --flat-playlist --extractor-args "youtubetab:approximate_date" \
  --sleep-requests 1 -J "https://www.youtube.com/@CANAL/videos" > CANAL.videos.json
python3 -I ferramentas/resumo.py CANAL.videos.json
python3 -I ferramentas/csv_export.py CANAL.videos.json referencias/dados/CANAL.csv
python3 -I ferramentas/thumbs.py CANAL.videos.json PASTA_DAS_THUMBS
```

Detalhes, comentários e gráfico de partes mais repetidas de um vídeo:

```
yt-dlp --js-runtimes node --skip-download --write-comments --sleep-requests 1 \
  --extractor-args "youtube:max_comments=40,all,0,0;comment_sort=top" \
  -J "https://www.youtube.com/watch?v=ID" > ID.json
python3 -I ferramentas/detalhes.py ID.json
python3 -I ferramentas/mais_repetidos.py ID.json transcricao.txt
```

Se o YouTube responder "Sign in to confirm you're not a bot", espere e tente
mais tarde. Não insista.

## 2. O arquivo do vídeo

Os vídeos chegam por uma pasta pública do Google Drive do usuário.

```
# listar os arquivos da pasta (mostra o id de cada um)
python3 -I -c "import gdown,sys; [print(f.id,'|',f.path) for f in gdown.download_folder(url=sys.argv[1], output=sys.argv[2], skip_download=True, quiet=True)]" URL_DA_PASTA PASTA
# baixar um arquivo (o download do próprio gdown é bloqueado aqui)
curl -s -L --fail -o video.mp4 "https://drive.usercontent.google.com/download?id=ID_DO_ARQUIVO&export=download&confirm=t"
```

## 3. Medições do vídeo

Na ordem em que são usadas:

| Script | O que faz |
|---|---|
| `video_basico.py VIDEO SAIDA` | ficha técnica, mudança de cena quadro a quadro, volume (LUFS), silêncios e o áudio em mp3 |
| `cortes.py SAIDA/scores.txt 0.3 cortes.csv` | lista de planos e cortes por minuto; 0,3 é o limiar usado (compare com 0,2 e 0,4) |
| `transcrever.py SAIDA/audio.mp3 stt.json [pt]` | transcrição da ElevenLabs com o tempo de cada palavra e a separação de vozes |
| `roteiro.py stt.json roteiro.txt DURACAO_SEG` | falas por voz, palavras por minuto, pausas e sons marcados |
| `frases_planos.py stt.json cortes.csv transcricao.txt planos.csv` | transcrição frase a frase e lista de planos com a fala de cada um |
| `medidas.py planos.csv stt.json transcricao.txt DURACAO_SEG` | cortes e palavras por minuto a cada 2 min, pausas, palavras por frase e falas entre aspas |
| `tom_voz.py SAIDA/audio.mp3 stt.json` | tom médio da voz de cada falante |
| `marcos.py stt.json "frase" ...` | em que tempo cada frase começa |
| `quadros.py VIDEO PASTA INICIO FIM PASSO PREFIXO` | painéis com quadros de um trecho |
| `quadros_lista.py VIDEO PASTA PREFIXO "t1,t2,...;t1,t2,..."` | painéis com quadros em tempos escolhidos (cada grupo vira uma linha) |
| `fundo_sonoro.py VIDEO stt.json` | som de fundo nas pausas entre palavras: volume e se parece música ou ruído |

## 4. Separar voz, música e efeitos (Demucs)

Instale uma vez por sessão (ocupa cerca de 6 GB). O modelo é baixado de
`dl.fbaipublicfiles.com`, que está liberado na rede do ambiente.

```
pip install demucs
ffmpeg -v error -i VIDEO -vn -ac 2 -ar 44100 audio.wav
python3 -I -m demucs -n htdemucs -o PASTA audio.wav
```

Sai a pasta `PASTA/htdemucs/audio/` com 4 faixas: `vocals.wav` (voz),
`drums.wav` (batidas), `bass.wav` (grave) e `other.wav` (o resto: melodias e a
maior parte dos efeitos). Aqui ele processou cerca de 2,6 segundos de áudio
por segundo.

## 5. Ganchos de um canal

| Script | O que faz |
|---|---|
| `familias.py CANAL-shorts.csv CANAL-videos-longos.csv` | classifica os títulos por tipo de gancho e mostra a mediana de visualizações (as regras usam palavras em inglês, feitas para os títulos do Custki) |
