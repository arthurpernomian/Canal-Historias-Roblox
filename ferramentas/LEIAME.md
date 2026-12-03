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
pip install demucs librosa
ffmpeg -v error -i VIDEO -vn -ac 2 -ar 44100 audio.wav
python3 -I -m demucs -n htdemucs -o PASTA audio.wav
```

Sai a pasta `PASTA/htdemucs/audio/` com 4 faixas: `vocals.wav` (voz),
`drums.wav` (batidas), `bass.wav` (grave) e `other.wav` (o resto: melodias e a
maior parte dos efeitos). Aqui, um vídeo de 28 min levou 633 s.

Depois, as medições, na ordem. `FAIXAS` é a pasta com as 4 faixas.

| Script | O que faz |
|---|---|
| `som_niveis.py FAIXAS stt.json SAIDA.npz` | volume da voz e da música, e em quanto do tempo há música |
| `som_trocas.py FAIXAS SAIDA.npz` | paradas da música, pontos de troca, andamento e tom de cada trecho (usa o `.npz` do `som_niveis.py`) |
| `som_loop.py FAIXAS INICIO FIM` | procura repetição da música num trecho (no Custki, 120 s) |
| `som_loop_minutos.py FAIXAS PERIODO` | minuto a minuto, o quanto a música é igual à do ciclo vizinho |
| `som_efeitos_loop.py FAIXAS PERIODO cortes.csv stt.json SAIDA.json [LIMIAR]` | efeitos sonoros: o que existe num instante e não existe no mesmo ponto do loop (limiar usado: 6 dB) |
| `som_painel.py FAIXAS PERIODO SAIDA.jpg "t1,t2,..."` | espectrogramas dos efeitos ao lado do mesmo ponto do loop, para conferir olhando |

Conte os efeitos só nos minutos em que o `som_loop_minutos.py` dá 0,9 ou mais.
Nos outros, a música não se repete igual, e o `som_efeitos_loop.py` confunde
música nova com efeito.

## 5. Ganchos de um canal

| Script | O que faz |
|---|---|
| `familias.py CANAL-shorts.csv CANAL-videos-longos.csv` | classifica os títulos por tipo de gancho e mostra a mediana de visualizações (as regras usam palavras em inglês, feitas para os títulos do Custki) |

## 6. Peças do avatar

O `avatar_pecas.py` prepara as imagens oficiais do avatar
(`producao/avatar/oficial/`) para a montagem:

- apaga a névoa quase invisível e os pontinhos soltos em volta do personagem;
- deixa o corpo 100% opaco;
- pinta os pixels transparentes com a cor da borda mais próxima, para não
  aparecer contorno colorido quando a imagem é aumentada ou diminuída;
- corta as 3 folhas de expressões em 12 arquivos (`expressao-feliz.png` etc.).

```
python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial PASTA_SAIDA
```

Salve a saída no scratchpad: ela sai de novo a qualquer momento, em uns 25 s.

## 7. Medir um roteiro nosso

O `roteiro_medir.py` mede os roteiros do canal (`roteiros/*/roteiro.md`) com as
mesmas medidas do C: o começo estimado de cada linha e de cada bloco, palavras,
falas entre aspas, palavras por frase, linhas (cortes) e efeitos por minuto. O
formato do roteiro está em `roteiros/01-zero-vira-zumbi/plano.md`.

```
python3 -I ferramentas/roteiro_medir.py roteiros/PASTA/roteiro.md --preencher
python3 -I ferramentas/roteiro_medir.py roteiros/PASTA/roteiro.md --onde "outdoor" "Rimaldo" \
  --comparar analises/01-custki-cidade-proibido-cobrir-o-rosto/transcricao.txt
```

- `--preencher` escreve na coluna Tempo o começo estimado de cada linha.
- `--ppm` muda o ritmo usado na conta (padrão: 230 palavras por minuto; o
  Custki fala 237). Quando a voz do canal for medida no B', use o ritmo dela.
- `--onde` diz em que tempo um termo aparece (na narração ou na imagem), para
  conferir o plantar e pagar.
- `--comparar` procura sequências de 6 palavras iguais às de uma transcrição,
  para garantir que nada foi copiado.
- Os avisos mostram algarismos e sinais na narração (a voz lê o que está
  escrito; escreva por extenso) e falas com aspas sem par.

Testes: `python3 -I -m pytest -q ferramentas/test_roteiro_medir.py`.

## 8. Montar um vídeo de teste (B')

O `montar_teste.py` monta um trecho do roteiro em vídeo, seguindo o
`montagem.json` da pasta do teste (exemplo: `producao/testes/2026-12-03-teste-20s/`).
O texto, a imagem de cada corte e o som vêm do roteiro; o `montagem.json` diz
qual cenário, peça do Kromo, zoom e inserção vai em cada corte, e qual voz,
legenda e música usar.

```
python3 -I ferramentas/montar_teste.py producao/testes/PASTA [--pecas PASTA_DAS_PECAS] [--previa]
```

- A narração vem da ElevenLabs com o tempo de cada letra (`/with-timestamps`).
  O script confere se a voz leu exatamente o roteiro, encurta as pausas e
  ajusta o ritmo para as palavras por minuto pedidas.
- Um corte por linha do roteiro, um pouco antes da primeira palavra dela.
- Legenda de uma palavra por vez; as palavras-chave ficam em vermelho.
- "Música para N s" na coluna Som: a música some do fim da linha até N s
  depois. Efeitos com som pronto: `chiado de alto-falante` (os outros aparecem
  como aviso).
- Volume final de −14 LUFS. No fim, o script mostra as medidas para comparar
  com o C: palavras e cortes por minuto, música abaixo da voz e volume.
- `--previa` salva só um quadro de cada corte em `PASTA/previa/`, em segundos.
- Sem `--pecas`, as peças do Kromo são geradas com o `avatar_pecas.py`.

Testes: `python3 -I -m pytest -q ferramentas/test_montagem.py`.
