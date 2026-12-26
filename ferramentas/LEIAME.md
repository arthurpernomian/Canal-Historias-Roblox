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
| `medir_voz.py AUDIO PALAVRAS.json [--de S] [--ate S] [--janela S] [--json SAIDA.json]` | a expressividade de uma voz: sílabas por segundo, pausas, faixa e arco do tom, volume entre as palavras, destaques, palavras esticadas, fim das frases, troca de voz nas falas e o começo e o fim de cada período (detalhes abaixo) |
| `marcos.py stt.json "frase" ...` | em que tempo cada frase começa |
| `quadros.py VIDEO PASTA INICIO FIM PASSO PREFIXO` | painéis com quadros de um trecho |
| `quadros_lista.py VIDEO PASTA PREFIXO "t1,t2,...;t1,t2,..."` | painéis com quadros em tempos escolhidos (cada grupo vira uma linha) |
| `fundo_sonoro.py VIDEO stt.json` | som de fundo nas pausas entre palavras: volume e se parece música ou ruído |

### O movimento e as cores, quadro a quadro

Precisam do OpenCV (`pip install opencv-python-headless`; não vem instalado).
Fazem parte do método de animação (skill `recriar-animacao`); os resultados
vão para `analises/<pasta>/movimento/` e para a tabela de
`cerebro/biblioteca/movimento.md`.

| Script | O que faz |
|---|---|
| `medir_movimento.py VIDEO PASTA [--inicio S] [--fim S] [--vertical]` | mede todos os quadros: cortes, câmera (zoom, pan e giro de um quadro para o outro) e o "resto" (o que muda além da câmera, em geral os personagens). Salva `quadros.csv`, `planos.csv` (com a curva do Editor de Curvas que mais parece com o caminho da câmera) e `resumo.txt`, com a receita: o soco no corte, a deriva da câmera e as 4 classes dos personagens. A câmera é seguida por fluxo óptico, com fração de pixel, contra o primeiro quadro do plano; o pan é o quanto o centro da tela anda; a faixa da legenda fica de fora. Um vídeo de 30 min leva uns 8 min. Com `--vertical` (Shorts), mede em pé (270 x 480) e tira da conta a legenda do meio da tela (de 60% a 76% da altura) |
| `medir_movimento.py --resumir PASTA` | refaz o `resumo.txt` a partir do `quadros.csv` da pasta, sem medir de novo |
| `medir_cores.py VIDEO planos.csv` ou `medir_cores.py PASTA_DE_IMAGENS` | saturação e brilho médios e a paleta de 10 cores (o quadro do meio de cada plano, sem a faixa da legenda; ou cada imagem da pasta) |
| `contar_enquadramentos.py VIDEO planos.csv [LIMIAR]` | quantos enquadramentos diferentes o vídeo usa: o quadro do meio de cada plano, numa miniatura de 48 × 27 em cinza, sem a legenda; planos parecidos (correlação de 0,80 ou mais) contam como o mesmo enquadramento. Conta aproximada (a mesma imagem com um zoom bem diferente conta como outra). Desde 03/12/2026; o Custki "Cidade" deu 605 em 666 planos (`referencias/custki-e-nossa-producao.md`). Testes: `ferramentas/test_contar_enquadramentos.py` |

Comprima o `quadros.csv` antes de salvar no repositório (`gzip -9`).

**A conferência do padrão do canal** (desde 03/12/2026, quando o usuário
aprovou o vídeo modelo):

```
python3 -I ferramentas/conferir_padrao.py VIDEO.mp4 [--movimento PASTA] [--sem-medir]
```

Mede o vídeo com o `medir_movimento.py` e o `medir_cores.py` (as medidas vão
para a pasta `movimento` ao lado do vídeo, com o `quadros.csv` já comprimido,
e para o `cores.txt`), lê o `VIDEO-medidas.json` que o `montar_teste.py` grava
ao montar (cortes por minuto e plano mediano da montagem, música abaixo da
voz, volume e palavras por minuto) e compara tudo com os alvos de
`cerebro/modelo/alvos.json`. A tabela vai para a tela e para o
`conferencia.txt`. Sai com código 1 se uma regra ficar fora; as metas só
avisam. `--sem-medir` usa o `quadros.csv(.gz)` que já está na pasta. Com
`--movimento movimento-x`, os arquivos levam o mesmo sufixo (`cores-x.txt`,
`conferencia-x.txt`). Testes: `ferramentas/test_conferir_padrao.py`.
Testes: `python3 -I -m pytest -q ferramentas/test_medir_movimento.py`. Um deles monta um vídeo
com zoom e pan de tamanho conhecido e confere se a medida acerta. Até 03/12/2026, a ferramenta
media a câmera lenta com uns 25% do valor certo (somava, quadro a quadro, movimentos de menos
de 1 pixel, e o texto parado da legenda puxava a medida para zero); as medidas foram refeitas.

