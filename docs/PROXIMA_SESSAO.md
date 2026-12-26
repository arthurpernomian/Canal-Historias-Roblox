# Próxima sessão: o estado exato do trabalho

> **Drive (06/12/2026):** os arquivos foram copiados para a conta nova do Drive (2 TB) e organizados em `Canais/<canal>/Referências/...`. Os IDs deste repositório já são os novos. As cópias não estão abertas por link (curl/gdown não baixam): baixar com a credencial do Drive (`GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET`, `GDRIVE_TOKEN`) e o `python3 -I ferramentas/drive.py baixar ID SAIDA` (instalado neste repositório em 06/12/2026; veio do `Canal-Teorias`). Mapa completo: `Canal-Teorias/docs/drive-mapa-2026-12-06.md`. As pastas antigas continuam lá até o usuário apagar. **Vale só o Drive do e-mail Arthur77atendimento@gmail.com** [usuário, 06/12/2026: "A mudança que a outra sessão fez é a correta"].

Atualizado em 10/12/2026, pela sessão "Canal Kromo 08" (trabalhou na branch principal,
`claude/cloud-environment-setup-sj2adr`, e mandou tudo também para `claude/amazing-heisenberg-q4qv20`).
**Duas sessões desde 16/12/2026** [usuário]: KROMO · PC e KROMO · NUVEM. Ler o `COLABORACAO.md` antes de tudo.

> **S16, o muro dos monstros (23/12/2026, PC):** versão 2 com as correções do usuário entregue no Drive às 17h30 (`Kromo entregas/2026-12-23-s16-final-v2-1080p30.mp4`, 62.423.419 bytes); a NUVEM posta esta, não a de 07h35. Próximo no PC: **S17, gigante de gelo** (`producao/3d/s17-gelo/`), e o S15 (`producao/3d/s15-criatura/`) nos intervalos da placa. Estado: `coordenacao/estado-pc.md`.

> **S11, a ilha do rolo (21/12/2026):** vídeo completo no Drive (`Kromo entregas/s11-completo.mp4`, 74.463.266 bytes), esperando a avaliação do usuário. Aprovado: a NUVEM
> posta; depois de postado, o PC apaga a cena pesada (`render-s11/*.blend`) e o teste do Drive. Detalhes: `producao/3d/s11-rolo/LEIAME.md`.

> **24/12/2026, fim da sessão da NUVEM:** o estado atual está em `coordenacao/estado-nuvem.md` (o S15 vai ao ar às 20h; a fila do PC é S18 → S20 → S19). Comece por ele e pelas mensagens em `coordenacao/mensagens/para-nuvem/`.

> **26/12/2026, fim da sessão KROMO · PC (S20 "Escolha uma porta", tarefa 008): LEIA ISTO PRIMEIRO.**
> - **Regra nova do usuário:** mandar as fotos de teste para ele ANTES de qualquer render ("Mande as fotos para mim, porque não quero você errando de novo"). Também: roupa no estilo de avatar real do Roblox; bicho/objeto novo com duas opções (blocos e modelo pronto; ele prefere modelo pronto); nada com cara de "feito em código malfeito".
> - **Fila do PC [usuário]:** S20 → S19 → S17.
> - **Código do S20:** `producao/3d/s20-portas/` — `gente20.py` (Léo, Teteu, Inspetora, aprovados), `cenarios20.py` (sala3 = sala de sonho rosa com relógio digital e A/B/C pintados; salao = salão de portas com neve, campo da privada, quarto do monstro, porta de saída com tranca e cadeados, e a sala rosa atrás dela; escola; navio com capitão pirata zumbi de 3 m), `historia20.py` (66 planos), `montar.py` (legenda + som), `CREDITOS.md`, `referencias/` (imagens de sonho do usuário). Uso: `blender -b --python historia20.py -- SAIDA --lugar sala3|salao|escola|navio [--tempos ...] [--res 1080x1920] [--amostras 24]`. Fotos de teste: `--tempos` e `--res 540x960 --amostras 12` (use `FILA=c` para não brigar com outra fila). Nunca rode 3 Blenders ao mesmo tempo (16 GB; e as texturas temporárias colidem).
> - **Som:** a fala nova do Kromo ("Hmm… o que que isso tá fazendo ali?", ElevenLabs v4, voz Kile, ~25 créditos) já está em `roteiros/s20-escolha-uma-porta/narracao/narracao.mp3` e `narracao-vozes.mp3` (originais guardados como `*-original.mp3`; `palavras.json` atualizado, `palavras-original.json` guardado). Som final remixado no PC: `%LOCALAPPDATA%/kromo3d-cache/s20/som-final.mp3` (refazer com `python -I ferramentas/mixar_som.py roteiros/s20-escolha-uma-porta/som-3d/mapa-som-vozes.json SAIDA.mp3`; precisa de `producao/som-cache/musica/numbers-gancho-loop.wav`, fora do git, cópia em `producao/som-cache/musica/loops/`).
> - **Primeira versão do S20** está no Drive (`Kromo entregas/2026-12-26-s20-final-1080p30.mp4`, 50.024.912 bytes); o usuário NÃO aprovou e pediu as mudanças abaixo. A NUVEM não foi avisada (não postar essa).
> - **Feito no código (conferido em foto, falta o render):** relógio digital (sem bomba) em cima das portas e no arco da saída; A/B/C pintados; grama rasteira; Kromo cai no empurrão; sem chicote no começo; cadeados prontos sem a marca "OMEGA"; portas abrem para dentro e ficam abertas; neve e campo da privada compridos com paredes de céu; porta vermelha numa parede; capitão; cena do tubarão contínua; final na sala rosa com a porta C abrindo para o mar.
> - **EM ANDAMENTO, onde parou (último pedido do usuário, 26/12):**
>   1. Letras A/B/C 70% maiores: FEITO no código (tamanho 4,76, base z 1,9), falta foto.
>   2. Tranca para os cadeados não "voarem": FEITA no código (barra de ferro com argolas, `OBJ['tranca']`; os cadeados caem e depois a barra cai, em `abre_cadeados`), falta foto.
>   3. Mar atrás da porta C sem corredor de paredes brilhando: FEITO no código (mar aberto + céu + peixão maior), falta foto.
>   4. **Inspetora parada, só a cabeça estica "igual o braço do Luffy":** `gente20.py` JÁ tem o pescoço novo (22 gomos de borracha que seguem uma curva da base até a cabeça: `curva_pescoco(J, alvo, f, sag, onda, t)` e `estica_pescoco(J, d, f)` em cima dela; precisa de `frame_set` antes). **FALTA em `historia20.py`:** trocar a ação `pescoco()` para usar `estica_pescoco` com `ctx['cena'].frame_set(f)`; criar `cabeca_vai(nome, alvo_fn, ...)` que leva a cabeça até um ponto (chamando `curva_pescoco`); tirar todos os `tronco=` (inclinação) e todas as `trilha` da Inspetora (ela fica parada) nos planos P22 (43,2 s: a cabeça vai pelo corredor até o aluno), P40 e P42 (80,6–88,6 s: a cabeça persegue o Léo pelo corredor e pela porta vermelha), P52 a P56 (105,3–116,1 s: ela parada na amurada em (12,6; 0); a cabeça persegue o Léo, depois passa por baixo do Teteu; o peixão morde a cabeça e mergulha puxando o pescoço; só no fim o corpo é arrancado para o mar). `arrasta()` e `morde()`/`peixe_vem()` usam `_cabeca()` (posição do osso `pescoco`), então seguem a cabeça nova.
>   5. **Campo da privada e neve realistas, com modelos prontos:** baixados para o cache (não usados ainda): texturas Poly Haven `snow_02`, `snow_field_aerial`, `leafy_grass`, `grass_ground` (em `%LOCALAPPDATA%/kromo3d-cache/polyhaven/`, carregar com `V18._mat_tex(nome, chave, escala)`); modelos Poly Haven `grass_bermuda_01`, `dandelion_01`, `flower_ursinia`, `fir_tree_01`, `pine_tree_01`, `rock_09` (em `polyhaven/modelos/`, usar com `MG.kit(nome)` + `MG.poe(...)`). Trocar em `cenarios20.salao()` (blocos "a neve" e "o campo da privada"): chão com textura real, grama densa de modelo (grass_bermuda), flores, pedras, pinheiros de verdade; os pinheiros PS1 do Sketchfab ficaram com cara de baixa qualidade.
>   6. Depois: fotos de TODOS os planos mudados para o usuário → só com o ok dele, render 1080 (2 filas: `Kromo3D/render-s20/fila-a.sh` = salao; `fila-b.sh` = sala3, escola, navio; quadros em `Kromo3D/render-s20/quadros/`, todos apagados agora) → `montar.py` → Drive (`G:/Meu Drive/Canais/Histórias Roblox/Kromo entregas/` é o Drive do projeto montado no PC) → conferir o tamanho pelo conector → apagar a cópia do PC → recado para a NUVEM com nome, tamanho, sha256 e créditos + mensagem direta (SendMessage para "KROMO · NUVEM").
> - Recusado/testado: tufos de grama soltos (pareciam moitas pretas); bomba com dinamite; ombreiras gigantes no Léo; corredor de paredes brilhando atrás da porta C; Inspetora inclinando o corpo.

Leia este arquivo inteiro no começo da sessão e atualize antes de encerrar.
As regras e as decisões estão no `CLAUDE.md`; cada decisão, com a data e os
detalhes, no `DECISOES.md`. Marcas: [usuário] o usuário decidiu; [minha escolha];
[proposta] espera resposta; [medido] ou [observado].

## 0. Como começar

- Ambiente da nuvem: **"Canal-Hist-rias-Stickerman"**.
- **Repositório:** `arthurpernomian/Canal-Historias-Roblox`. Não mexa no
  `arthurpernomian/SPOPFDS` (atividades da faculdade) [usuário]. Se o repositório não estiver
  na sessão, ligue com o `add_repo` e clone com
  `git clone --depth 50 -b claude/cloud-environment-setup-sj2adr https://github.com/arthurpernomian/canal-historias-roblox`.
- Branch principal: **`claude/cloud-environment-setup-sj2adr`**. Todo o trabalho está nela.
  Se a sessão começar em outra:
  `git fetch origin claude/cloud-environment-setup-sj2adr && git checkout claude/cloud-environment-setup-sj2adr`.
  Como salvar: `CLAUDE.md`, "Como salvar o trabalho".
- Confira as ferramentas: `python3 -I -m pytest -q ferramentas/` (**159 testes passavam em
  06/12/2026**).
- **A máquina é nova a cada sessão:** os vídeos (`*.mp4`), as músicas baixadas, as peças
  recortadas e o scratchpad **não passam** para a sessão nova. Tudo se monta de novo pelos
  comandos abaixo.
- Responda em português do Brasil, em linguagem simples. O usuário quer a sessão
  independente e rápida, com propostas prontas para aprovar.

> **16/12/2026 (KROMO · NUVEM):** voz do Kromo 3D escolhida (a do usuário, jeito do Matheus, velocidade do Custki; `roteiros/s04-preso-no-armario/narracao/03-kromo-3d/`).
> Som do S04 3D pronto (`roteiros/s04-preso-no-armario/som-3d/LEIAME.md`; final com a Numbers no Drive, `Kromo entregas`). Pasta de músicas do usuário no Drive:
> `Canais/Histórias Roblox/Músicas` (ID `1y9U3R01ZGM2UIM_g3ID0xWcc0gBAesVj`). Falta da tarefa 001: o roteiro de cenas para o PC. S07 e S08 esperam imagens.

> **16/12/2026 [usuário]: só 3D.** "Os projetos em 2D eu vou parar por enquanto. Agora só vamos desenvolver projetos 3D". S07 e S08 (2D) parados. Próximo: S09 "NÃO DURMA NESSA ILHA 😭" em 3D (`roteiros/s09-ilha-dos-sonhos/`).

