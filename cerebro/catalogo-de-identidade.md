# Catálogo de identidade: tudo o que medimos, como medir e onde guardar (26/12/2026)

## O pedido
[usuário, 26/12/2026]:
- "cada estilo de vídeo que criarmos terá uma skill diferente. E cada skill vai ter uma identidade de conteudo e identidade visual."
- "Juntando todas as nossas informações que extraimos no kromo e em outras produções visuais junte todas as informações que você tem sobre
  identidade de conteudo e identidade visual. Precisa ter também o método para extrair cada uma dessas informações que você listar e as
  biblias envolvidas para salvar essas informações e preservar ao longo do tempo."

## Para que serve
- É a **lista mestra**: cada item que define uma identidade, com o método para extrair de qualquer vídeo e onde o resultado fica guardado.
- **As skills por formato ainda não existem.** Elas só serão criadas **depois de o usuário revisar os métodos**, com a revisão de outra
  IA [usuário, 26/12/2026: "Não pedi para você criar skill. eu falei que elas serão criadas, mas ainda tenho que revisar os métodos antes"].
- As 4 previstas: terror com virada, desigualdade com herói exceção, aventura e sobrevivência, comédia e meme. Hoje existem só as análises
  de cada formato, em `analises/10-formatos/`.
- A skill `kromo-blocos-3d` é da produção atual e **não foi mexida** [usuário: "eu não quero que você mexa agora nessa skill porque ela é
  para um tipo especifico de produção que estamos fazendo"].

## As duas identidades (definição do usuário, 26/12/2026)
- **Identidade visual:** "somente aquilo que mexe na estética, cor, luz, sombra, detalhes dos personagens, como eles são feitos, estilo".
- **Identidade de conteúdo:** "tudo aquilo que está relacionado com a história e como elas aparecem para o espectador. Movimento de camera,
  cortes, dinamismo, transicão, ritmo, movimento de personagens".

---

## 1. As ferramentas de extração (o "como")

| Código | Ferramenta | O que dá | Comando |
|---|---|---|---|
| **F1** | `ferramentas/quadro_a_quadro.py` | **Todos os frames:** corte, câmera (dx, dy, zoom, giro), movimento dentro da imagem (`mexe`), brilho por faixa, saturação, matiz, RGB, escuro, estourado, vinheta, nitidez, área de legenda. Com `--planos`: um resumo por plano. | `python3 -I ferramentas/quadro_a_quadro.py VIDEO q.csv` e depois `--planos q.csv planos.csv` |
| **F2** | `ferramentas/medir_movimento.py` | A câmera de cada plano: tipo (zoom, pan), curva mais parecida, soco no corte, deriva; movimento dos personagens | `python3 -I ferramentas/medir_movimento.py VIDEO PASTA` |
| **F3** | `ferramentas/medir_cores.py` | Paleta de 10 cores, saturação e brilho do frame do meio de cada plano | `python3 -I ferramentas/medir_cores.py VIDEO planos.csv` |
| **F4** | `ferramentas/audio_faixas.py` | Voz, música e efeitos separados (Demucs); volume de cada faixa por frame; eventos sonoros; batida (BPM); palavras com tempo; LUFS | `python3 -I ferramentas/audio_faixas.py VIDEO PASTA --idioma pt` |
| **F5** | `ferramentas/transcrever_local.py` | A fala com o tempo de cada palavra, de graça (faster-whisper) | `python3 -I ferramentas/transcrever_local.py VIDEO fala.json` |
| **F6** | `ferramentas/folhas_planos.py` | Um frame por plano em folhas, para **olhar** a estética e a encenação | `python3 -I ferramentas/folhas_planos.py VIDEO planos.csv fala.json PASTA` |
| **F7** | `analises/10-formatos/scripts/` | Resumo de muitos vídeos (`resumir_referencias.py`), o começo de 3 s (`comeco_3s.py`), métricas por formato com sílabas por segundo (`metricas_por_formato.py`) e o lote que baixa, mede e transcreve (`medir_lote.sh`) | ver o começo de cada arquivo |
| **F8** | `ferramentas/medir_voz.py` | Expressividade da narração, palavra por palavra | `python3 -I ferramentas/medir_voz.py AUDIO palavras.json` |
| **F9** | `ferramentas/roteiro_medir.py` | Mede um roteiro nosso antes de gravar (palavras, falas, cortes e efeitos por minuto) | `python3 -I ferramentas/roteiro_medir.py ROTEIRO.md` |
| **F10** | `ferramentas/conferir_acoes.py` | Um frame em cada palavra de ação ou quantidade, para conferir se a imagem faz o que a voz diz | `python3 -I ferramentas/conferir_acoes.py VIDEO palavras.json PASTA` |
| **F11** | API do YouTube e `desempenho_youtube.py` | Números públicos de qualquer vídeo; a retenção (Analytics) dos nossos | ver `ferramentas/LEIAME.md` |
| **F12** | **Leitura humana com a Bíblia** | Tudo o que nenhum programa mede: a função de cada cena, o tom, o porquê das escolhas | Bíblia 2.4, parte 4 e Estudos A a D |
| **F13** | Pesquisa profissional | Ganchos e práticas validados fora das referências | skill `anthropic-skills:deep-research`; exemplo: `analises/09-referencias-roblox/reports/` |

**Regras do método:**
- Toda análise de vídeo é **frame a frame**, lendo todos os frames.
- Os vídeos de terceiros nunca vão para o repositório (ele é público). Ficam no Drive, e a medida é feita numa pasta temporária.
- Comparar velocidade de fala entre línguas **só em sílabas por segundo**, nunca em palavras por minuto (correção de 26/12/2026).

---

## 2. Os itens da identidade de conteúdo

| # | Item | O que é | Como extrair | Onde fica guardado |
|---|---|---|---|---|
| C01 | Premissa e regra do mundo | A frase que diz a lei estranha e o castigo | F5 (1ª frase) + F12 | Bíblia parte 2 ("Premissa", "Regras do mundo"); perfil da skill |
| C02 | Pergunta dramática | O que faz querer ver até o fim | F12 | Bíblia parte 2 |
| C03 | Molde da história em passos | Os passos e onde cada um cai (% do vídeo) | F5 (tempos das palavras) + F12, em vários vídeos | Skill do formato; Kromo Lore parte 1 |
| C04 | Gancho da 1ª frase | O molde da frase de abertura | F5 + contagem em muitos vídeos (F7) | Skill do formato; `analises/09-referencias-roblox/ESTUDO.md` |
| C05 | Abertura dos 2 primeiros segundos | O que se vê junto com a 1ª frase (a regra acontecendo, quem reage) | F6 com frames de 0,5 e 2 s + F7 `comeco_3s.py` | Skill do formato; identidade de conteúdo |
| C06 | A vez do herói | Quando o perigo vira pessoal | F5 (tempo da frase) | Skill do formato |
| C07 | Caso anterior | Quem já sofreu a regra antes | F5 + F12 | Skill do formato |
| C08 | Escalada | Quantos degraus, de quanto em quanto tempo | F5 + F12 | Skill do formato; Bíblia C3.4 |
| C09 | Pistas plantadas | Onde a solução aparece antes | F12 | Bíblia C3.1; skill do formato |
| C10 | Virada | O tipo de virada e onde cai | F5 + F12 | Skill do formato |
| C11 | Final e última frase | O tipo de final; se retoma o começo | F5 | Skill do formato |
| C12 | Pedido de inscrição | Se existe e se está dentro da história | F5 | Skill do formato |
| C13 | Tom e limite de intensidade | Grau de medo, humor, tristeza | F12 + Bíblia C5 (ficha do gênero) | Bíblia parte 2 ("Limites de intensidade"); skill |
| C14 | Elenco e papéis | Herói fixo, amigo, mentor, monstro | F5 + F6 | Bíblia parte 2 ("Personagens"); skill |
| C15 | Duração | Tamanho do vídeo | F1 | Skill do formato |
| C16 | Velocidade da fala | **Sílabas por segundo** enquanto fala | F5 + F7 (`metricas_por_formato.py`) | Skill do formato; identidade de conteúdo parte 3 |
| C17 | Ocupação da fala e pausas | % do vídeo com voz; pausas de mais de 1 s | F5 + F7 | Skill do formato |
| C18 | Cortes e planos | Cortes por minuto, plano mediano e mais longo, cortes nos 3 primeiros s | F1 (`--planos`) | Skill do formato; Bíblia C4 (V-01) |
| C19 | Movimento de câmera | Zoom e pan por segundo, soco no corte, curvas | F1 + F2 | Skill do formato; `cerebro/3d/receita-3d.md` |
| C20 | Transições | Corte seco, desfoque, chicote, fusão | F1 (dif_hist e corte) + F6 | Bíblia Estudo A ("Montagem e transições"); skill |
| C21 | Dinamismo | Movimento dentro da imagem (`mexe`), no começo e no resto | F1 + F7 (`comeco_3s.py`) | Skill do formato; identidade de conteúdo |
| C22 | Atuação | Quanto o corpo se mexe, quantas trocas de expressão, quem reage | F2 (resto) + F6 | Skill do formato |
| C23 | Ações reais e quantidade | Contato, força, nada atravessando, número de pessoas | F10 + a ficha de planos | `cerebro/3d/ficha-de-planos.md` |
| C24 | Tempo da legenda | Palavra por palavra, junto com a fala | F1 (área de legenda) + F6 | Skill do formato |
| C25 | Música | Qual, onde entra e sai, volume em relação à voz | F4 | `cerebro/musicas-3d.md`; skill |
| C26 | Efeitos sonoros | Quantos por minuto, presos a quais palavras | F4 (eventos) | `roteiros/*/som-3d/`; skill |
| C27 | Volume final | LUFS e voz acima do fundo | F4 | `producao/som.md`; skill |
| C28 | Ritmo de humor | Piadas por minuto, bordão repetido | F5 + F12 | Skill do formato (comédia); Kromo Lore |
| C29 | Retenção | Quanto do vídeo assistem; onde caem | F11 (Analytics, depois de 1 a 2 dias) | `DECISOES.md`; `coordenacao/estado-nuvem.md` |
| C30 | Embalagem | Título, capa e a promessa dos primeiros segundos | F11 + F12 | `cerebro/postagem.md`, `cerebro/thumbnail.md` |

## 3. Os itens da identidade visual

| # | Item | O que é | Como extrair | Onde fica guardado |
|---|---|---|---|---|
| V01 | Estilo geral | Roblox de jogo, render de cinema, mistura | F6 + F12 | Skill do formato; `cerebro/identidade-visual.md` |
| V02 | Como os personagens são feitos | Corpo, proporção, roupa, textura, contorno | F6 + F12 | `cerebro/identidade-visual.md`; skill `kromo-blocos-3d` |
| V03 | O desenho do rosto e das expressões | Formato da boca, olhos, sobrancelhas, lágrimas | F6, com recortes do rosto | `cerebro/identidade-visual.md`; biblioteca `cerebro/biblioteca/kromo-3d/` |
| V04 | Cabelo e pele | Cortes, cores, tons de pele | F6 | `cerebro/identidade-visual.md` |
| V05 | Monstros e criaturas | Desenho, detalhe, quanto assusta | F6 + F12 | Skill do formato |
| V06 | Paleta e saturação | Cores dominantes e quanta cor | F1 (`sat`, `matiz`, RGB) + F3 | Skill do formato |
| V07 | Brilho e contraste | Brilho médio, % escuro, % estourado | F1 (`luma`, `escuro`, `estourado`) | Skill do formato |
| V08 | Luz e sombra | Direção, cor da luz, sombra dura ou suave | F6 + F12 (Bíblia Estudo A, parte C) | Skill do formato; `cerebro/biblia/kromo-3d.md` |
| V09 | Atmosfera | Névoa, vinheta, céu | F1 (`vinheta`) + F6 | Skill do formato |
| V10 | Nitidez e profundidade | Fundo desfocado ou nítido | F1 (`nitidez`) + F6 | Skill do formato |
| V11 | Cenários e escala | Tipo de lugar, tamanho, quantos por vídeo | F6 + F12 | Skill do formato |
| V12 | Materiais e texturas | Madeira, pedra, plástico, quão real | F6 + F12 | `cerebro/identidade-visual.md` |
| V13 | Aparência da legenda | Letra, cor, contorno, posição | F6 | Skill do formato |
| V14 | Formato de entrega | 1080x1920, frames por segundo | F1 / ffprobe | Skill do formato |
| V15 | Assinatura do canal | O que só o Kromo tem: o contorno, o cabelo de duas cores | F6 | `cerebro/identidade-visual.md` |

---

## 4. As bíblias e os arquivos que guardam (e como preservar)

| Arquivo | Papel | Regra de preservação |
|---|---|---|
| `cerebro/biblia/Biblia_de_Producao_Audiovisual.md` (edição 2.4) | **A bíblia mãe:** o que olhar em qualquer vídeo. Parte 2: o perfil da obra. C3: invariantes. C4: controles variáveis. C5: fichas por gênero (Terror, Comédia, Infantil e aventura). Estudos A e B: visual e áudio. Estudo D: método. | **Intacta**: nunca se edita. Cada formato preenche uma cópia. |
| `cerebro/biblia/kromo-3d.md` | Bíblia adaptada ao Kromo em 3D (visual e ritmo medidos no Ryex e no Custki) | Só acrescenta; não apaga. |
| `cerebro/biblia/kromo-lore.md` | Bíblia preenchida da identidade Kromo Lore | **Separada e guardada** [usuário]. Correção só com o texto antigo ao lado (ex.: V-01). |
| `.claude/skills/<formato>/biblia.md` (**prevista**, depois da revisão) | A bíblia preenchida de cada formato: perfil da obra (parte 2), controles (C4) e ficha do gênero (C5) | Muda só com teste ou pedido do usuário. |
| `cerebro/identidade-visual.md` e `cerebro/identidade-de-conteudo.md` | O que vale para o Kromo em geral | Mudou? Anotar no `DECISOES.md`. |
| `cerebro/identidades.md` | O catálogo com nome e status de cada identidade | Toda identidade nova entra no mesmo dia. |
| `DECISOES.md` | Toda decisão, com data e as palavras do usuário | Só acrescenta no fim. |
| `analises/*` | As medidas frame a frame de onde tudo saiu | Ficam; um número só muda com nova medida. |
| `docs/metodo-anterior-2026-12-26/` + ramo `claude/metodo-anterior-2026-12-26` | Volta de emergência dos métodos | Não apagar. |

**Como uma identidade se mantém ao longo do tempo:**
1. **O número vem da medida:** cada valor da skill cita de onde saiu (`analises/...`).
2. **O que o usuário aprovou é fixo:** só muda com pedido dele, anotado no `DECISOES.md` com a data e as palavras.
3. **Um teste por vez:** uma mudança entra como opção e só vira padrão depois de o desempenho (C29) mostrar que foi melhor.
4. **Antes de entregar:** conferir o vídeo contra a skill do formato (a lista de conferência no fim de cada skill) e rodar a F10.
5. **Sessão nova começa lendo** o `CLAUDE.md`, este catálogo e a skill do formato em uso.