### A expressividade de uma voz (`medir_voz.py`)

Mede como uma voz fala, palavra por palavra. Serve para a voz de uma
referência (a voz separada da música pelo Demucs, com a transcrição do
`transcrever.py`), para uma narração nossa (com o `alinhamento.json` da
ElevenLabs ou o `.json` do `voz_pronta.py`) e para uma gravação do usuário.

```
python3 -I ferramentas/medir_voz.py AUDIO PALAVRAS.json [--de S] [--ate S] [--janela S] [--exemplos N] [--json SAIDA.json]
```

- `PALAVRAS.json`: a transcrição (`{"words": [...]}`) ou o alinhamento da
  ElevenLabs (o tempo de cada letra).
- `--de` e `--ate` medem só um trecho; `--janela 120` mede também em janelas de
  2 minutos, para ver se a voz muda ao longo do vídeo; `--exemplos` lista as
  palavras mais destacadas.
- O que cada medida quer dizer está na tabela de
  `producao/testes/2026-12-03-narrador-expressivo/LEIAME.md`, parte 2. As do
  Custki estão em `analises/01-custki-cidade-proibido-cobrir-o-rosto/voz/`.
- O tom é medido com o pyin do librosa; ele pode errar em sussurro e grito, e
  as sílabas são contadas pelos grupos de vogais (erra pouco em ditongos).
- **Os períodos** (da maiúscula até o ponto, "!" ou "?"; reticências só
  fecham o período quando a palavra seguinte começa com maiúscula; as aspas
  não contam): o tom do começo (a mais alta das 2 primeiras palavras) em
  relação ao tom do período, a parte dos períodos que começa 3 semitons ou
  mais acima, o salto desde o fim do período anterior, o volume do começo, o
  tom do fim, a parte que sobe no fim e a pausa entre um período e o seguinte.
  Só contam os períodos de 4 palavras ou mais. O tom do fim varia de uma
  versão para a outra da mesma gravação: em alguns períodos, o pyin perde a
  última palavra (a voz fica rouca no fim). Para comparar finais, compare
  período por período.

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
(`producao/avatar/oficial/`) e as folhas dos personagens das cenas para a
montagem:

- apaga a névoa quase invisível e os pontinhos soltos em volta do personagem;
- deixa o corpo 100% opaco;
- pinta os pixels transparentes com a cor da borda mais próxima, para não
  aparecer contorno colorido quando a imagem é aumentada ou diminuída;
- corta as folhas 2x2 em 4 arquivos cada, com os nomes da lista `FOLHAS`: as
  3 folhas de expressões do Kromo (`expressao-feliz.png` etc.), as 2 do Kromo
  zumbi (`expressao-zumbi-feliz.png` etc.) e a folha da aluna do vídeo 01
  (`aluna-gritando.png`, `aluna-virando-zumbi.png`, `aluna-zumbi.png` e
  `aluna-zumbi-andando.png`).

```
python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial PASTA_SAIDA
python3 -I ferramentas/avatar_pecas.py producao/avatar/oficial roteiros/01-zero-vira-zumbi/imagens PASTA_SAIDA
```