> **17/12/2026, fim da sessão KROMO · NUVEM "confident-noether" (leia `coordenacao/estado-nuvem.md`):**
> - Agendados hoje: S04 3D (Kromoverso, 12h, https://youtu.be/9-0V0zITXr0); no KuBo, El Gato (12h) e Cachorro-quente (18h).
> - S09 ("NÃO DURMA NESSA ILHA 😭") e S10 ("O Labirinto", ep. 1): história, voz (huss), trilha final (Drive) e `postagem.json` prontos; falta o vídeo final do
>   PC (tarefas 003 e 004) e o ok do usuário nas prévias. Quando chegar no Drive (`Kromo entregas`): baixar, conferir (tamanho, 1080x1920, voz clara), pôr
>   a legenda própria (pelos `palavras.json` de `narracao/01-kromo-3d/`, tempos iguais), agendar no próximo horário livre (12h/18h).
> - Regras novas de 16 e 17/12 no `CLAUDE.md`: só 3D; voz huss; som padrão B (`mixar_som.py`: musica_db −9, duck_db 10, efeitos_db −7); músicas
>   (`cerebro/musicas-3d.md`: Numbers de fundo nos próximos); acesso barrado = perguntar ao usuário; músicas com dono nunca no git.
> - Ferramentas novas: `mixar_som.py` (mapa de som preso às palavras, voz_robo, baixas), `loop_perfeito.py`, `slowed_reverb.py`. Na máquina nova, instalar:
>   `pip install pyloudnorm torch torchaudio --index-url https://download.pytorch.org/whl/cpu` e `pip install demucs transformers shazamio` (só se for analisar).
> - A série "O Labirinto" (5 episódios propostos em `roteiros/s10-labirinto-ep1/historia.md`): o ep. 2 é o próximo a escrever.

## 1. Próximos passos, em ordem

> **15/12/2026 [usuário]: o usuário quer aprender a recriar qualquer vídeo.** Curso em `docs/curso-recriar-videos/LEIAME.md` (como cada aula funciona e onde parou). Aula 01: esperando o vídeo de referência.

> **10/12/2026 [usuário]: "Vamos criar 2 shorts por dia para o canal do Kromo. Deixe os vídeos
> longos de lado agora."** O passo 5 (história 20) está parado; a prioridade é o passo 6 e os
> Shorts seguintes. Propostas do ritmo na parte 6.

**[usuário]** = depende do usuário. **[eu]** = a sessão faz. (Reescrito em 07/12/2026, sessão
"Canal Kromo 07", `session_013mA3F4LJjuLwEFdpnKNQAF`.)

1. **[eu] Primeira ação:** resumir ao usuário onde paramos (até 8 linhas), fazer as
   perguntas da parte 6, registrar as respostas e esperar o ok.
2. **[eu] Vídeo 01 com poucas visualizações:** o usuário olhou o Studio e não há restrição
   nem erro [usuário, 10/12]. Ele perguntou se o envio pela API faz o YouTube achar que é
   "conteúdo em massa de IA" (resposta em `DECISOES.md`, 10/12: não marca; é mais provável
   canal novo e longo sem público). [proposta] Puxar pela API de estatísticas as origens do
   tráfego e pedir ao usuário as impressões e a taxa de cliques (Studio, Alcance).
   **No ar** [medido, 10/12/2026, `desempenho_youtube.py KROMOVERSO`]: S04
   (https://youtu.be/5GLvRbUU0fo) 8.165 visualizações, retenção 60,56%; S01
   (https://youtu.be/zO8-M6XoAhE) 1.387; vídeo 01 (https://youtu.be/0i1ru2xVGW4) 1. Dados em
   `referencias/dados/desempenho/2026-12-10-kromoverso.json`.
3. **[usuário] YouTube Studio:** feito nos 3 vídeos [usuário, 10/12]. Falta só a **foto do
   resultado do teste A/B** das thumbnails quando sair.
4. **[eu] Com a foto:** anotar o teste A/B em `roteiros/01-zero-vira-zumbi/thumbnail/teste-ab.md`
   e `cerebro/identidades.md`; ver o desempenho (a tarefa semanal roda às segundas).
5. **[eu] História 20:** reescrever `roteiros/20-menina-espia/roteiro.md` com mais falas (39%
   → 45 a 60%) e mandar para aprovar. Imagens novas seguem a regra do cabelo.
6. **[eu] Shorts S02 e S03** (bases e narrações aprovadas; sem imagens e sem voz): os prompts
   precisam seguir a regra nova (no máximo 2 desenhos por folha; "2 está bom") e o `FOLHAS` do
   `avatar_pecas.py` precisa aceitar folha de 2 (ainda não aceita). Voz: pedir o ok e dizer o
   custo. Título: testar 3 a 6 palavras em maiúsculas, sem "| Animação Roblox" (10/12). A
   receita já traz `ppm` 180, `fator_maximo` 1,4 e `deriva_pan` 0,0055.
7. **[usuário] Personagens:** Viollet e Neon: gerar as folhas quando quiser.
8. **[usuário]** O resto do `DECISOES.md`, parte 9.
9. **[parado] Identidade 3D (Blocos em Cena):** "Para por enquanto" [usuário, 10/12]. Se
   voltar: pelo Roblox Studio, no computador do usuário; sem máquina com placa na nuvem; o
   usuário vai criar a conta do Sketchfab (a chave vai no ambiente). O teste no Blender fica em
   `producao/testes/2026-12-10-identidade-3d/`.
10. **[eu, se o usuário pedir] Computador:** ele quer comprar, mas o Pichau Juno IX custa
   R$ 8.806,82 no PIX ("muito caro"). Procurar a mesma potência mais barata
   (`docs/computador-para-3d.md`).

### Como montar um Short de novo (a máquina nova não tem os vídeos nem as imagens ampliadas)

```
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu && pip install spandrel
curl -sL -o MODELO.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
# ampliar cada imagem (2 min cada, 4 núcleos): as do Short para roteiros/<short>/imagens-ampliadas/ (fora do git)
# e as do Kromo (producao/avatar/oficial) para uma pasta AVATAR_AMP
python3 ferramentas/ampliar.py MODELO.pth ENTRADA.png SAIDA.png --vezes 2
python3 -I ferramentas/avatar_pecas.py roteiros/<short>/imagens-ampliadas AVATAR_AMP PECAS
mkdir -p producao/video-01/musicas
python3 -I ferramentas/cenas_para_montagem.py producao/shorts/<nome>/short.json
python3 -I ferramentas/montar_teste.py producao/shorts/<nome>/blocos/01-inteira --pecas PECAS [--previa]
python3 -I ferramentas/conferir_padrao.py producao/shorts/<nome>/blocos/01-inteira/01-inteira.mp4
```

- O `short.json` do S01 e do S04 já aponta `"imagens"` para `imagens-ampliadas` (se a pasta não
  existir, amplie antes ou volte o caminho para `imagens`).
- Tempos [medido, máquina de 4 núcleos]: ampliar 107 imagens, uns 3h30; montar um Short, 40 a
  60 min (a prévia, 30 s). Rode em segundo plano com `setsid nohup` e um comando de espera; o
  limite de um comando em segundo plano é 2 h.
- **Contador e placar** [usuário: "Pode"]: na cena (`cenas/*.jsonl`), `"hud": {"texto": "10 h",
  "cor": "branco|vermelho|verde|amarelo"}` põe a plaquinha fixa no alto; `"texto": [{...}]` pinta
  letras no cenário (camada `titulo`, atrás dos personagens), como o placar no muro do S04.
- S01: o brilho passou do limite com a Bia nova (0,76); o vídeo final levou `eq=gamma=0.95`
  pelo ffmpeg depois da montagem (0,75) [minha escolha].
- A câmera de lado (pan) dos Shorts mede 3 a 7%; desde 10/12 o alvo da Blocos Vivos em pé é
  1 a 8% (`alvos-short.json`), então a conferência passa nesse item.

**Toda história nova** passa por `cerebro/retencao.md` (longos) ou
`cerebro/shorts/identidade.md` (Shorts); o caminho inteiro está em `docs/manual-de-producao.md`.

## 2. O que está pronto, pela metade e testado

### Pronto

| O quê | Onde | Testado? |
|---|---|---|
| **O vídeo 01 postado (agendado)** | https://youtu.be/0i1ru2xVGW4, privado, publica em 2026-12-08T20:00:00Z (17h de Brasília); pacote `roteiros/01-zero-vira-zumbi/postagem.json` (o resultado do envio fica em `"resultado"`) | [medido] processado, 26:53; thumbnail, legenda, playlist "Histórias da escola" e 5 capítulos ok |
| O vídeo 01 montado de novo em 1080p60 com o lote 5 | `producao/video-01/video-01-1080p60.mp4` (fora do git; não está na máquina nova); legenda `producao/video-01/video-01-1080p60.srt`; palavras e começos dos blocos em `video-01-1080p60-palavras.json` e `-blocos.json` | Passou em todas as regras [medido]: 28,9 cortes por min, plano mediano 1,98 s, soco 2,9%, pan 0,69%, −14 LUFS, música 16,57 dB abaixo, 158 palavras por min (`producao/video-01/conferir-1080p60.txt`) |
| O lote 5 do vídeo 01 (Kromo pequeno, 2ª versão do usuário; bibliotecária; mosca) | `roteiros/01-zero-vira-zumbi/imagens/folha-kromo-pequeno-poses.png`, `folha-bibliotecaria-poses.png`, `objeto-mosca.png`; no `FOLHAS` do `avatar_pecas.py`; cenas 127, 214, 341, 362 e 363 | Conferido na prévia |
| O vídeo 01 em 2 partes (guardado, não usado) | `producao/video-01/partes/fazer_partes.sh`, legendas `.srt`, pacotes `roteiros/01-zero-vira-zumbi/postagem-parte-1.json` e `-parte-2.json`; estudo em `cerebro/partes.md` | Montadas e conferidas por quadros; a parte 2 chegou a ser enviada e foi apagada |
| `ferramentas/thumbnail.py` (o texto da thumbnail) | receitas JSON em `roteiros/01-zero-vira-zumbi/thumbnail/emocao-dirigida/`; fontes em `ferramentas/fontes/` (Luckiest Guy, Bangers, Creepster, Anton e Montserrat Black, com licenças) | 2 testes em `ferramentas/test_thumbnail.py` |
| As thumbnails da Emoção Dirigida | `roteiros/01-zero-vira-zumbi/thumbnail/thumb-ed-1a-sombras-com-referencia.png` (gerada com a thumbnail de estilo base anexada) e `thumb-ed-1b-sombras-so-prompt.png`; com texto: `emocao-dirigida/thumb-ed-1a-quem.jpg`, `-1a-corre`, `-1b-quem`, `-1b-corre` (para rodadas futuras) | O usuário gostou ("Gostei. Use nos testes A/B") |
| As vozes dos Shorts S01 e S04 | `roteiros/s0*/narracao/01-inteira/` | Geradas em 06/12/2026 (S01 233 s e S04 223 s de voz crua; 2.855 créditos) |
| O catálogo das identidades | `cerebro/identidades.md` | — |
| Os estudos: imagem e emoção, tipografia, partes | `cerebro/testes/emocao-dirigida/estudo.md`, `metodo.md`, `tipografia.md`, `prompt-melhorado.md`; `cerebro/partes.md` | — |
| Google Cloud e canal | 5 tokens com os 3 escopos; Data API e Analytics API (200); canal verificado (`longUploadsStatus` "allowed") | [medido] 06/12/2026 |
| A linha de montagem do vídeo inteiro | `producao/video-01/cenas/*.jsonl` → `cenas_para_montagem.py producao/video-01/video.json` → `montar_teste.py` por bloco (`--qps 60 --crf 18` para postar) → `juntar_video.py producao/video-01/video-1080p60.json` → `conferir_padrao.py` → `legenda_do_video.py producao/video-01/video-1080p60.json` | Feito em 06/12/2026. A abertura em 1080p60: `montar_teste.py producao/testes/2026-12-03-primeiro-minuto --json montagem-1080p60.json --pecas PASTA --qps 60 --crf 18`. 3 blocos por vez; cada bloco 7 a 15 min |
| As bases e narrações dos Shorts S01 a S04 e as imagens do S01 e do S04 | `roteiros/s01-*` a `s04-*` | Aprovadas; S02 e S03 sem imagens e sem voz |
| A base da história 20 e a da 21 | `roteiros/20-menina-espia/historia.md` e `roteiros/21-guarda-costas/historia.md` | 20 aprovada; 21 reservada |

### Pela metade

- **Identidade 3D (Blocos em Cena), parada pelo usuário em 10/12:** `producao/testes/2026-12-10-identidade-3d/cena_kromo_corredor.py` roda e gerou o 1º vídeo (300 quadros, 540x960, 16 amostras, 89 min [medido]). Fraco [observado]: cabelo em pontas duras, mãos sem dedos, capuz de poucas faces, câmera 2 corta o topo da cabeça, chão e paredes lisos demais perto do Ryex.
- **Shorts S01 e S04:** no ar; o Studio já foi feito [usuário, 10/12].
- **Thumbnails:** os 3 prompts da rodada 2 do Choque do Kromo
  (`roteiros/01-zero-vira-zumbi/thumbnail/prompts-v2.md`) não foram gerados; o usuário
  gerou as da Emoção Dirigida no lugar.
- **O guia de narração:** só a parte 1 (`producao/voz/guia-de-narracao.md`).
- **O avatar:** faltam a versão para thumbnail (pedido 5, `producao/avatar/prompts-chatgpt.md`)
  e as 14 expressões novas (pedidos A1 a A4, `cerebro/chatgpt/pedidos.md`).

### Não testado

- O teste 3D em placa de vídeo, a versão leve (15 quadros por segundo, luz simples) e peças prontas do Poly Haven e do Sketchfab: nada disso foi testado.
- Os Shorts S01 e S04 passaram no padrão, menos o pan (aceito pelo usuário) [medido, 07/12].
- A tarefa semanal de desempenho (roda a 1ª vez em 07/12/2026).
- A textura dos materiais: fica para o próximo vídeo [usuário].

## 3. O que foi tentado e descartado, e por quê

| Tentado | Por que saiu |
|---|---|
| Imagens feitas por código (render 3D no navegador, three.js): o Kromo, o Kromo zumbi e o corredor da cena 1B | O usuário viu o resultado: "Se gerar imagens por código ficar assim como resultado final, esqueça e descarte a ideia". Vale também para os cenários. Não propor de novo. Registro: `producao/testes/2026-12-03-imagens-por-codigo/LEIAME.md` |
| Teste 3D: os dentes em volta da abertura do capuz do Kromo | "Tire os dentes" [usuário, 10/12/2026] |
| Teste 3D: render em 720x1280 com 24 amostras nesta máquina | 47 s por quadro: 10 s de vídeo levariam quase 4 h. Feito em 540x960 com 16 amostras (17,8 s por quadro) e ampliado no ffmpeg |
| Teste 3D: `transform_apply(scale=True)` no Blender | Aplica também a posição: as peças giradas (dentes, curativo) giravam em volta do centro do mundo e sumiam. Use `location=False, rotation=False, scale=True` |
| Teste 3D: luzes de área de 1500 W e emissões fortes | A imagem ficou estourada (tudo branco). Ficou 130 W por luminária, emissão 1,6 e fundo 0,35 |
| `pkill -f "nome do script"` dentro do mesmo comando | Mata o próprio shell (a linha de comando contém o texto). Use `pgrep -f "[n]ome"` ou o número do processo |
| APIs do avatar 3D do Roblox e do Poly Pizza | 403 daqui [medido, 10/12/2026]. Poly Haven e Sketchfab respondem 200 |
| Gerar imagens pela ElevenLabs | Proibido pelo usuário: os créditos são só para a narração |
| Imagens do OpenArt | "Evite usar a open art". As do primeiro teste do gancho saíram com as cores fracas (saturação 0,27; as do ChatGPT têm 0,46) |
| Gerar as imagens pela API da OpenAI | A conta está sem créditos, e o usuário escolheu o ChatGPT ("Vou gerar pelo chat gpt") |
| A voz "Cicero" | "Troque a voz do narrador" |
| A "Criada 1" (voz provisória) | Na audição, o usuário escolheu a voz 3 ("Voz 3") |
| O modelo eleven_v3, com marcas de emoção no texto | A versão C (eleven_multilingual_v2, sem marcas) ficou mais parecida com a narração do Custki nos números |
| Acelerar a narração até 230 palavras por minuto e usar compressor | A voz ficou rápida (8,4 sílabas por segundo; o Custki fala 7) e distorcida (o chiado subiu 5,2 dB). Saíram o esticador e o compressor |
| A voz D (na velocidade do Custki, 180 palavras por minuto) | O usuário escolheu a E ("Opção E"), na velocidade em que a voz veio |
| Separar áudio com os créditos da ElevenLabs | Proibido pelo usuário |
| A foto de um zero no começo do vídeo 01 (o meteoro e o zumbi com brócolis) | "A foto de um zero é muito ruim": no lugar, a prova com zero em primeira pessoa e a aluna virando zumbi. O meteoro ficou para mais adiante na história |
| A faixa da festa na cena 5 | "Ficam os balões". A faixa ficou guardada em `imagens/cena-05-faixa.png` |
| A pausa de 0,5 s depois do "zero" | Cortava a vogal: "O som do zero saiu cortado, arrume" |
| O primeiro minuto com um corte por linha (20 cortes por minuto) | "Fica a versão com mais cortes" (26 por minuto). A outra ficou guardada como `primeiro-minuto-um-corte-por-linha.mp4` |
| A câmera antiga (aproxima 0,6%, anda 1% e soco só nos acentos) | A receita medida no Custki, com soco em todo corte, "Dá ritmo" |
| A primeira medição da câmera lenta | Media cerca de um quarto do valor certo. A ferramenta foi corrigida e as 5 referências, medidas de novo |
| A legenda em maiúsculas, a 82% da altura | "A legenda pode ser como a dele" (a do Custki) |
| A cena 13 com as mães de pele amarela | Refeita pelo usuário no ChatGPT; virou a regra da pele das pessoas |
| A história 31 ("preso no armário com a minha crush") como vídeo longo | O usuário mandou fazer Short (S04). A base longa ficou como rascunho em `roteiros/31-preso-no-armario/historia.md` |
| Silenciar os 86 pontos do `sons_fora_do_texto.py` | Só 4 eram som fora do texto de verdade (confirmados no ouvido e pelo faster-whisper); os outros são o começo de palavras. Silenciados só os 4 (blocos 05, 07, 10 e 14, no `video.json`) |
| Busca do Mixkit com `?q=` | Não filtra. Use as páginas de tag: `https://mixkit.co/free-sound-effects/<tag>/` |
| faster-whisper com o caminho do arquivo | Erro `av.open() got an unexpected keyword argument 'metadata_errors'`. Passe um array numpy float32 (16 kHz, mono) tirado com o ffmpeg |
| Montar os 20 blocos do vídeo 01 num comando só em segundo plano | Leva mais de 2 h (2 blocos por vez, uns 6 min por bloco) e o limite de um comando em segundo plano é 2 h: os 2 últimos foram cortados e montados de novo à parte. Divida em 2 lotes |
| Baixar as músicas sem a pasta `producao/video-01/musicas/` | O curl falhou (código 23) e os 20 blocos caíram. Crie a pasta antes |
| O grito "Cartoon panic squeak" (Mixkit 1010) no começo do vídeo 01 | "Está parecendo o grito de um rato" (uns 1.650 Hz). No lugar: Mixkit 2205 subido 4 semitons (uns 600 Hz) |
| A mãe antiga da Nina (pele marrom-média, coque crespo com lenço roxo) e a Nina antiga (cabelo crespo) | "Não use as imagens referentes a caracterização antiga da nina"; "A mãe da Nina também muda". Ficaram em `roteiros/s04-preso-no-armario/imagens/antigas/` |
| Deixar o vídeo não listado 30 min antes de publicar | Não ajuda (FAQ do YouTube; Rene Ritchie, nov/2025). Usamos privado com agendamento |
| `yt-dlp` e a página do vídeo para ver a hora de postagem | O YouTube pediu "Sign in to confirm you're not a bot". O feed público funciona: `https://www.youtube.com/feeds/videos.xml?channel_id=ID` (15 últimos envios, com a hora; o link tem `/shorts/` nos Shorts) |
| Usar os primeiros 2:30 do longo como Short (o Custki faz) | O usuário decidiu que os Shorts têm imagens e identidade próprias |
| Público "Interno" no Google Auth Platform | Só aceita contas da organização "arthur77atendimento-org"; a conta dos canais pode não estar nela. Escolhido "Externo" |
| Marcar todos os escopos | Não ajuda e trava o projeto (escopos restritos pedem verificação e auditoria). Só os 3 do tutorial |
| Link do canal do YouTube como página inicial do app | O domínio dos links precisa estar em "Domínios autorizados" e ser do usuário. Feito o site no GitHub Pages |
| Pedir a prova "com um círculo vazio" sem mais nada | O ChatGPT pôs um "F" e contas na prova (rodada 1). Os prompts v2 pedem a folha lisa, sem letras nem números |
| O jeito imperativo de pedir ("dê a ordem e anexe tudo"), de 05/12/2026 | "Depois que eu te dei o prompt pedindo para você ordenar coisas para mim está pior. Esqueça a ordem anterior" (06/12/2026). Ficou só a regra do zip |
| A regra "sem pele escura com cabelo cacheado; pardo pode" | Cancelada ("Esquece essa regra") e trocada pela regra do cabelo (06/12/2026): todos os tons de pele valem; meninas com aspecto de cabelo liso |
| Postar o vídeo 01 inteiro antes de verificar o canal | "Falha no envio: vídeo muito longo" (canal sem verificação só aceita até 15 min) e a thumbnail deu 403. O usuário verificou em youtube.com/verify |
| O vídeo 01 em parte 1 e parte 2 | Feito, mas o usuário preferiu o vídeo inteiro depois da verificação ("Vídeo inteiro"); a parte 2 agendada (https://youtu.be/ELZ8talAlvw) foi apagada. As partes ficam guardadas |
| "CONTINUA NA PARTE 2" no meio da tela | Cobria o rosto do Kromo; o texto foi para o alto (y 4% e 13,5%) |
| Um filtro só do ffmpeg com trechos distantes do mesmo vídeo | Acabou a memória (o processo foi morto). Monte cada trecho num arquivo e emende com o concat (`fazer_partes.sh`) |
| A prévia completa de um Short junto com a montagem do vídeo 01 | Acabou a memória (a prévia do S01 chegou a uns 4 a 6 GB). Um de cada vez |
| A `deriva_pan` 0,016 da receita dos Shorts com imagens em pé | Deu de 4,7 a 8% da largura por segundo (alvo 1 a 2,5). Nos 2 Shorts, 0,0055 no `short.json` (a receita não mudou) |
| `ppm` 215 nos Shorts | O `ppm` conta as pausas antes do tratamento cortá-las: deu uns 250 palavras por minuto. Com 178 (S01) e 185 (S04), o resultado fica perto de 215 |
| Baixar fontes por `github.com/google/fonts/raw/...` | 403. Use `https://raw.githubusercontent.com/google/fonts/main/ofl/<nome>/<Arquivo>.ttf` |
| Um comando em segundo plano para os 20 blocos e a junção | Morre em 2 h. Divida em lotes (o 2º lote: blocos 16 a 20, junção e conferência) |

## 4. Ferramentas, conectores e serviços

**Nenhuma chave fica no repositório.** As chaves da ElevenLabs e da OpenAI
ficam no ambiente da nuvem, como "network secrets", e o proxy põe nas
requisições. Se um script pedir a chave, use o valor `proxy-injected`.

### GitHub e git

- Repositório: `arthurpernomian/Canal-Historias-Roblox` (privado). O nome
  antigo, `arthurpernomian/Canal-Hist-rias-Stickerman`, continua funcionando
  como remote; o push avisa "This repository moved" e funciona.
- Branch principal: `claude/cloud-environment-setup-sj2adr`. A sessão de
  05/12/2026 trabalhou em `claude/canal-historias-animadas-apsy7q` e mandou
  tudo também para a principal (as duas estão iguais). Como salvar:
  `CLAUDE.md`, "Como salvar o trabalho".
- A sessão "Canal Kromo 06" (06/12/2026, `session_013mA3F5UXcbZ3LPNvfMyyAR`) trabalhou
  direto na principal.
- Site do app do Google: repositório público
  `arthurpernomian/arthurpernomian.github.io`, criado pelo usuário em
  05/12/2026, branch `main`, com `index.html` e `privacidade.html`. Publica
  sozinho no push (GitHub Pages); a API de Pages é bloqueada pelo proxy.
  Endereços: https://arthurpernomian.github.io/ e
  https://arthurpernomian.github.io/privacidade.html (os dois abriam, 200).
- Nos commits, use as linhas de autoria que o sistema da sessão pedir. Fora
  delas, nenhum nome de modelo em arquivos nem em mensagens de commit.

### Ambiente da nuvem

- Nome: "Canal-Hist-rias-Stickerman". ID: `env_01TkWh7Qi2ngH7DankB94gru`.
  Pessoal. Repositório ligado a ele: `arthurpernomian/Canal-Hist-rias-Stickerman`.
- Rede em 04/12/2026: **sem restrição** ("unrestricted") [observado]. Antes,
  a rede era limitada, com os registros de pacotes, os servidores MCP e estes
  14 endereços liberados: elevenlabsusercontent.com, cdn.openart.ai,
  www.youtube.com, i.ytimg.com, commons.wikimedia.org, upload.wikimedia.org,
  images.pexels.com, images.unsplash.com, mixkit.co, assets.mixkit.co,
  incompetech.com, drive.google.com, drive.usercontent.google.com e
  dl.fbaipublicfiles.com. O usuário mudou e mantém ("Fui eu"/"Sim. Pode", 05/12/2026).
- Variável: `LANG`.
- Network secrets (só os nomes; os valores ninguém vê): `api.elevenlabs.io`
  (cabeçalho `xi-api-key`) e `api.openai.com` (cabeçalho `Authorization`).
- O script de instalação, na íntegra:

  ```
  #!/bin/bash
  set -e
  apt-get install -y fonts-dejavu-core fonts-liberation
  pip install yt-dlp moviepy pillow pydub audioop-lts openai elevenlabs requests
  pip install praat-parselmouth soundfile scipy librosa opencv-python-headless
  ```

- Outros ambientes do usuário, que este projeto não usa: Canal-Filosofico
  (`env_014DrST1Sre5fcNV9TN8vN2E`), Default (`env_012yrVASTxhwZpMZLVmZgyEV`)
  e Projeto-v-deos (`env_01G6CwvhYVRhBa2jzgy5Eq6G`).
- Mudar o ambiente: só depois de perguntar ao usuário.

### ElevenLabs (a narração)

- Plano Creator. Em 06/12/2026, depois das vozes dos Shorts: **125.058 usados de 241.000**
  [medido]. Em 05/12/2026 a conta mostrava [observado]: 120.628 usados
  de 241.000 (o limite era 131.000 até 04/12/2026; subiu), 6 vozes salvas.
  Renova em 11/12/2026, 18:38 (UTC). O limite subiu porque o usuário comprou créditos extras ("Fui eu", 05/12/2026).
- Custo [observado no histórico da conta]: 0,44 crédito por caractere do
  texto (o texto de antes e o de depois não são cobrados); Voice Changer: uns
  11 créditos por segundo de gravação.
- A voz do narrador: **"Kromo - narrador (voz 3)"**, código
  `UrwlBwt9ZeZjLAezplhj`, criada no Voice Design (modelo eleven_v3).
- Os ajustes de cada gravação (o `pedido.json` do `narrar.py`), na íntegra:

  ```
  {
    "voz": "Kromo - narrador (voz 3)",
    "voice_id": "UrwlBwt9ZeZjLAezplhj",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": true},
    "seed": 11,
    "previous_text": "a linha que vem antes (a voz não lê)",
    "text": "o texto do bloco",
    "next_text": "a linha que vem depois (a voz não lê)"
  }
  ```

  Sem marcas de emoção: o eleven_multilingual_v2 lê as marcas em voz alta, e
  o script recusa. Palavras em MAIÚSCULAS ganham destaque; reticências dão
  pausa. Exemplo real: `producao/testes/2026-12-03-primeiro-minuto/narracao-mundo/pedido.json`.
- O tratamento E (pausa de 0,35 s entre os períodos, começo deles mais alto,
  volume igualado, sem compressor) é aplicado na montagem, pela base
  (`cerebro/modelo/montagem-base.json`, `"narracao"`).
- Acesso: o conector "ElevenLabs" (por exemplo, `account_get_usage` para o
  saldo) e a API pelo proxy (`ferramentas/narrar.py`).
- **Respondido em 05/12/2026:** o uso da conta é livre entre os projetos do
  usuário ("Não. O uso é livre") [usuário]. O registro antigo, só para
  consulta: desde 03/12/2026, o histórico da conta tem gravações com o
  modelo "eleven_v4" e sem nome de voz, que esta sessão nunca usou: às 00:34,
  de 05:59 a 06:53, às 19:32, de 20:11 a 20:16 e de 21:56 a 22:00 (UTC). Só
  entre 19:32 e 22:00 foram 10.682 créditos (de 73.917 para 84.599). Às
  00:34, junto com elas, aparece a voz "Canal Filosófico - voz do criador",
  de outro projeto do usuário. Parece ser esse projeto usando a mesma conta;
  se for, os 131 mil créditos do mês são divididos entre os dois canais.
  Depois das 22:00 de 03/12, saíram mais 387 créditos que não aparecem no
  histórico (de 84.599 para 84.986) [observado em 04/12/2026].

### YouTube e Google Cloud (a postagem)

- Canal: **Kromoverso**, https://youtube.com/@kromoverso, ID `UCsRTmqSzH1Da9dazCuLvgWg`.
  Não é "conteúdo para crianças" [usuário]. **Verificado** pelo usuário em 06/12/2026
  (youtube.com/verify): `longUploadsStatus` "allowed" e thumbnail pela API funcionando [medido].
- Os outros 4 canais do usuário (tokens no ambiente): GeoHistory (@geohistory11), Histórias
  em Vídeo (@historiasemvideo11), KuBo (@o_kubo11) e Quadro Oculto (@canal_quadrooculto).
- Vídeos enviados: **0i1ru2xVGW4** (o vídeo 01 inteiro, agendado para 08/12 17h, o que
  vale); KEWv4KIuyXE (falhou por ser longo e sumiu do canal); ELZ8talAlvw (a parte 2,
  apagada pela sessão com o ok do usuário).
- Para conferir um vídeo: `GET https://www.googleapis.com/youtube/v3/videos?part=status,processingDetails,contentDetails&id=ID`
  com o token de `youtube.token_de_acesso("KROMOVERSO")`; para apagar: `DELETE .../videos?id=ID`
  (só com o ok do usuário).
- Google Cloud, **feito pelo usuário em 05/12/2026**, seguindo
  `docs/postagem/tutorial-google-cloud.md`:
  - projeto "Postagem-Canais", ID `postagem-canais-516815`, na organização
    "arthur77atendimento-org" (veio com a conta);
  - YouTube Data API v3 e YouTube Analytics API ligadas;
  - Google Auth Platform (`console.cloud.google.com/auth/overview?project=postagem-canais-516815`):
    nome "Postagem dos canais", público **Externo**; Branding com a página
    inicial `https://arthurpernomian.github.io/`, a política
    `https://arthurpernomian.github.io/privacidade.html`, os Termos vazios e o
    domínio autorizado `arthurpernomian.github.io`; **"Em produção"**
    (confirmado pelo usuário com foto em 05/12/2026);
  - escopos: `https://www.googleapis.com/auth/youtube.upload`,
    `https://www.googleapis.com/auth/youtube.force-ssl` e
    `https://www.googleapis.com/auth/yt-analytics.readonly`;
  - cliente "Web application" com a URI
    `https://developers.google.com/oauthplayground`;
  - o refresh token do Kromoverso saiu pelo OAuth Playground, com as
    credenciais do próprio cliente ("Use your own OAuth credentials").
  - Outros canais: todos na mesma conta Google [usuário]; o mesmo cliente;
    repetir a Parte 5 escolhendo o canal (numa janela anônima se o Google
    não perguntar) e salvar `YT_TOKEN_<NOME>`.
  - O refresh token não vence com o tempo (app em produção); para se ficar
    6 meses sem uso, se o acesso for tirado ou se o app voltar para
    "Testando" (aí vence em 7 dias). O token de acesso dura 1 hora e é
    pedido de novo pelo programa; não custa nada.
  - O "Testar e comparar" das thumbnails só aparece no YouTube Studio; o
    usuário manda a foto do resultado.
- As chaves ficam **só** como variáveis do ambiente, colocadas pelo usuário:
  `YT_CLIENT_ID`, `YT_CLIENT_SECRET` e `YT_TOKEN_<CANAL>` (Kromoverso:
  `YT_TOKEN_KROMOVERSO`). Nunca no chat nem no repositório.
- Cota (projeto inteiro, todos os canais): 100 `videos.insert` por dia, mais
  10.000 unidades (`thumbnails.set` 50, `videos.update` 50, `captions.insert`
  400, `playlistItems.insert` 50).
- Desde 02/11/2026 o vídeo não fica mais travado em privado sem auditoria.
- Os feeds dos canais do nicho (IDs): Custki `UCieWWOnmFlS6HGIz9vz0fOg`,
  kaioblocks `UC0EDPXZueaK36vfpiONBnQg`, FrabyBR `UCqosK7iGbQKrJok9dw0pylg`,
  KAIN BLOX `UCkM2dDAB48qI9YmPslYDYNQ`, Breu Quadrado
  `UCWQyKgepYCd9n0h21jgAF5A`, kary roblox `UC7ATLmk3V3lmmMKAypBTgfQ`,
  Contos do KAIO `UCLT9dOl9o9bhrxnLjHyZ3BQ`, Luna Roblox
  `UC6T8gdtaHru0R3G8lltYl-g`, Anyblox `UCGlsvd7K_hTbvxG8mh-J0aw`,
  Queijástico `UCQ8-9RY_4eh49n4uguE8AnA`, Kaizen Roblox
  `UCoF6mkdsvWcERA3CHxW6sMA`.

### Páginas publicadas (Artifacts)

- Bonecos no Blender (prévia de 29 s, 15/12/2026): https://claude.ai/artifact/Q8BNhZmA8EP58gBGAxRYA3 (privada).
- Biblioteca visual: https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp
  (versão 7; qualquer pessoa com o link abre). Para publicar de novo: gere com
  `python3 -I ferramentas/biblioteca_visual.py --assets assets --saida PASTA/biblioteca-visual.html`
  e publique esse arquivo no mesmo endereço (detalhes em
  `cerebro/biblioteca/LEIAME.md`).
- Guia de narração para o celular:
  https://claude.ai/artifact/LNaiRthGeSJYWbAkPFiZed (privada; só a parte 1).
  Arquivo: `producao/voz/guia-de-narracao.html`.

### 3D (teste de 10/12/2026)

- **Blender** como módulo do Python: `pip install bpy` (versão 5.3.1, Python 3.13; fica na pasta do usuário, então rode sem `-I`). Render Cycles no processador (a máquina não tem placa de vídeo: 4 núcleos, 15 GB). A máquina nova não tem o `bpy`: instalar de novo.
- Script e instruções: `producao/testes/2026-12-10-identidade-3d/` (`cena_kromo_corredor.py PASTA --quadros 1-300 --res 540x960 --amostras 16`; pula quadros que já existem na pasta).
- **Poly Haven** (API 200 daqui, sem chave) e **Sketchfab** (API 200; para baixar modelos precisa de conta gratuita do usuário e de uma chave no ambiente, que ainda não existe; só modelos que permitem vídeo comercial). Ainda não usados.
- Roblox avatar 3D e Poly Pizza: 403 daqui. Roblox Studio: só no computador do usuário.
- A lista inteira das integrações gratuitas: `docs/integracoes-3d.md`. Estimativas de computador: `docs/computador-para-3d.md`.

### Imagens

- **ChatGPT, do usuário:** gera todas as imagens com os prompts que a sessão
  escreve. O pacote do projeto do ChatGPT (instruções e 4 imagens de
  referência): `cerebro/chatgpt/LEIAME.md`.
- OpenArt: evitar. Projeto "Personal Project", pasta "Canal-Historia-Roblox";
  562 créditos em 03/12/2026 (plano Starter).
- API da OpenAI: sem créditos; parada. O saldo é separado da assinatura do
  ChatGPT e entra em platform.openai.com/settings/organization/billing. Preço
  por imagem estimado por terceiros, não conferido na página oficial: de
  poucos centavos a uns 20 centavos de dólar. Fontes:
  https://dev.to/tokenmixai/gpt-image-2-api-developer-guide-pricing-thinking-mode-and-production-integration-2026-28p5,
  https://openrouter.ai/openai/gpt-image-2/api,
  https://community.openai.com/t/openai-must-document-the-input-image-pricing-of-gpt-image-2-so-i-did/1382940
  e https://www.aipricing.guru/models/gpt-image-2/.

### Referências, música e fontes

- Pastas do Google Drive do usuário:
  https://drive.google.com/drive/folders/1bkBhU2lMPJQwIOcbz3LDUVN1JT_KCq8u
  (2 vídeos: Custki e MSA; e a pasta `ryex`, ID `1U9iXRGda_UQ8FF8kMApp7o5SboOIPNxW`, com 7
  Shorts do canal Ryex, referência visual e de identidade desde 10/12/2026) e
  https://drive.google.com/drive/folders/1cMfANGIZmyAF0M8oBYlABE0yzHbHh1S1
  (o tutorial da LABS e mais 3 referências). Como listar e baixar:
  `ferramentas/LEIAME.md` (o gdown lista a pasta; o download vai pelo `curl`
  no `drive.usercontent.google.com`). Em 04/12/2026, o conector do Google
  Drive estava pedindo autorização.
- YouTube: daqui não dá para baixar vídeos. Dados, comentários e thumbnails:
  `yt-dlp --js-runtimes node`. Legendas costumam ser bloqueadas por excesso
  de pedidos: não insista, transcreva a partir do arquivo de vídeo. Os dados
  do `yt-dlp` trazem o gráfico de partes mais repetidas do vídeo (`heatmap`).
  Ele mostra o que o público volta para ver; não mostra onde as pessoas saem
  do vídeo.
- Música provisória: Kevin MacLeod (incompetech.com, CC BY 4.0); as 9 faixas e os créditos
  estão no `producao/video-01/video.json`. Os Shorts usam as mesmas, pelo clima do roteiro
  (`producao/shorts/<nome>/short.json`): curiosa e suspense → Sneaky Snitch; mágica →
  Heartwarming; correria e perseguição → Spazzmatica Polka; doce, caixinha e serenata →
  Wholesome; escola → Carefree; travessa → Monkeys Spinning Monkeys. O `montar_teste.py`
  baixa sozinho para `producao/video-01/musicas/` (crie a pasta antes); não fica no repositório.
- Efeitos sonoros provisórios: Mixkit (licença gratuita do Mixkit, "Sound
  Effects Free License"). O catálogo `producao/efeitos.json` tem 45 efeitos
  (`id`, `titulo`, `url`, `ate_s`, `nivel_db` e, opcional, `semitons`, que sobe o tom; o "grito" é o 2205 com +4); o `montar_teste.py` baixa o
  preview `https://assets.mixkit.co/active_storage/sfx/{id}/{id}-preview.mp3`
  para `producao/efeitos/cache/` (fora do git). A amostra para o usuário
  ouvir: `producao/efeitos/amostra/` (sem o grito novo).
- Transcrição dos vídeos de referência: faster-whisper, modelo "small", no
  computador da nuvem (não gasta créditos).
- Fonte da legenda: Montserrat Black (licença OFL), em `ferramentas/fontes/`. Fontes das
  thumbnails (Google Fonts, licenças junto): Luckiest Guy, Bangers, Creepster e Anton.
- Demucs (separar voz e música): não está instalado; o endereço do modelo
  era liberado na rede.

### Scripts (`ferramentas/`, como usar em `ferramentas/LEIAME.md`)

Os mais usados estão no `CLAUDE.md`. Os outros desta fase:

```
python3 -I ferramentas/roteiro_medir.py ROTEIRO.md --ppm 167 --comparar analises/01-custki-cidade-proibido-cobrir-o-rosto/transcricao.txt analises/02-msa-no-one-has-seen-my-real-face/transcricao.txt
python3 -I ferramentas/voz_pronta.py PASTA_DO_TESTE PASTA_DA_NARRACAO SAIDA.wav [--json montagem.json]
python3 -I ferramentas/cerebro_assets.py kromo|cenario IMAGEM --nome NOME
python3 -I ferramentas/cerebro_assets.py personagem FOLHA --nome NOME
python3 -I ferramentas/guia_narracao.py roteiros/01-zero-vira-zumbi/narracao-dicas.json
python3 -I ferramentas/medir_movimento.py VIDEO PASTA_SAIDA [--inicio S] [--fim S]
python3 -I ferramentas/medir_cores.py VIDEO planos.csv
python3 -I ferramentas/contar_enquadramentos.py VIDEO PLANOS.csv [LIMIAR]
python3 -I ferramentas/conferir_padrao.py VIDEO.mp4 [--movimento PASTA] [--sem-medir]
python3 -I -m pytest -q ferramentas/test_cerebro.py
```

O `montar_teste.py` lê o `montagem.json` da pasta: `"base"` (a receita),
`"divide"` (corta uma linha em dois numa palavra), `"silenciar"` (tira um som
fora do texto sem mexer no tempo) e a camada `perto` (a profundidade). Ele
grava `<video>-medidas.json` ao lado do vídeo. No `video.json` do vídeo
inteiro, cada bloco pode ter `"silenciar"` e `"dividir_a_partir_de"` (o
número de palavras a partir do qual uma linha vira dois cortes; nos blocos
16 e 17, 4), que o `cenas_para_montagem.py` passa para o bloco.

## 5. Onde está a versão final de cada texto, prompt e configuração

Tudo o que foi definido está nestes arquivos, na íntegra:

| O quê | Onde |
|---|---|
| A receita da montagem (câmera, cor, legenda, voz e música) | `cerebro/modelo/montagem-base.json` |
| Os alvos do padrão | `cerebro/modelo/alvos.json` |
| As regras que nunca mudam | `cerebro/regras.md` |
| Os 9 temas e a linha de cada um | `cerebro/temas.md` |
| Os modelos de prompt e o bloco de estilo | `cerebro/prompt.md` |
| A receita de movimento e as medidas das referências | `cerebro/biblioteca/movimento.md` |
| O estilo, os personagens e as expressões | `cerebro/biblioteca/estilo.md` |
| As instruções e os pedidos do ChatGPT | `cerebro/chatgpt/instrucoes.txt` e `cerebro/chatgpt/pedidos.md` |
| As 50 referências visuais para fixar no ChatGPT | `cerebro/chatgpt/referencias-visuais-do-canal.pdf` (gerado de `referencias-visuais.json` por `ferramentas/referencias_visuais.py`) |
| Os prompts do avatar | `producao/avatar/prompts-chatgpt.md` |
| A história aprovada do vídeo 01 | `roteiros/01-zero-vira-zumbi/historia.md` |
| Como a narração é escrita e conferida | `roteiros/01-zero-vira-zumbi/plano.md` |
| A narração do vídeo 01 | `roteiros/01-zero-vira-zumbi/roteiro.md` |
| Os prompts das imagens do vídeo 01 (o gancho, as cenas 11 a 13 e as 15 folhas) | `roteiros/01-zero-vira-zumbi/imagens.md` |
| As bases das histórias 20 e 21 | `roteiros/20-menina-espia/historia.md` e `roteiros/21-guarda-costas/historia.md` |
| As regras de retenção dos vídeos longos (com a conferência de 10 perguntas) | `cerebro/retencao.md` |
| As análises de retenção, quadro a quadro | `analises/01-custki-cidade-proibido-cobrir-o-rosto/retencao.md`, `analises/03-custki-obrigado-a-casar/retencao.md`, `analises/02-msa-no-one-has-seen-my-real-face/retencao.md`, `analises/04-msa-im-a-secret-star/retencao.md`, `analises/05-tenkai-renasci-como-tigre-gordo/retencao.md`, `analises/03-custki-shorts/retencao-shorts.md` |
| A identidade dos Shorts [proposta] | `cerebro/shorts/identidade.md` |
| A receita e os alvos dos Shorts (aprovados) | `cerebro/modelo/montagem-short.json` e `alvos-short.json` |
| O manual de produção (o PDF do usuário preenchido, com os 4 prompts) | `docs/manual-de-producao.md`; o PDF original em `docs/recebidos/Bases_Criacao_Canal_do_0.pdf` |
| Os Shorts: bases, narrações e prompts | `roteiros/s01-diretora-apaixonada/` (36 prompts em `imagens.md`), `s02-troquei-com-o-cachorro/`, `s03-tenis-que-corre-sozinho/`, `s04-preso-no-armario/` (base e narração propostas) |
| O lote 5 do vídeo 01 (prompts) | `roteiros/01-zero-vira-zumbi/lote-5-imagens.md` |
| O plano de montagem do vídeo 01 | `producao/video-01/video.json` e `producao/video-01/cenas/*.jsonl` |
| Os efeitos sonoros | `producao/efeitos.json` |
| A base longa da ideia 31 (rascunho) | `roteiros/31-preso-no-armario/historia.md` |
| O método B → C, na íntegra | `docs/metodo-b-para-c.md` |
| O modelo de C aprovado | `analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md` |
| O método de animação (o tutorial da LABS) | `referencias/tutorial-animacao-labs.md` e a skill `recriar-animacao` |
| A voz: vozes testadas, códigos, custos | `producao/voz.md` |
| O guia de narração | `producao/voz/guia-de-narracao.md` |
| A música e os efeitos | `producao/som.md` |
| As ideias e os nomes do canal | `ideias/banco-de-ideias.md` e `ideias/nomes-do-canal.md` |
| A comparação com o Custki e as propostas de melhoria | `referencias/custki-e-nossa-producao.md` |
| Os quadros do Custki usados na comparação | `referencias/custki-quadros/` |
| Como passar as informações para o Claude (a resposta de 02/12/2026) | `docs/como-me-passar-informacoes.md` |
| Como postar: horários, título, descrição, campos da API, o que o usuário faz no Studio e os mitos | `cerebro/postagem.md` |
| O padrão de thumbnail e o prompt da thumbnail do vídeo 01 | `cerebro/thumbnail.md` |
| O tutorial do Google Cloud | `docs/postagem/tutorial-google-cloud.md` |
| As páginas do app do Google (início e privacidade) | repositório `arthurpernomian/arthurpernomian.github.io`: `index.html` e `privacidade.html` |
| As thumbnails da rodada 1 do vídeo 01 | `roteiros/01-zero-vira-zumbi/thumbnail/thumb-1` a `thumb-6` (PNG, 1672x941) |
| Os 3 prompts da rodada 2 das thumbnails | `roteiros/01-zero-vira-zumbi/thumbnail/prompts-v2.md` |
| O plano e os resultados do teste A/B | `roteiros/01-zero-vira-zumbi/thumbnail/teste-ab.md` |
| A thumbnail de estilo base e a análise dela | `referencias/thumbnails/estilo-base-do-usuario.jpg` e `estilo-base-analise.md` |
| A namorada do Kromo: descrição fixa e 3 prompts | `cerebro/personagens/namorada-prompts.md`; referência em `cerebro/personagens/referencias/namorada-referencia-do-usuario.jpg` |
| A pop star Neon | `cerebro/personagens/LEIAME.md` |
| O trecho do banheiro e dos balões do S04 (aprovado) | `roteiros/s04-preso-no-armario/roteiro.md` (1:25 a 1:30, 0:29 a 0:39, 2:15 a 2:26) |
| A pesquisa de postagem, SEO e API, com as fontes | `referencias/postagem-pesquisa-2026-12-05.md` |
| Os horários dos canais do nicho e as thumbnails estudadas | `referencias/dados/horarios-de-postagem-2026-12-05.txt` e `referencias/thumbnails/` |
| As versões antigas das cenas 3, 7 e 13 e a imagem base do avatar (Pinterest) | `roteiros/01-zero-vira-zumbi/imagens/antigas/` e `producao/avatar/referencia/imagem-base-pinterest.jpg` |
| O catálogo das identidades (conteúdo, visual, thumbnail) | `cerebro/identidades.md` |
| A Emoção Dirigida: o estudo, o método (6 passos, 8 alavancas, receitas e modelo de prompt), o prompt do 1º teste e o pedido melhorado | `cerebro/testes/emocao-dirigida/estudo.md`, `metodo.md` (o prompt `thumb-ed-1-sombras` no fim) e `prompt-melhorado.md` |
| O estudo de tipografia e as receitas de texto por emoção | `cerebro/testes/emocao-dirigida/tipografia.md` |
| As receitas de texto das thumbnails (JSON do `thumbnail.py`) | `roteiros/01-zero-vira-zumbi/thumbnail/emocao-dirigida/*.json` |
| O vídeo em partes: o estudo das novelas e as regras do corte e do resumo | `cerebro/partes.md`; o script em `producao/video-01/partes/fazer_partes.sh` |
| A regra do cabelo e o exemplo do que evitar | `cerebro/regras.md` ("O cabelo das pessoas") e `referencias/nao-usar/2026-12-06-cabelo-armado-evitar.jpg`; resumo no fim de `cerebro/prompt.md` |
| A montagem dos Shorts (configuração, cenas, ajustes) | `producao/shorts/s01-diretora/` e `producao/shorts/s04-armario/` (`short.json`, `cenas/01-inteira.jsonl`, `blocos/01-inteira/montagem.json`) |
| Os pedidos das vozes dos Shorts | `roteiros/s01-diretora-apaixonada/narracao/01-inteira/pedido.json` e o mesmo no S04 |
| Os pacotes de postagem do vídeo 01 (inteiro e em partes) | `roteiros/01-zero-vira-zumbi/postagem.json`, `postagem-parte-1.json`, `postagem-parte-2.json` |
| A rodada 1 do teste A/B escolhida pelo usuário | `roteiros/01-zero-vira-zumbi/thumbnail/teste-ab.md` e `"thumbnails_teste"` no `postagem.json` |

## 6. A confirmar

As 11 perguntas de 10/12/2026 foram respondidas na sessão "Canal Kromo 08" (respostas em
`DECISOES.md`, "Respostas do 'A confirmar' (10/12/2026)"). Ficam:

1. **Nome da identidade 3D:** "Blocos em Cena" foi escolha minha. O usuário prefere outro?
2. **Vídeo 01:** posso puxar pela API de estatísticas as origens do tráfego? E o usuário pode
   mandar a foto das impressões e da taxa de cliques (Studio, Alcance)?
3. **Computador:** quer que eu procure a mesma potência mais barata (outras lojas ou em peças)?
   Qual o teto de preço?
5. **Respondido em 10/12 [usuário]:** bases do S05 e do S06 aprovadas ("sim"); biblioteca
   fixa ("sim", `cerebro/shorts/biblioteca-fixa.md`); Shorts todo dia às 12h e 18h ("pode"); voz
   do S02 e do S03 liberada ("pode", uns 2.900 créditos). Depois: narrações do S05 e do S06
   aprovadas ("Sim"). Falta: pacotes de ideias novas (pela skill `cerebro-do-canal`).
4. **Sketchfab:** quando criar a conta, avisar para eu pedir a chave pelo formulário seguro do
   ambiente (só quando o 3D voltar).

## 7. O que mudou no fim da sessão

- 16/12/2026, 11ª parte (no PC): **cabelo oficial do Kromo no 3D decidido**: metade verde-limão, metade branco (já é o padrão do `blocos.kromo()`). Em seguida o usuário pediu textura leve nas roupas e, nos secundários, textura, profundidade, luz e sombra, sem o contorno forte. Depois: cena do armário com os bonecos de blocos, ventilação, porta e colisão.
- 16/12/2026, 10ª parte (no PC): o usuário pediu o mesmo cabelo **também em branco**: `ref-a2-branco`. Falta ele escolher entre o branco e o `ref-a2-limao`.
- 16/12/2026, 9ª parte (no PC): o usuário pediu o cabelo num **verde-limão vivo** (mandou a cor, uns #77ff00). Versão atual: `ref-a2-limao` (`producao/testes/2026-12-16-bonecos-blocos/estilos.py`). Falta ele avaliar.
- 16/12/2026, 8ª parte (no PC): o usuário gostou do cabelo A em verde ("tem potencial") e pediu menos volume e as costas mais naturais. Feito: `ref-a2-verde` (`producao/testes/2026-12-16-bonecos-blocos/estilos.py`). Falta ele avaliar; aprovado, é o cabelo do Kromo no 3D.
- 16/12/2026, 7ª parte (no PC): o usuário achou os cabelos 1 a 14 estranhos e pediu para **recriar exatamente os 2 das referências 16 e 17**. Feitos por medida da foto em `producao/testes/2026-12-16-bonecos-blocos/estilos.py` (castanho e verde; ver `ANALISE-CABELOS.md` e `ref-comparacao.jpg`). Falta ele avaliar e escolher estilo e cor.
- 16/12/2026, 6ª parte (no PC): o usuário pediu **cabelos curtos**; feitos 6, numerados de 9 a 14 em `producao/testes/2026-12-16-bonecos-blocos/cabelos-curtos.jpg` (os de 1 a 8 estão em `cabelos-todos.jpg`). Falta ele escolher.
- 16/12/2026, 5ª parte (no PC): o usuário gostou mais do cabelo natural e pediu outros; agora são **8 cabelos verdes numerados** em `producao/testes/2026-12-16-bonecos-blocos/cabelos-todos.jpg` (1 solto, 2 espetado, 3 ao meio, 4 de lado, 5 tigela, 6 topete, 7 moicano, 8 chama). Falta ele escolher.
- 16/12/2026, 4ª parte (no PC): **cabelo natural e verde** para o Kromo, solto e espetado (`producao/testes/2026-12-16-bonecos-blocos/opcao-natural-*.jpg`, código em `fios.py`). Falta o usuário escolher; se for faixa ou touca, trocar o cabelo antigo delas por este.
- 16/12/2026, 3ª parte (no PC): **faixa e touca verdes** para o Kromo, em 4 versões (`producao/testes/2026-12-16-bonecos-blocos/opcao-faixa-*.jpg` e `opcao-touca*.jpg`). O usuário ainda vai escolher a cabeça do Kromo entre todas as opções.
- 16/12/2026, 2ª parte (no PC): **3 opções de cabeça para o Kromo** (cabelo solto, cabelo espetado e panela) feitas a pedido do usuário; ele ainda vai escolher entre elas e o pintinho. Fotos: `producao/testes/2026-12-16-bonecos-blocos/opcao-*.jpg`.
- 16/12/2026 (no PC): **corpo de blocos clássico para todos os bonecos do 3D** e **Kromo novo**: camisa e tênis verdes, calça preta, sem cabelo, pintinho amarelo na cabeça, contorno preto forte, rostos bem expressivos [usuário]. Substitui o de cartola, o Bacon e os bonecos do Studio. Fotos prontas; o usuário ainda não avaliou. **Próximo:** ouvir a avaliação, pôr os bonecos na cena do S04 e corrigir a porta, a ventilação e a colisão. Tudo em `producao/testes/2026-12-16-bonecos-blocos/LEIAME.md`. O controle da tela do PC só com pedido, e devolver logo que acabar (em 16/12 o usuário ficou preso na tela).
- 15/12/2026, 10ª parte (no PC): **o Kromo do 3D agora é o de cartola** [usuário]: corpo liso, cartola preta, gravata borboleta vermelha, pernas menores. Prévia de 29 s refeita na mesma página. O usuário ainda não avaliou esta versão. **Próximo:** ouvir a avaliação; a Nina, o Seu Gervásio e a professora continuam com as roupas e a proporção antigas (perguntar se mudam também). Detalhes: `producao/testes/2026-12-15-bonecos-blender/LEIAME.md`.
- 15/12/2026, 9ª parte (no PC): **os 4 bonecos do Studio foram exportados e atuam no Blender**, na cena do S04 em plano único de 29 s, com voz, música, efeitos e legenda (prévia 540x960, 30 qps; link da página na linha "Bonecos no Blender" da parte 4, "Páginas publicadas"). O usuário ainda não avaliou. **Próximo:** ouvir a avaliação; depois o cenário com Sketchfab e Poly Haven e a versão final em 1080x1920 a 60 qps. Como rodar e defeitos: `producao/testes/2026-12-15-bonecos-blender/LEIAME.md`. As malhas ficam só no PC (`Projetos\Kromo3D\bonecos-export`), porque são de criadores do Roblox e o repositório é público. Também: o `kubo` foi baixado; app do Claude e Claude Code na última versão; resposta sobre o Remote Control em `docs/remote-control-pastas.md`.
- 15/12/2026, 8ª parte: **3ª versão dos 4 bonecos no Studio** (mais finos, a pedido do usuário; boné de lado, moletom com capuz, macacão, casaco aberto, sorriso), salva em arquivo. O projeto agora fica em `C:\Users\Pichau\Desktop\Projetos\Kromo3D\Canal-Historias-Roblox`. O usuário ainda não avaliou. **Próximo:** exportar para o Blender (precisa do mouse do PC livre) e ajustar pela avaliação. Detalhes: `producao/testes/2026-12-15-bonecos-studio/LEIAME.md`.
- 15/12/2026, 7ª parte: **1ª versão dos 4 bonecos montada no Roblox Studio** (a ponte MCP funcionou), com corpo em blocos com mãos e roupas 3D do catálogo, sem comprar nada. O usuário ainda não avaliou. Script para refazer, fotos, diferenças e próximos passos: `producao/testes/2026-12-15-bonecos-studio/LEIAME.md`. **Próximo:** ouvir a avaliação, trocar as peças que destoam, exportar e levar ao Blender.
- 15/12/2026, 6ª parte: **Roblox Studio ligado ao Claude Code** (feito pela sessão, com o controle da tela): no Studio em português, com um lugar aberto, o botão "MCP off" no canto de baixo à direita abre "Configurações do Assistente > Servidores MCP"; ligado "Ativar o Studio como servidor MCP"; "Data access", ChatGPT (codex) e Visual Studio Code ficaram **desligados**. No Claude Code: `claude mcp add --transport stdio -s user Roblox_Studio -- cmd.exe /c C:\Users\Pichau\AppData\Local\Roblox\mcp.bat` (status "Connected"). **A ponte só aparece numa sessão nova**, com o Studio aberto. Próximo: na sessão nova, montar os 4 bonecos no Studio (roupas do catálogo), exportar e levar ao Blender.
- 15/12/2026, 5ª parte: **"Use Blender, sketchfab, poliheaven"** e **"Eu não vou montar. Você vai. Vamos te dar o acesso ao roblox studio para você desenvolver. Se tiver alguma API para ser instalada me diga também"** [usuário]. Caminho escolhido [minha escolha]: o **servidor MCP que já vem no Roblox Studio** (https://create.roblox.com/docs/studio/mcp; o `studio-rust-mcp-server` do GitHub foi arquivado em 04/2026). No PC já existem o Studio e o `%LOCALAPPDATA%\Roblox\mcp.bat` [observado]. Para ligar: no Studio, Assistant > … > Manage MCP Servers > "Enable Studio as MCP server" e, em Quick connect, ligar o Claude Code (ou `claude mcp add -s user Roblox_Studio -- cmd.exe /c "%LOCALAPPDATA%\Roblox\mcp.bat"`); depois abrir sessão nova. Ferramentas dele: `execute_luau`, `search_asset`/`insert_asset` (loja de criadores), `generate_avatar` (R15), `screen_capture`, `save_place` etc. **Não tem ferramenta de exportar modelo**: o `.obj` sai pelo "Export Selection" do Studio, que a sessão faz pelo computer-use. Plano: montar os bonecos no Studio com roupas do catálogo, exportar, animar e renderizar no Blender com HDRI e texturas do Poly Haven; Sketchfab para objetos (precisa da chave `SKETCHFAB_TOKEN` no ambiente para baixar).

- 15/12/2026, 4ª parte (sessão "Canal Kromo 11", no PC): Kromo novo **só no 3D** [usuário]. Feitos o acabamento do Kromo, os outros 3 bonecos na base e a cena em plano único (`cena_plano_unico.py`, não renderizada). O usuário: **"os bonecos não estão no padrão. O que você está precisando?"**. Resposta: bonecos feitos por código não chegam no padrão da referência (modelo esculpido); pedidos modelos 3D de verdade (avatar exportado do Roblox Studio ou modelos prontos). **Próximo:** ver a resposta do usuário; com os modelos, trocar o `kromo_novo.py`/`personagens.py` por modelos importados e renderizar a cena (o caminho da câmera continua valendo). Detalhes no `LEIAME.md` do teste.

- 15/12/2026, 3ª parte (sessão "Canal Kromo 10", no PC). O usuário quer:
  - bonecos iguais às referências de `cerebro/biblia/referencias-r6/`;
  - **vídeo sem cortes** (plano único), com expressão, câmera e movimentos fluidos;
  - o **Kromo novo**: sem o capuz de zumbi, com moletom verde e boné de lado;
  - o boneco de terno como **base definitiva**.

  Já feitos: `estilo.py`, `boneco.py` (mãos com dedos) e `kromo_novo.py`, em `producao/testes/2026-12-15-kromo-plano-unico/`. **Próximo:** seguir o `LEIAME.md` dessa pasta: acabamento do Kromo, Nina e os outros na base, a cena em plano único (roteiro da câmera pronto) e o vídeo para o usuário por página privada. Respondido (15/12, sessão seguinte): o Kromo novo vale **só para o 3D**; os Shorts em 2D seguem com o do capuz [usuário].

- 15/12/2026, 2ª parte (sessão "Canal Kromo 10", no PC): o usuário não gostou do 1º teste ("boneco muito grande", "não consegui ouvir nada de audio", "não está no padrão exato do jogo roblox"). Os 10 vídeos de referência (Ryex e Custki) foram medidos quadro a quadro direto do Drive, sem copiar; os resultados estão em `analises/07-quadro-a-quadro/LEIAME.md`. A bíblia do outro projeto foi adaptada em `cerebro/biblia/kromo-3d.md`. Há identidades novas em teste: **R6 de Cinema** (visual) e **Kromo Ligeiro** (conteúdo). O teste novo, `producao/testes/2026-12-15-kromo-r6/`, tem bonecos R6 nas medidas do Roblox e 29 s do S04 com voz, música, efeitos e legenda. O vídeo final foi entregue por página privada. **Próximo:** ouvir a avaliação do usuário. Se aprovar, levar o R6 de Cinema para um Short inteiro. Se não, ajustar pela lista dele. Pendente: o usuário não respondeu se quer o `claude remote-control` ligando sozinho com o Windows.

- 15/12/2026 (sessão "Canal Kromo 10", **rodou no PC do usuário**, `C:\Users\Pichau\Desktop\Kromo3D\Canal-Historias-Roblox`):
  Blender 5.3.1, ffmpeg e Pillow instalados no PC; o repositório agora é **público** (o usuário mudou; o PC
  clona sem login, mas o push pede o login do GitHub no PC). Feito: itens 1 a 5 da parte 11 da receita 3D e a
  cena estendida para **30 s** (pedido do usuário). O render roda na RTX 5060 Ti a ~0,9 s por quadro (Eevee,
  32 amostras, 1080x1920, 60 qps); os quadros ficam em `%LOCALAPPDATA%\kromo3d-render\v2` (fora do git).
  O usuário achou as prévias **"ainda ruim"** e vai avaliar o vídeo de 30 s para ajustarmos. Próximo: ouvir o
  que ele quer mudar; depois os itens 6 a 12 (o Kromo: cabelo, capuz, cabeça lisa; rostos do ChatGPT; cenário
  com texturas e alunos; animação). Sugestão de ritmo para os ajustes: prévias a 30 qps e 540x960
  (uns 4 a 5 min cada), o 60 qps só na versão final [proposta]. Como rodar: `producao/testes/2026-12-10-identidade-3d/LEIAME.md`.
  **Render de 30 s pronto** (1.800 quadros, 30 s, 36 MB): cópia em `C:\Users\Pichau\Desktop\Kromo3D\kromo3d-teste-30s.mp4`
  e página privada com o vídeo (18 MB) em https://claude.ai/artifact/22Jf2JG2TatQ2L9ZfPUAZe. **Numa sessão aberta no
  PC, o SendUserFile não entrega** ("not on a project thread"): mandar vídeos por página privada (claude-artifacts)
  [medido]. Defeitos vistos na conferência [observado]: o plano 16 (por cima do ombro) fica tampado pelo corpo dele,
  o close 17 tem o braço esticado na frente da câmera, e há faixas de degradê (banding) nas paredes escuras com névoa.
  Prévias decididas pelo usuário: `--previa` e render em modo animação (ver o LEIAME do teste).

- 14/12/2026 (sessão "Canal Kromo 09", começo): o PC novo já aparece no Remote Control como
  **PICHAUP-GJ8S4KT**, pasta **Kromo3D**, mas ainda "not_available" para a nuvem (causas comuns: app do
  Claude no Windows desatualizado, ou a opção de deixar sessões da nuvem rodarem comandos desligada).
  Pedido ao usuário para liberar. S07 e S08 seguem esperando as imagens.
  Placa de vídeo do PC novo [usuário, 14/12/2026]: **NVIDIA GeForce RTX 5060 Ti** (o render no Blender
  usa CUDA/OptiX). O `claude` de terminal não está instalado no PC ("não é reconhecido"); a pasta veio
  pelo app: o passo é atualizar o app (claude.ai/download) ou instalar o terminal
  (`irm https://claude.ai/install.ps1 | iex`) e rodar `claude remote-control` na pasta Kromo3D.
  Feito no mesmo dia: Git e Claude Code 2.1.346 instalados no PC; `claude remote-control` ligado em
  `C:\Users\Pichau\Desktop\Kromo3D` ("Connected"), mas a pasta continua "not_available" para a sessão
  da nuvem (Windows). Caminho escolhido: o 3D roda numa sessão aberta no próprio PC (pelo link do
  remote-control ou pela aba Code), que clona o repositório dentro da Kromo3D e segue a receita.
- 14/12/2026 (fim da sessão "Canal Kromo 08", sessão nova aberta por pedido do usuário):
  **3D volta** ("Estou com o pc novo, vamos testar o modelo 3d de edição. Analise os vídeos do
  cutski e do ryex do drive e tente recriar"). Feito: análise dos 7 Shorts do Ryex + comparação
  com o Custki (`analises/06-ryex/LEIAME.md`) e a receita numérica para o Blender
  (`cerebro/3d/receita-3d.md`, parte 11 = o que mudar no `producao/testes/2026-12-10-identidade-3d/
  cena_kromo_corredor.py`). Falta: (1) ligar o PC novo: nenhuma pasta dele está liberada para a
  nuvem (DESKTOP-AFGHE0A aparece com "not_available"); sem ele, rodar numa sessão do Claude no
  próprio PC; perguntar a placa de vídeo; (2) aplicar a receita no script e renderizar o 1º teste
  de uns 10 s no PC; (3) decidir com o usuário: `alvos-3d.json` próprio (o Ryex reprova no
  conferidor atual: soco ~0, pan 22%/s, brilho 0,34-0,58), capuz liso ou facetado, rostos 2D vindos
  do ChatGPT. Em paralelo: o S07 e o S08 esperam as imagens do usuário.
- 13/12/2026: S07 (`roteiros/s07-zelador-ninja/`) e S08 (`roteiros/s08-gamer-famosa/`) com base, roteiro, voz e
  `imagens.md` prontos; zips dos pedidos enviados ao usuário. Ao chegar as imagens: conferir, folhas.json,
  ampliar, short.json, cenas, checar_palavras, montar, conferir e postar nos próximos horários livres
  (12h e 18h). `publicar_em` está "A DEFINIR" (o postar_youtube.py só confere com data). O S08 traz o
  cenário novo `c-quarto-pc`: pôr na biblioteca fixa.
- 11/12/2026 (noite, 22h45 UTC): **S05 passou na 2ª montagem e foi agendado para 12/12 às 18h**
  (https://youtu.be/PHc_8xsxMFw). Fila vazia: próximo passo é criar novos Shorts (S07 em diante) pela
  skill `cerebro-do-canal` e pedir só as imagens ao usuário.
- 11/12/2026 (noite): **S06 agendado para 13/12 às 12h** (https://youtu.be/TUK85w2Eavo). O S05 não passou
  na 1ª montagem (plano de 3,07 s e soco medido 1,9%): linha 33 dividida em "fantasia" e 20 entradas
  grandes (rosto/perto pulando ou subindo) trocadas por "entra": false; montando de novo para 12/12 às
  18h. Dica: entrada grande na tela é lida como corte pelo medidor e esconde o soco. A versão antiga
  das cenas ficou no scratchpad (perde-se). O `checar_palavras.py` já existe.
- 11/12/2026 (tarde): **S03 montado e agendado para 12/12 às 12h** (https://youtu.be/HOsE0SRCmMA).
  Próximos: S05 e S06 (ampliar, folhas.json, short.json, cenas, montar). Antes de montar, rode o
  conferidor das palavras de cada corte (texto/ação com palavra que cai no outro corte do "divide"
  faz o `montar_teste.py` parar): fazer dele uma ferramenta é uma boa ideia.
- 11/12/2026 (sessão "Canal Kromo 08"): **S02 montado, passou no padrão e agendado para 11/12 às 18h**
  (https://youtu.be/dX95OHvxfpo). Próximo: retomar a ampliação do S03, S05 e S06
  (`ampliar_lote.sh` no scratchpad, ou de novo pelo `ferramentas/ampliar.py`) e montar o S03 do mesmo
  jeito (folhas.json, short.json, cenas, `montar_teste.py`, `conferir_padrao.py`). Seu Tonhão do S02
  ainda sem imagem própria (usado o Gervásio do S04).
- 10/12/2026 (sessão "Canal Kromo 08", meio): narrações do S05 e do S06 aprovadas; pedidos de
  imagem do S05 e do S06 escritos (15 imagens novas cada, `imagens.md`) e zips mandados ao
  usuário; vozes do S02 e do S03 gravadas (2.286 créditos); 45 imagens do S02/S03 conferidas
  (10 voltaram para refazer, zip mandado); ampliação das aprovadas para `imagens-ampliadas/`
  (fora do git; torch na CPU, uns 4 min por imagem; o lote pula as que já existem);
  `ferramentas/pedidos_zip.py` agora lê o "Anexe" de várias linhas e pedidos que vêm depois.
  A pele do Kromo nos prompts: "morena clara de sempre" (igual à `producao/avatar.md`).
- 10/12/2026 (mesma sessão, noite): as 30 imagens do S05 e do S06 chegaram e foram conferidas,
  todas certas (`roteiros/s05-*/imagens/` e `roteiros/s06-*/imagens/`). A `cena-bercario.png`
  veio 992x1586 (um pouco mais larga que 9:16): a montagem corta as laterais. A ampliação
  (uns 1,5 min por imagem) roda em lote para S02, S03, S05 e S06; se o contêiner reiniciar,
  rode de novo: ela pula as prontas.

- 10/12/2026 (sessão "Canal Kromo 08", começo): respostas das 11 perguntas; identidades visuais
  separadas (Blocos Vivos e Blocos em Cena, com a tabela por ponto em `cerebro/identidades.md`);
  alvo do pan dos Shorts 1 a 8% e receita com `deriva_pan` 0,0055, `ppm` 180 e `fator_maximo`
  1,4 (159 testes passaram); 3D parado; título dos Shorts em teste. Partes 1, 2 e 6 reescritas.

- 10/12/2026 (sessão "Canal Kromo 07"): pedido de teste da identidade 3D; Ryex como
  referência (pasta `ryex` no Drive); 1º teste de 10 s no Blender mandado ao usuário (sem
  os dentes); estimativas de computador (`docs/computador-para-3d.md`); os 3 vídeos no ar,
  com os primeiros números. Parte 1 (passos 1 e 2), parte 6 e este registro atualizados.

- 07/12/2026 (sessão "Canal Kromo 07"): respostas do "A confirmar"; `ferramentas/drive.py`
  (Drive, só leitura); Shorts S01 e S04 montados, aprovados e agendados; a Bia nova;
  `ferramentas/ampliar.py` (nitidez) e a regra das folhas dos Shorts; contador e placar na
  edição (`hud` e `texto` nas cenas). Partes 1 e 6 reescritas.

- 06/12/2026 (sessão "Canal Kromo 06"): Google Cloud conferido e completo; pacote do vídeo 01
  aprovado; lote 5 nas cenas (com a 2ª folha do Kromo pequeno); vídeo 01 montado de novo e
  agendado (https://youtu.be/0i1ru2xVGW4); canal verificado; identidades com nome; Emoção
  Dirigida (estudo, método, tipografia, `thumbnail.py`, 2 thumbnails no teste A/B); regra do
  cabelo; vídeo em partes (`cerebro/partes.md`); vozes e cenas dos Shorts S01 e S04. Este
  arquivo foi reescrito nas partes 0, 1, 2 e 6; as partes 3, 4 e 5 ganharam itens.

- 05/12/2026 (sessão "Canal Kromo 04"): respostas do "A confirmar"; o
  Google Cloud feito pelo usuário (projeto, app, cliente, token, variáveis);
  o site do app no GitHub Pages; o escopo de estatísticas; a namorada do
  Kromo (prompts); as thumbnails da rodada 1, a análise do estilo base, os
  prompts v2 e o plano do teste A/B. Partes 0, 1, 2, 3, 4, 6 e 7 atualizadas.

- 05/12/2026 (sessão seguinte): respostas do "A confirmar" registradas;
  tutorial, postagem e thumbnail mandados; projeto do Google Cloud criado.
  Partes 1, 4, 6 e 7 atualizadas.

- 05/12/2026 (fim): o canal Kromoverso foi criado [usuário]; não é para
  crianças, como o Custki [usuário]; tutorial do Google Cloud; pesquisa de
  postagem, SEO e horários; `cerebro/postagem.md` e `cerebro/thumbnail.md`
  (horários e thumbnail em proposta). Partes 1 a 7 atualizadas.

- 05/12/2026 (tarde): vídeo 01 em 1080p60 (4 partes e a versão compactada
  mandadas); 55 imagens dos Shorts S01 e S04 conferidas e guardadas; o
  `avatar_pecas.py` junta as partes soltas de cada quarto; prompt 29b (o
  caderno com a Nina nova). Parte 1 reescrita.
- 05/12/2026 (noite): S04 completo; grito de menina no começo do vídeo 01
  (vídeo, partes e compactado refeitos).
- 05/12/2026 (noite): 6 zips conferidos (S01 completo; S04 47 de 50); a
  mãe da Nina muda [usuário]; prompts 11, 12 e 50 refeitos e mandados.

- 05/12/2026 (sessão seguinte, começo): as respostas da parte 6 registradas;
  partes 1, 4 e 6 atualizadas.
- 05/12/2026 (fim): vídeo 01 aprovado; a fila (S01, S04, depois a história
  20); a regra do número de imagens; a amostra dos efeitos; arquivos para o
  usuário vão pelo chat. Partes 1, 2, 3, 4 e 6 reescritas.
- 05/12/2026: análise de retenção dos vídeos do Drive → `cerebro/retencao.md`;
  identidade dos Shorts (proposta); Short S04 (base e narração); prompts do
  S01 e do lote 5; efeitos sonoros por catálogo (`producao/efeitos.json`,
  `montar_teste.py`); `"silenciar"` e `"dividir_a_partir_de"` por bloco no
  `cenas_para_montagem.py`; manual de produção (`docs/manual-de-producao.md`);
  o vídeo 01 montado de novo. Este arquivo foi reescrito nas partes 1, 2, 6 e 7.
- 05/12/2026 (madrugada): o vídeo 01 montado de novo com o lote 4 passou no
  padrão e foi mandado ao usuário (720p). Novo: `ferramentas/juntar_video.py`
  (emenda a abertura e os blocos e grava as medidas do vídeo inteiro). Este
  arquivo foi reescrito nas partes 0, 1, 2, 6 e 7.
- 04/12/2026: lote 4 (35 imagens) chegou, conferido e posto nas cenas dos 20
  blocos; o `FOLHAS` do `avatar_pecas.py` ganhou 9 folhas novas.
- 04/12/2026: o vídeo 01 foi montado inteiro pela primeira vez (467 cenas
  escritas por ajudantes; a linha de 9 palavras ou mais vira dois cortes
  sozinha; a música toca desde o começo de cada bloco).
- 04/12/2026: Shorts de 2 a 3 min, alvos e receita aprovados; narrações dos 3
  aprovadas; Roblox Studio em aberto; a diretora elegante.
- 04/12/2026: a história 20 aprovada e respondida; a 21 reservada; rede sem
  restrição; textura no próximo vídeo; conferir toda imagem e devolver as
  erradas.

**12ª parte (16/12/2026, fim do dia; o usuário precisou desligar o PC):** elenco novo (cabelos, jardineira com volume, Nina sem chapéu) e
rostos novos prontos; a cena viva está programada e com fotos conferidas, mas **o vídeo ainda não foi renderizado**. Continuar por
`producao/testes/2026-12-16-bonecos-blocos/LEIAME.md`, seção "A cena viva".

O que falta, em ordem:
1. Rodar `cena_viva.py -- SAIDA --previa --colisao` sozinho (duas rodadas juntas brigam pelo mesmo arquivo temporário). Na última
   conferência, antes dos ajustes finais de pose e câmera, sobrou 1 colisão: `kromo_braco_e` x `nina_braco_d`, entre 3,13 e 28,53 s, até 0,58.
   As poses mudaram depois disso, então é preciso conferir de novo.
2. Quadros ainda fracos: 9,1 s (a Nina de costas), 17,8 s (o braço do Kromo tapa a boca da Nina), 20,4 s (o zelador de costas),
   28,7 s (o rosto da Nina cortado à direita e os dois braços encostados).
3. Conferir se a trama na imagem sumiu em 16,8 s (a correção das luzes `rosto*` entrou no código, mas não foi renderizada).
4. Grafismos (`grafismos.py`, ainda não existe): linhas de impacto no "cancelada", no "Clec" e no grito; seta e círculo na ventilação.
   `cena_viva.py -- SAIDA --previa --tela tela.json` foi escrito para dar a posição de cada rosto na tela, mas nunca foi rodado.
5. Render completo da prévia (870 quadros), montar com `../2026-12-15-bonecos-blender/montar.py PASTA SAIDA.mp4 --qps 30` e enviar.

**Atualização (16/12/2026, depois): vídeo pronto e enviado, falta o usuário avaliar.** Prévia de 29 s, 720x1280, 30 qps. As pendências
1 a 5 acima foram feitas. Colisão: sobraram 3 encostões do braço do Kromo no da Nina: 3,13 s (0,07), 10,73 s (0,06) e 20,60 a 20,73 s (0,39,
com a porta fechando na frente). `grafismos.py` desenha o círculo e a seta da ventilação e as linhas de impacto, e monta com um sopro em cada
troca de plano. Passos: `cena_viva.py -- QUADROS --previa --res 720x1280 --amostras 24`; `cena_viva.py -- X --previa --tela tela.json`;
depois, com o Python do Blender, `grafismos.py QUADROS tela.json SAIDA.mp4`. Nunca rodar dois Blender desta cena juntos.

### Menina nova, modelos de rosto, texturas, acabamento e wolfcut (16/12/2026)

Pedidos [usuário]: "Quero testar outros modelos de boca e olhos. Adicione textura nas bolas do armário e em todos os outros objetos. Quero
outra menina. Faça dois testes da nova menina..." (fotos em `cerebro/biblia/referencias-blocos/18.jpg` e `19.jpg`); "O que uma animação
profissional tem de parte visual... adicione essas caracteristicas no nosso projeto"; "Faça um corte de cabelo que seja fluido. O estilo do
cabelo é tipo um wolfcut" (Kromo).

- `menina.py` (teste1, teste2) e `conferir_menina.py`; na cena: `cena_viva.py ... --menina 1` ou `2`. [minha escolha] ombros e coxas cobertos,
  diferente das fotos: personagem criança.
- `rosto_vivo.modelo(olhos, boca)`: 1 classico/classica, 2 boneca/delicada, 3 anime/anime, 4 botao/borracha, 5 gibi/gibi; dá para misturar. Folha: `rosto_vivo.py --modelos ARQ.png`.
- `texturas.py` e `acabamento.py`, ligados na `cena_viva.py` (`--simples` desliga). A lista do que é profissional: `ACABAMENTO.md`.
- `wolfcut.py`: o cabelo oficial do Kromo agora; o anterior continua em `estilos.oficial`.
- Colisão conferida com a menina 1: os mesmos 3 encostões de braço de antes. O cabelo comprido não entra na conta.
- **Falta:** o usuário escolher a menina e o modelo de rosto (dela e do Kromo); depois, render completo com isso e montagem.

**Correção da menina (16/12/2026)** [usuário]: "A menina tá muito estranha. A cabeça enorme os olhos rosto e boca não estão combinando com ela. Ela é
mulher está muito grande horizontalmente. tem que ser mais fina". Feito em `menina.afina()`: tronco com cintura, ombros, braços e pernas mais
finos e cabeça menor (medidas nas constantes do arquivo); rosto novo, o modelo 6 (`suave`/`suave`). Vale só para ela; os outros seguem no bloco clássico.

**Escolhas do usuário (16/12/2026):** "Menina de cabelo marrom... substitua a nina" (ela ainda não tem nome; no código continua `nina`); o wolfcut "ficou muito
volumoso" e, depois, o usuário pediu "Eu quero o kromo 1, do cabelo para cima. Mas arrume a parte de cima", entendido como o primeiro cabelo
(topete) com o alto refeito: `estilos.topete`. "Eu não quero boca assim nunca": a boca de anime (vermelha, em V, com um dentinho) foi apagada do
código e fica proibida. O rosto do Kromo continua o modelo 1.

**Versão 2 do vídeo do armário enviada em 16/12/2026** (29 s, 720x1280, 30 qps, menina de cabelo marrom, topete refeito, texturas e acabamento). Colisão: 1 encostão de braço (20,67 s, 0,12), com a porta fechando. Falta: avaliação do usuário, o nome da menina e, aprovada, a versão final em 1080x1920 a 60 qps.

**16/12/2026, vídeo do armário aprovado:** "Está ótimo o vídeo criado" [usuário], sobre a versão 2. Ela é a referência fixa do 3D em blocos. A skill
`kromo-blocos-3d` (`.claude/skills/`) foi criada com o padrão, as regras, a ordem de trabalho e os erros que já aconteceram.
Em aberto: o nome da menina e a versão final em 1080x1920 a 60 qps.

**16/12/2026, Ana, biblioteca e versão final:** [usuário] "Faça uma biblioteca visual também. A menina se chama Ana"; a versão final em 1080x1920 a 60 quadros foi
autorizada ("pode fazer"), com os planos de 11 s e 28 s corrigidos; "Depois de terminar sua tarefa, refaça o shorts do preso no armário com minha crush nesse estilo
3D". Biblioteca: `cerebro/biblioteca/kromo-3d/`, página https://claude.ai/artifact/HfGLUW5KK79wc3vFNJgFES. Para o Short: a narração do S04 (224 s) diz "Nina" em duas frases (aos 5,0 s e aos 217,5 s);
com a Ana, elas precisam ser regravadas.