Com várias pastas de entrada, as peças de todas vão para a mesma saída. Uma
folha nova só é cortada se o nome do arquivo estiver no `FOLHAS`.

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
python3 -I ferramentas/montar_teste.py producao/testes/PASTA [--json NOME] [--pecas PASTA_DAS_PECAS] [--previa]
```

`--json` usa outro arquivo da pasta no lugar do `montagem.json` (para guardar
duas versões do mesmo teste; a prévia vai para `PASTA/previa-NOME/`).

**A receita do canal:** com `"base": "cerebro/modelo/montagem-base.json"` no
`montagem.json`, a câmera, a cor, a legenda, o tratamento da voz e a música
vêm de lá (a receita do vídeo modelo); o json do vídeo só escreve o que é
dele, e o que ele escreve vale por cima da base (as partes que são
dicionários se juntam chave por chave). Ao terminar, o script grava
`VIDEO-medidas.json`, que o `conferir_padrao.py` (parte 3) compara com os
alvos do canal. A legenda do vídeo modelo é em minúsculas, como a do Custki
(`"fonte": "Montserrat Black"`, `"caixa": "baixa"`, `"linha_de_base": 0.9`;
a fonte está em `ferramentas/fontes/`, com a licença OFL), e os personagens
recortados andam mais que o cenário (`"profundidade"` na câmera).

- A narração vem da ElevenLabs com o tempo de cada letra (`/with-timestamps`),
  gerada com o `narrar.py` (abaixo). O script confere se a voz leu exatamente o
  roteiro, encurta as pausas, abre as pausas pedidas no ponto mais quieto
  entre as palavras, ajusta o ritmo (em sílabas por segundo ou em palavras por
  minuto) e, se pedido, passa a voz pelo compressor. Com `"tratamento"` no
  `narracao`, ela segue o caminho novo, sem compressor nem esticador (abaixo).
- Um corte por linha do roteiro, um pouco antes da primeira palavra dela.
- Legenda de uma palavra por vez; as palavras-chave ficam em vermelho.
- "Música para N s" na coluna Som: a música some do fim da linha até N s
  depois. Efeitos com som pronto, feitos pelo script: `chiado de alto-falante`,
  `gemido de zumbi`, `rangido longo`, `rebobinar` e `trovão` (os outros
  aparecem como aviso). O volume de cada um, em relação à voz, fica em
  `NIVEL_DOS_EFEITOS`. O efeito entra no começo do corte, ou numa palavra da
  linha: `"efeitos_em": {"trovão": "perigoso"}` no corte; com
  `{"trovão": {"quando": "do ano", "no_fim": true}}`, entra quando a palavra
  termina, na pausa depois da frase. Um estalo forte vai sempre na pausa: em
  cima da fala, ele cobre as palavras (medido no primeiro minuto do vídeo 01,
  `producao/testes/2026-12-03-primeiro-minuto/`).
- Volume final de −14 LUFS. No fim, o script mostra as medidas para comparar
  com o C: palavras e cortes por minuto, música abaixo da voz e volume.
- `--previa` salva, em segundos, quadros de cada corte em `PASTA/previa/`:
  `plano-NNa.jpg` (aos 60% do corte), `plano-NNb.jpg` (no fim) e
  `plano-NNr.jpg` (no meio do rebobinar, quando tem).
- Sem `--pecas`, as peças são geradas com o `avatar_pecas.py`: as do Kromo
  (`producao/avatar/oficial/`) e as das pastas da lista `"folhas"` do json.

### Opções do `montagem.json`

Os exemplos mais completos são `producao/testes/2026-12-03-movimento/montagem-v2.json`
e `producao/testes/2026-12-03-gancho-chatgpt/montagem.json` (com as imagens do
ChatGPT, a aluna recortada correndo e virando zumbi e o relógio da própria
imagem).
As linhas contam a partir de 1, na ordem do bloco do roteiro. Um trecho que
pega mais de um bloco usa `"trechos": [{"bloco": "0:00 · Gancho do futuro",
"linhas": 17}, {"bloco": "0:35 · O mundo em piadas", "linhas": 4}]` no lugar de
`"bloco"` e `"linhas"`; as linhas continuam contando do 1, seguidas, de um
bloco para o outro (exemplo: `producao/testes/2026-12-03-primeiro-minuto/`). O que cada
movimento faz, com o nome dele no json, está em `cerebro/biblioteca/movimento.md`
(parte 5) e no vídeo `cerebro/biblioteca/catalogo/movimentos.mp4`.

**Câmera e cor** (valem para todos os cortes):

- `"camera": {"zoom_base", "deriva_zoom", "deriva_pan", "soco", "soco_duracao"}`:
  a receita da câmera (`cerebro/biblioteca/movimento.md`, parte 3). Os cortes sem
  `zoom` próprio deslizam devagar; `soco` é o tranco de zoom no começo do
  corte (cada corte pode ter o seu `"soco"`; 0 desliga). O zoom nunca fica
  abaixo de 1. O `deriva_pan` é medido na tela: num corte com zoom, a câmera
  anda menos na imagem (dividido pelo zoom do meio do corte), para andar o
  mesmo tanto na tela (desde 03/12/2026).
- `"cor": {"saturacao": 1.6}`: deixa o cenário mais vivo (cada corte pode ter
  a sua `"saturacao"`). Use quando a imagem medir menos de 0,40 de saturação
  (`medir_cores.py PASTA_DE_IMAGENS`); a nota de cada cenário na biblioteca
  diz o fator que leva ele a uns 0,42.

**Peças de outros personagens:** `"folhas": ["roteiros/01-zero-vira-zumbi/imagens"]`
são as pastas com as folhas 2x2 dos personagens das cenas, com fundo
transparente. Os nomes das peças estão no `FOLHAS` do `avatar_pecas.py`.

**Narração** (`narracao`):

- `audio` e `alinhamento`: a voz e o tempo de cada letra, como o `narrar.py`
  salva (`narracao-bruta.mp3` e `alinhamento.json`). Com uma gravação por
  bloco, os dois viram listas, na mesma ordem; as gravações são emendadas com
  `"entre_gravacoes"` segundos de silêncio (0,5, se não disser), e o
  tratamento e as pausas passam pelo trecho inteiro, como se fosse uma
  gravação só.
- `max_pausa`: a pausa mais longa entre palavras, em segundos.
- O ritmo: `"silabas_por_segundo": 7.0` (a velocidade medida no Custki, sem
  contar as pausas de 0,25 s ou mais) ou, no lugar dele, `ppm` (palavras por
  minuto, o jeito antigo). A voz é acelerada até 25% ou freada até 15%, sem
  mudar o tom.
- `"compressor": {"limiar_db": -30, "razao": 4}` (ou `true`, com esses
  valores): deixa o volume da voz parelho, como o dos vídeos do YouTube; na
  voz 3, ele leva a diferença entre as palavras de uns 14 dB para uns 4.
  Também aceita `ataque_ms` e `soltura_ms`.
- `pausas`: `{"linha": segundos}` fixa a pausa antes daquela linha (para uma
  revelação ou um número da contagem não passar rápido demais). A pausa entra
  no ponto mais quieto entre as duas palavras, com a voz sumindo e voltando em
  20 milésimos. Se ali não há silêncio (a voz emendou as palavras), o script
  avisa: a palavra de antes pode soar cortada. Foi o que cortou o "zero" do
  gancho; o certo, nesse caso, é pedir a pausa no próprio texto (reticências)
  ou tirar a pausa.
- Marcas de emoção do eleven_v3 no pedido, como `[excited]` ou `[whispers]`:
  o script tira elas antes de conferir o texto e de fazer a legenda.
- `"silenciar": [{"gravacao": 1, "de": 3.905, "ate": 4.2, "o_que": "..."}]`:
  zera esses trechos da gravação (contando do 1; sem `gravacao`, a primeira),
  nos tempos da gravação como veio, antes do tratamento. O tamanho do áudio e
  o tempo das palavras não mudam, e a voz some e volta em 12 milésimos, sem
  estalo. Serve para tirar um som que a voz fez e que não está no texto, como
  o "hum" ou o "ãh" grave que a voz 3 pôs antes de algumas palavras do gancho
  do vídeo 01. Quem acha esses sons é o `sons_fora_do_texto.py` (seção 9).
  `o_que` é só uma nota. Exemplo: `producao/testes/2026-12-03-primeiro-minuto/montagem.json`.

**O tratamento da voz** (`"tratamento"` no `narracao`; o caminho novo, de
03/12/2026; exemplo: `producao/testes/2026-12-03-voz-tratada/montagem.json`).
No lugar do compressor e do esticador (rubberband), que distorciam a voz, ela
passa pelo `tratar_voz.py`, nesta ordem:

1. `"realce_do_comeco": {"tom_st": 3.5, "maximo_st": 3.5, "teto_st": 6.0, "volume_db": 1.5}`:
   as 2 primeiras palavras de cada período da narração (de 4 palavras ou
   mais, fora das falas entre aspas) sobem de tom até ficar `tom_st` semitons
   acima do tom do período, no máximo `maximo_st` a mais; o tom volta ao
   normal em 0,15 s. O período que já começa com um pico de `teto_st`
   semitons fica como está. A subida usa o PSOLA do Praat só no trecho
   realçado; o resto da voz fica igual, amostra por amostra. As 2 palavras
   ganham `volume_db` a mais.
2. A velocidade, pelo atempo do ffmpeg: `silabas_por_segundo` (ou `ppm`), como
   no caminho antigo; sem nenhum dos dois, a voz fica na velocidade em que
   veio.
3. As pausas, já na velocidade nova: `"pausa_entre_periodos": 0.35` entre um
   período e o seguinte; as `pausas` pedidas, quando são maiores;
   `"pausa_reticencias": 0.35` nas reticências de dentro do período; as
   outras, até `max_pausa`.
4. O volume igualado palavra por palavra: `"forca": 0.85` (quanto do caminho
   até o volume mediano cada palavra anda) e `"limite_db": 8` (o máximo, para
   cima ou para baixo). A medida é a sílaba mais forte da palavra (`"medida":
   "pico"`; `"media"` usa a palavra inteira) e inclui o vão até o ponto mais
   quieto entre ela e a vizinha, onde fica a vogal que o alinhamento deixou
   de fora. As palavras com menos de 80 ms na gravação não sobem nem descem
   além das vizinhas.
5. `"passa_altas_hz": 70`, que tira o ronco de baixo.

Precisa do `praat-parselmouth`, que o ambiente da nuvem instala desde
03/12/2026 (numa máquina sem ele: `pip install praat-parselmouth`). Os testes:
`ferramentas/test_tratar_voz.py`.

**Vozes com filtro:** `"megafone": [linhas]` e `"alto-falante": [linhas]`.
Só as palavras entre aspas dessas linhas ganham o som; o resto continua com a
voz normal. O antigo `"voz_alto_falante"` (linhas contando de 0, linha
inteira) ainda funciona.

**Música:** uma só, com `"musica"`, ou várias, com `"musicas"`:
`{"nome": {"arquivo", "url", "credito", "comeco", "tique_taque"}}`, mais
`"musica_geral": {"abaixo_da_voz_db", "passa_altas_hz"}`. O item
"música: NOME" na coluna Som troca a música a partir daquela linha (se a linha
também tem "efeito: rebobinar", a música nova entra depois do rebobinar).
`"tique_taque": true` põe um tique-taque por cima daquela música. `"final"`:
segundos de imagem e música depois da última palavra.

**Cada corte** (`planos`):

- `fundo`, `zoom` [começo, fim] e `centro` [x, y], em frações da imagem;
  `curva_zoom` (o nome de uma curva) e `centro_fim` (a câmera anda até lá).
- `desfoque` (raio em pixels) e `escurecer` (de 0 a 1): para o fundo atrás de
  um close do Kromo.
- `"efeito": "lembranca"`: tom de foto antiga, com as bordas escuras.
- `tremor`: segundos de tremor no começo do corte.
- `"divide": {"em": "a única", "antes": {...}, "depois": {...}}`: a linha vira
  dois cortes. O segundo entra na palavra (ou expressão) `em` da própria
  linha, que não pode ser a primeira; `antes` e `depois` trocam o que muda em
  cada metade (`zoom`, `centro`, `camadas`, `fundo`, `efeito`...), e o resto
  vem do plano. Para desligar algo do plano numa metade, use 0 ou `null`
  (`"desfoque": 0`, `"curva_zoom": null`) ou uma lista vazia (`"camadas": []`).
  O segundo corte não repete o `rebobinar` nem o `tremor`, e cada corte ganha
  o seu soco. Uma camada com `quando` tem de estar na metade em que a palavra
  cai. O som não muda: a música, os efeitos e as paradas continuam por linha.
  `o_que` é só uma nota. Serve para a linha longa (mais de 4 s numa imagem
  só) não derrubar os cortes por minuto. Exemplo:
  `producao/testes/2026-12-03-primeiro-minuto/montagem-cortes.json`.
- `"rebobinar": {"duracao", "de"}`: o corte começa com o vídeo voltando, com
  cara de fita, por `duracao` segundos, mostrando `de` segundos de trás para
  frente.
- `camadas`: o que vai por cima do fundo. Qualquer camada aceita `quando`
  (uma palavra ou frase da linha, ou segundos: a camada aparece nesse ponto),
  `no_fim: true` (com uma palavra: quando ela termina, e não quando começa) e
  `atraso` (segundos a mais). As `acoes` e as `trocas` das peças aceitam os
  mesmos três.

**Tipos de camada:**

| Tipo | O que faz | Campos |
|---|---|---|
| `peca` | uma peça (do Kromo ou de outro personagem recortado), com sombra no chão | `peca`, `x`, `base`, `altura`; `zumbi: true` pinta a pele do rosto de verde (o tapa-buraco de antes; o Kromo zumbi tem peças próprias, `expressao-zumbi-*` e `pose-zumbi-andando`); `espelhar: true` vira a peça. Movimento: `entra`, `acoes`, `respira`, `balanca`, `fala`, `chaves`, `trocas` (com `funde` para transformação) e `obturador` (`cerebro/biblioteca/movimento.md`, parte 5) |
| `tela` | um número ou o gabarito dentro do telão | `caixa` [x0, y0, x1, y1], `centro`, `numero` ou `gabarito: true`; `mascara_escura: true` desenha só na parte escura do telão, sem cobrir quem está na frente, e `limiar` (padrão 50) diz o que conta como escuro: um telão mais claro pede mais (o da cena 3 do vídeo 01 pede 65); `pulo: true` faz o número entrar com um pulo |
| `carimbo` | um texto carimbado, torto | `texto`, `x`, `y`, `tamanho`, `angulo` |
| `xis` | um X vermelho, desenhado em dois riscos | `x`, `y`, `tamanho` |
| `nota` | um zero vermelho escrito à mão, aos poucos | `x`, `y`, `tamanho`, `duracao`, `angulo`, `grossura`; `circulo: true` faz uma volta em torno |
| `relogio` | um relógio de parede | `cx`, `cy`, `raio`, `hora`, `minuto`; `ate` [h, m] e `duracao` fazem os ponteiros correrem; `aro`, `fundo` |
| `titulo` | um título em cima da tela | `texto`, `y`, `tamanho`; `cor`, `contorno` (a cor da borda; preta, se não disser) e `sombra: false` (sem a sombra preta), para um texto impresso no cenário, como o nome da festa na faixa |
| `ranking` | o ranking da sala (teste de 20 s) | ver `producao/testes/2026-12-03-teste-20s/montagem.json` |
| `clarao` | o clarão do relâmpago: a imagem inteira clareia por instantes (a legenda fica por cima) | `quando`, `no_fim`, `atraso`; `claroes` (padrão `[[0, 0.06], [0.13, 0.2]]`: dois clarões, em segundos desde o começo) e `forca` (padrão 0,55). Mais de 3 clarões por segundo pode fazer mal a quem tem sensibilidade à luz: não passe disso |

Testes: `python3 -I -m pytest -q ferramentas/test_montagem.py ferramentas/test_movimento.py
ferramentas/test_montar_teste.py`.

Duas versões na mesma pasta: `--json NOME` monta a partir de `PASTA/NOME`, e o
`"saida"` do json dá o nome do vídeo (exemplo: o `montagem.json` e o
`montagem-cortes.json` do primeiro minuto do vídeo 01). Ao fim, o script lista
cada corte com a linha de onde ele saiu.

### Um vídeo inteiro, bloco a bloco (`cenas_para_montagem.py`)

Para um vídeo de 25 min, escrever cada `montagem.json` à mão não dá. As cenas
ficam numa lista curta (um `.jsonl` por gravação da narração, uma linha do
roteiro por linha do arquivo: o cenário, quem aparece, o tamanho, as trocas de
expressão e as ações em palavras da linha), e o programa escreve os
`montagem.json`, com o movimento que falta: toda peça respira e balança; o
Kromo pula de leve nas palavras; a primeira peça de um cenário novo entra na
tela e as outras dão um pulinho logo depois do corte (como nos gráficos de
movimento dos Shorts do Custki). Também confere se as palavras das ações estão
na narração e se as imagens existem.

```
python3 -I ferramentas/cenas_para_montagem.py producao/video-01/video.json
python3 -I ferramentas/montar_teste.py producao/video-01/blocos/BLOCO [--previa]
```

O `video.json` diz o roteiro, as imagens, a narração, as músicas (o nome do
"música: X" do roteiro e o arquivo) e os blocos (`linhas_do_roteiro`: de, até).
O formato de uma cena está no começo do programa. Testes:
`ferramentas/test_cenas_para_montagem.py`.

Com os blocos montados, o `juntar_video.py` emenda a abertura (`"abertura"` no
`video.json`) e os blocos num vídeo só (`"video"`), sem recodificar a imagem, e
grava o `VIDEO-medidas.json` do vídeo inteiro (cortes somados, o resto em média
pesada pela duração, volume medido de novo), que o `conferir_padrao.py` lê.

```
python3 -I ferramentas/juntar_video.py producao/video-01/video.json
```

Testes: `ferramentas/test_juntar_video.py`.

## 9. Audição de vozes

O `audicao_vozes.py` monta um vídeo para comparar vozes: para cada voz, um
cartão com o número, o nome e de onde ela vem, e a amostra tocando. As amostras
ficam todas no mesmo volume (−16 LUFS), para a comparação ser justa.

```
python3 -I ferramentas/audicao_vozes.py producao/voz/audicao.json producao/voz/audicao-vozes.mp4
```

O formato da lista está no começo do script. A audição atual e a tabela das
vozes estão em `producao/voz.md`. Para comparar versões de uma mesma voz, a
lista aceita `"rotulo"` (o texto grande do cartão, como "VERSÃO", no lugar de
"VOZ"), e cada amostra aceita o seu `"titulo"` (como "NOVA A") e a sua
`"frase"` (o texto pequeno, por exemplo com as medidas). O nome diminui
sozinho se não couber. Exemplo:
`producao/testes/2026-12-03-narrador-expressivo/audicao.json`.

### Gerar uma narração e preparar como no vídeo

```
python3 -I ferramentas/narrar.py PASTA               # mostra o tamanho do pedido; não gasta
python3 -I ferramentas/narrar.py PASTA --confirmar   # gera (gasta créditos da ElevenLabs)
python3 -I ferramentas/voz_pronta.py PASTA_DO_TESTE PASTA SAIDA.wav [--json montagem.json]
```

- O `narrar.py` lê o `PASTA/pedido.json` (voz, modelo, ajustes, semente e
  texto; o formato está no começo do script) e salva a voz e o tempo de cada
  letra. No eleven_v3, o texto aceita marcas de emoção; o
  eleven_multilingual_v2 leria as marcas em voz alta, e o script recusa.
  Custo medido em 03/12/2026: 0,44 crédito por caractere, nos dois modelos.
  Para uma gravação continuar outra (um bloco novo do mesmo vídeo), o pedido
  aceita `"previous_text"` (o fim do texto de antes) e `"next_text"` (o
  começo do de depois): a voz acerta a entonação por eles, mas não os lê, e
  eles não são cobrados (exemplo:
  `producao/testes/2026-12-03-primeiro-minuto/narracao-mundo/pedido.json`).
- O `voz_pronta.py` passa essa voz pela mesma preparação do teste (pausas,
  ritmo e compressor, ou o tratamento, do `narracao` do json) e salva só a
  voz (com `-` no lugar da PASTA, usa a narração do próprio json, que pode ter
  várias gravações), com o tempo de cada palavra (`SAIDA.json`), para ouvir, medir com o
  `medir_voz.py` e comparar com o `audicao_vozes.py` antes de montar o vídeo.
  No tratamento, o `tratar_voz.py` também tem `agudos_db` (a energia acima de
  7 kHz em relação à fala; sobe com chiado e distorção) e `crista_db` (o pico
  em relação ao volume médio; cai quando a voz é muito comprimida), para
  conferir se a voz não piorou.

### Sons fora do texto (`sons_fora_do_texto.py`)

```
python3 -I ferramentas/sons_fora_do_texto.py PASTA_DA_NARRACAO [--gravacao N] [--detalhe]
```

Depois de gerar uma narração, e antes de montar: lista os vãos entre as
palavras com voz grave que não é palavra (o tom abaixo de 0,8 do normal, por
50 ms ou mais). É o "hum" ou o "ãh" que a voz 3 às vezes põe antes de uma
palavra, depois de uma pausa; no gancho do vídeo 01 foram três, e o usuário
ouviu um (03/12/2026). Para cada achado, o script mostra o vão quadro a quadro
e um trecho no formato do `"silenciar"`. **Confira antes de silenciar:** o
começo de uma palavra que o alinhamento marcou errado também aparece. Na
gravação do gancho, dos 5 achados, 3 eram sons fora do texto e 2 eram
palavras: o "E" de "E naquela", que o alinhamento pôs antes da hora, e o "e"
esticado de "cento e doze". O `--detalhe` mostra o tom, o volume e os
formantes: o "e" de ligação é um "i" (F2 perto de 2200 Hz); o "hum" tem F1
baixo (uns 250 Hz) e F2 de 1100 a 1400; o "ãh", F1 perto de 550. O trecho
certo começa onde o volume da palavra de antes cai e termina onde a palavra
seguinte começa de verdade. Testes: `ferramentas/test_sons_fora_do_texto.py`.

## 9b. O guia de narração

Quando o usuário narra, o guia (`producao/voz/guia-de-narracao.md` e a
página `producao/voz/guia-de-narracao.html`) mostra o texto de uma parte do
roteiro, bloco por bloco, com a meta de tempo, as palavras para destacar e a
dica de voz de cada personagem.

```
python3 -I ferramentas/guia_narracao.py roteiros/01-zero-vira-zumbi/narracao-dicas.json
```

O script reescreve só o trecho entre `<!-- texto:inicio -->` e
`<!-- texto:fim -->` dos dois arquivos. As notas de cada bloco e as dicas das
falas ficam no json (o formato está no começo do script). Depois, publique a
página de novo no mesmo link (está no `.md`). Testes:
`python3 -I -m pytest -q ferramentas/test_guia_narracao.py`.

## 10. O cérebro e a biblioteca visual

O cérebro do canal (`cerebro/`, mapa em `cerebro/LEIAME.md`) tem fontes
escritas à mão (`regras.md`, `temas.md`, `prompt.md`, `biblioteca.json`,
`chatgpt/pedidos.md`) e partes que saem delas por script. Depois de mudar uma
fonte, refaça o que sai dela e rode o teste:

```
python3 -I ferramentas/cerebro_assets.py kromo                       # o Kromo mudou
python3 -I ferramentas/cerebro_assets.py cenario IMAGEM --nome NOME  # cenário novo
python3 -I ferramentas/cerebro_assets.py personagem FOLHA --nome NOME # folha de um personagem novo
python3 -I ferramentas/pranchas.py
python3 -I ferramentas/referencia_cenarios.py                      # a imagem 04 do ChatGPT
python3 -I ferramentas/biblioteca_visual.py
python3 -I -m pytest -q ferramentas/test_cerebro.py ferramentas/test_cerebro_assets.py
```

- `cerebro_assets.py`: as imagens leves de `cerebro/assets/`. `kromo` recorta
  cada expressão e cada pose do Kromo (as peças saem de
  `producao/avatar/oficial/` com o `avatar_pecas.py`) e salva em WebP, com
  480 px de altura; `cenario` põe um cenário em 1280 × 720; `personagem` limpa
  a folha de um personagem como as peças (sem a névoa em volta) e salva em
  WebP, com 480 px de altura.
- `pranchas.py`: as 8 pranchas de `cerebro/biblioteca/pranchas/`, imagens com
  o id de cada item embaixo, para a IA olhar a biblioteca (ela não abre a
  página nem assiste vídeo). As tiras dos movimentos saem do motor de
  verdade.
- `referencia_cenarios.py`: a `cerebro/chatgpt/referencias/04-cenarios-e-figurantes.jpg`,
  a imagem dos lugares e das pessoas do fundo para o projeto do ChatGPT: as
  imagens dos testes que estão no estilo, sem texto, com as cores reforçadas
  até a saturação de 0,42.
- `biblioteca_visual.py`: a `cerebro/biblioteca/biblioteca-visual.html`. A
  página é o modelo `ferramentas/biblioteca_visual_modelo.html` com os dados
  dentro (a biblioteca, os blocos e modelos de prompt, as curvas, as cores
  medidas). Mudou o jeito da página: mexa no modelo. Mudou o conteúdo: mexa
  nas fontes. Para publicar a página com os arquivos ao lado, gere com
  `--assets assets --saida PASTA/biblioteca-visual.html`
  (`cerebro/biblioteca/LEIAME.md`, "Quando atualizar").
- `test_cerebro.py`: confere se todo prompt de imagem (os exemplos do cérebro
  e as `imagens.md` dos vídeos) começa com uma linha de tema da tabela, quando
  é cenário ou cena, e termina com um bloco de estilo inteiro; se a tabela de
  temas bate com a biblioteca; se os ids são únicos; se tudo o que a
  biblioteca cita existe; e se as imagens da `04` do ChatGPT têm saturação de
  0,40 ou mais.

O vídeo do catálogo de movimentos (`cerebro/biblioteca/catalogo/movimentos.mp4`)
sai de outro script; refaça quando o motor ganhar ou mudar um movimento, uma
curva ou uma peça:

```
python3 -I ferramentas/catalogo_movimentos.py cerebro/biblioteca/catalogo/movimentos.mp4 [--pecas PASTA]
```

A lista dos movimentos fica em `DEMOS`, no começo do script.

## Postagem no YouTube (05/12/2026)

| Comando | O que faz |
|---|---|
| `postar_youtube.py roteiros/PASTA/postagem.json [--canal] [--confirmar]` | Confere o pacote (título até 100, crédito da música, 3 hashtags, thumbnail até 2 MB, hora 2 h depois, `"aprovado": true`); com `--canal`, lê o canal do token; com `--confirmar`, envia como privado agendado, põe thumbnail, legenda e playlist e confere. Grava o `video_id` no pacote e nunca envia duas vezes |
| `desempenho_youtube.py CANAL [--dias 28]` | Só leitura: visualizações, retenção, inscritos e traços do título de cada vídeo, em `referencias/dados/desempenho/` (as estatísticas pedem a YouTube Analytics API ligada) |
| `legenda_do_video.py producao/video-01/video-1080p60.json` | A legenda .srt do vídeo inteiro e o começo de cada bloco (para os capítulos), refazendo só a preparação da narração (uns 3 s por bloco) e somando a duração real das partes. Rode depois do `juntar_video.py` |
| `youtube.py` | A biblioteca: token, envio resumível, thumbnail, legenda, playlist, horários aprovados (`proximo_horario`), `.srt` a partir das palavras e as estatísticas |

As chaves vêm de `YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_TOKEN_<CANAL>` e nunca são impressas.

## Thumbnail: o texto (edição)

| Comando | O que faz |
|---|---|
| `thumbnail.py RECEITA.json [...]` | Põe o texto na imagem do ChatGPT pela receita (fonte, altura, cor, contorno, brilho, sombra, inclinação, tremido), sempre dentro de uma margem de 4%, e exporta em JPG 1280x720 com menos de 2 MB, mais a versão do tamanho do celular (`-celular.png`). Avisa quando as letras têm menos de 15% da altura, quando falta contraste sem contorno e quando o texto entra no canto da duração. Fontes em `ferramentas/fontes/` (Google Fonts, licenças junto). Exemplo: `roteiros/01-zero-vira-zumbi/thumbnail/emocao-dirigida/` |

## Google Drive (`drive.py`)

Lê e baixa do Drive do usuário (só a conta Arthur77atendimento@gmail.com), pela API oficial.
Só lê: não envia, não copia, não apaga. Credencial no ambiente (`GDRIVE_CLIENT_ID`,
`GDRIVE_CLIENT_SECRET`, `GDRIVE_TOKEN`). As pastas novas não abrem por link (gdown e curl
não baixam): use este programa.

```
python3 -I ferramentas/drive.py conta                 # a conta, o espaço e o escopo
python3 -I ferramentas/drive.py listar ID_DA_PASTA    # nome, tamanho e ID de cada item
python3 -I ferramentas/drive.py baixar ID SAIDA       # baixa um arquivo pelo ID
```

## pedidos_zip.py (10/12/2026)

`python3 -I ferramentas/pedidos_zip.py roteiros/<short>/imagens.md SAIDA.zip "Nome do Short"`:
o zip dos pedidos de imagem para o usuário gerar no ChatGPT (regra de 06/12/2026): um
`prompts.txt` com o número de cada pedido, o nome do arquivo, o que anexar e o prompt, e a
folha de 4 vistas do Kromo com o número do pedido no nome. Pula os cenários da biblioteca fixa.

## checar_palavras.py (11/12/2026)

`python3 -I ferramentas/checar_palavras.py producao/shorts/<nome>/short.json`: antes de montar, confere se
cada palavra de ação, troca, texto ou camada está no corte certo da linha (com "divide"). Sem saída = certo.
O `montar_teste.py` para no meio quando isso falha; rodar antes economiza uma montagem.

- `conferir_acoes.py VIDEO PALAVRAS.json PASTA` (25/12/2026): um quadro em cada palavra de ação ou quantidade da narração, em folhas, para conferir se a imagem faz o que a voz diz. Obrigatório antes de postar vídeo 3D.
