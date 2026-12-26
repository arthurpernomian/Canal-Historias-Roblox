# Catálogo de identidade: todos os itens, como extrair e onde guardar

**26/12/2026:** a revisão das identidades virou a bíblia padrão (`cerebro/biblia/BIBLIA-PADRAO.md`) e trouxe um catálogo revisado (`docs/recebidos/revisao-identidades-2026-12-26/02-Catalogo.csv`: visual 71, conteúdo 95, som 31, produção 28, publicação 4, resultados 4). As 4 skills por formato já existem (`.claude/skills/<formato>/`); onde esta tabela diz "skill do formato", é a `biblia-do-formato.md` delas. Este arquivo ainda não foi trocado pelo revisado: a troca linha a linha fica para quando o usuário pedir.

Refeito em 26/12/2026. A 1ª versão, com só 45 itens, estava incompleta [usuário: "Quer dizer que se eu pegar um filme de holliwood todas as
informações visuais, de conteudo e audio vão conseguir serem expressas em só 45 classificações?"; "Obvio que voce refaz"].

**De onde saem os itens:**
- todas as listas da Bíblia 2.4 (`cerebro/biblia/Biblia_de_Producao_Audiovisual.md`):
  - os 30 fundamentos visuais;
  - os 20 elementos de áudio e os 18 efeitos;
  - os 40 invariantes (C3);
  - os 15 controles (C4);
  - os 14 campos do perfil (parte 2);
  - os 11 itens da ficha frame a frame;
- tudo o que medimos nas referências (`analises/`);
- o que um filme grande usa e a Bíblia não lista: proporção de tela, lente, grão, figurino, subtexto, tema, mixagem em vários canais e
  outros.

**Itens que não se aplicam a um Short do Kromo continuam na lista,** com o valor "fixo" ou "não se aplica", para a decisão ser tomada de
propósito.

## As identidades (definição do usuário, 26/12/2026)
- **Identidade visual:** "somente aquilo que mexe na estética, cor, luz, sombra, detalhes dos personagens, como eles são feitos, estilo".
  **Como é o mundo e quem está nele.**
- **Identidade de conteúdo:** "tudo aquilo que está relacionado com a história e como elas aparecem para o espectador. Movimento de câmera,
  cortes, dinamismo, transição, ritmo, movimento de personagens". **O que acontece e como é mostrado.**
- **Identidade sonora:** tudo o que se ouve (voz, música, efeitos, ambiente, silêncio, mixagem). É a 3ª identidade [usuário, 26/12/2026:
  "Terceira identidade"]; na Bíblia, o Estudo B.
- **Camada de produção (P):** não é identidade, mas protege as duas (versões, testes, direitos). Vem da Bíblia, C3.5 a C3.10.

**Itens na fronteira:** são decididos assim e marcados com ⚑.
- O **desenho** de uma coisa é visual: como o rosto é feito, como a luz é montada.
- O **uso** dela na história é conteúdo: quando o personagem faz a expressão, para onde a luz leva o olhar naquele plano.

## As ferramentas de extração (código usado na coluna "Método")

| Código | Ferramenta | Mede sozinha |
|---|---|---|
| F1 | `ferramentas/quadro_a_quadro.py` (todos os frames; `--planos` por plano): corte, dx, dy, zoom, giro, resíduo, `mexe`, brilho por faixa, saturação, matiz, RGB, escuro, estourado, vinheta, nitidez, área de legenda | sim |
| F2 | `ferramentas/medir_movimento.py`: câmera por plano (tipo, curva, soco, deriva), movimento dos personagens | sim |
| F3 | `ferramentas/medir_cores.py`: paleta de 10 cores por plano | sim |
| F4 | `ferramentas/audio_faixas.py`: voz, música e efeitos separados; volume por frame; eventos; BPM; palavras; LUFS | sim |
| F5 | `ferramentas/transcrever_local.py`: fala com o tempo de cada palavra | sim |
| F6 | `ferramentas/folhas_planos.py`: um frame por plano, para olhar | não, só prepara para olhar |
| F7 | `analises/10-formatos/scripts/`: resumo de muitos vídeos, os 3 primeiros segundos, métricas por formato (sílabas por segundo) | sim |
| F8 | `ferramentas/medir_voz.py`: expressividade da voz por palavra | sim |
| F9 | `ferramentas/roteiro_medir.py`: mede um roteiro antes de gravar | sim |
| F10 | `ferramentas/conferir_acoes.py`: um frame em cada palavra de ação ou quantidade | não, só prepara para olhar |
| F11 | API do YouTube e Analytics (`desempenho_youtube.py`) | sim |
| F12 | Leitura humana pela Bíblia, com ficha e contagem em vários vídeos (parte 4 e Estudos A a D) | não |
| F13 | Pesquisa profissional (skill `anthropic-skills:deep-research`) | não |
| F14 | ffprobe e ffmpeg (formato, frames por segundo, codec, faixas) | sim |
| **SF** | **Sem ferramenta hoje**: precisa ser criada ou feita à mão | — |

**Status do método:** **A** = automático; **S** = a ferramenta prepara e uma pessoa conta; **M** = só manual; **SF** = sem ferramenta.

---

# IDENTIDADE VISUAL (estética)

## V-A. Estilo e tratamento geral
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-A1 | Linguagem da imagem | jogo em tempo real, render de cinema, cartum, misto | F6+F12 | M | identidade visual | A §2 C; C4 V-06 |
| V-A2 | Grau de realismo e física aparente | cartunesco ou fiel; exagero | F6+F12 | M | identidade visual | C4 V-06; I-14 |
| V-A3 | Nível de detalhe | poucos ou muitos polígonos; densidade de detalhe | F6+F12 | M | identidade visual | A 19 |
| V-A4 | Assinatura visual do canal | o que só o canal tem (contorno no Kromo, cabelo de duas cores) | F6 | M | identidade visual | I-38 |
| V-A5 | Consistência visual entre planos e vídeos | modelo, cor e luz iguais | F6 em vários vídeos + F1 (cor por plano) | S | identidade visual | I-21, I-26; A 30 |

## V-B. Personagens: como são feitos
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-B1 | Corpo e proporção | cabeça, tronco e membros em medida; altura relativa | F6 + medida em pixels | S (SF para medida automática) | `kromo-blocos-3d`; identidade visual | ficha 3 |
| V-B2 | Silhueta | se é reconhecível só pela sombra | F6 (silhueta em preto) | S | identidade visual | I-11 |
| V-B3 | Contorno | espessura, cor, quem tem | F6 + recorte | M | identidade visual | ficha 3 |
| V-B4 | Material do corpo | fosco ou brilhante, textura | F6 + recorte | M | identidade visual | ficha 11 |
| V-B5 | Figurino | peças, cores, estampas, estilo de avatar | F6 | M | identidade visual; personagens | A 20 |
| V-B6 | Cabelo | corte, volume, cores, regras (meninas com cabelo liso) | F6 | M | identidade visual | A 20 |
| V-B7 | Pele | tons; o que é proibido (amarelo Roblox; verde só em zumbi) | F1 (cor no recorte) + F6 | S | identidade visual | A 20 |
| V-B8 | Acessórios e objetos pessoais | o que cada um carrega | F6 | M | personagens | A 20 |
| V-B9 | Ficha por personagem fixo | Kromo, Ana e outros: modelo aprovado | — | — | `cerebro/personagens/`, biblioteca | I-21 |
| V-B10 | Figurantes e multidão | variedade de roupa e cabelo; quantos modelos | F6 | M | identidade visual | A 19 |

## V-C. Rosto: o desenho
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-C1 | Olhos | forma, tamanho, brilho, pupila, cílios | F6 + recorte do rosto | M | identidade visual; biblioteca | ficha 2 |
| V-C2 | Boca | formas usadas ("O" preto, arco, onda, sorriso); a proibida | F6 + recorte | M | identidade visual | ficha 2 |
| V-C3 | Sobrancelhas | espessura, inclinações | F6 + recorte | M | identidade visual | ficha 2 |
| V-C4 | Sinais extras | lágrimas em faixa, suor, rubor, olhos de coração, rachaduras | F6 | M | identidade visual | ficha 2 |
| V-C5 | Biblioteca de expressões | cada expressão desenhada, com nome | F6 + modelagem | M | `cerebro/biblioteca/kromo-3d/` | ficha 2 |
| V-C6 | Rosto 2D (decalque) ou 3D | técnica do rosto | F6 | M | identidade visual | — |

## V-D. Criaturas e monstros
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-D1 | Desenho da criatura | forma, partes, detalhe estranho | F6 | M | skill do formato | A 19 |
| V-D2 | Escala | quantas vezes maior que o herói | F6 + medida | S | skill do formato | I-16 |
| V-D3 | Nível de feiura ou assustador | aceitável x passou do limite (o S15) | F6+F12 | M | skill do formato | C4 V-13 |
| V-D4 | Acabamento em relação aos bonecos | mais ou menos detalhado que o elenco | F6 | M | skill do formato | — |

## V-E. Cenário e direção de arte
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-E1 | Tipo de lugar e época | cidade, ilha, escola; quando | F6 | M | skill do formato | A 19; I-15 |
| V-E2 | Escala e geografia do mundo | grande ou pequeno; distâncias | F6+F12 | M | skill do formato | I-16 |
| V-E3 | Densidade de objetos | vazio ou cheio; objetos que contam história | F6 | M | skill do formato | I-15 |
| V-E4 | Objetos-chave (props) | o objeto da regra (recibo, estátua, corda) | F6 | M | roteiro | A 19 |
| V-E5 | Placas e texto no cenário | permitido ou não; língua | F6 | M | identidade visual | A 29 |
| V-E6 | Inventário do cenário | cada objeto: tamanho, posição, cor; profundidade | SF (mapa de profundidade) | SF | — | ficha 7 |
| V-E7 | Céu e fundo | dia, noite, pôr do sol, cor do céu | F1 (`luma_cima`, RGB de cima) + F6 | S | skill do formato | A 18 |

## V-F. Materiais e superfícies
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-F1 | Tipo de material | madeira, pedra, plástico, metal, tecido | F6 + recorte | M | identidade visual | ficha 11; A 21 |
| V-F2 | Cor na luz e na sombra | dois valores por material | recorte + F1 | S | — | ficha 11 |
| V-F3 | Brilho | fosco, acetinado, úmido | recorte | M | — | ficha 11 |
| V-F4 | Relevo, textura, translucidez | — | recorte | M | — | ficha 11 |
| V-F5 | Borda nítida ou difusa | — | recorte + F1 (nitidez) | S | — | ficha 11 |
| V-F6 | Fonte dos materiais | Poly Haven, Sketchfab, feito à mão | registro | M | créditos do vídeo | I-36 |

## V-G. Luz e sombra
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-G1 | Luz principal | direção, cor, força | F6+F12 (leitura das sombras) | M | skill; `kromo-blocos-3d` | ficha 4; A 16 |
| V-G2 | Preenchimento e recorte | existem? de onde? | F6+F12 | M | skill | ficha 4 |
| V-G3 | Sombra | dura ou suave; densidade | F6 + F1 (escuro) | S | skill | A 17 |
| V-G4 | Contraste e exposição | faixa de brilho; % escuro e estourado | F1 | A | skill | A 17; C4 V-08 |
| V-G5 | Luz prática | lanterna, janela, fogo | F6 | M | skill | A 16 |
| V-G6 | Luz por momento ⚑ | o desenho de cada clima de luz (noite azul, pôr do sol) | F6 + F1 por trecho | S | skill | A 18 |
| V-G7 | Rosto iluminado | o rosto sempre legível? | F6 + F1 (brilho no recorte) | S | identidade visual | A 7 |

## V-H. Cor
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-H1 | Paleta | 10 cores dominantes | F3 | A | skill | A 18 |
| V-H2 | Saturação | mediana e faixa | F1 | A | skill | A 18; C4 V-08 |
| V-H3 | Brilho médio | mediana e faixa; cima, meio e baixo | F1 | A | skill | A 17 |
| V-H4 | Matiz dominante e temperatura | quente ou frio | F1 (matiz, RGB) | A | skill | A 18 |
| V-H5 | Trajetória de cor ⚑ | como a cor muda ao longo do vídeo (cinza até a virada, cor no fim) | F1 por trecho (o desenho da paleta é visual; quando muda é conteúdo) | A | skill | A 18 |
| V-H6 | Cor por personagem | cada um com a sua cor | F6 | M | personagens | A 20 |
| V-H7 | Separação figura e fundo | contraste entre personagem e cenário | F1 + recorte | S | skill | A 7 |

## V-I. Atmosfera e óptica (aparência)
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-I1 | Névoa e neblina | quanta; de que cor | F6 + F1 (saturação baixa, contraste) | S | identidade visual | A 21 |
| V-I2 | Partículas | poeira, neve, faísca | F6 | M | skill | A 21 |
| V-I3 | Vinheta | força | F1 (`vinheta`) | A | skill | ficha 5 |
| V-I4 | Grão e ruído | — | SF | SF | — | ficha 5 |
| V-I5 | Brilho e bloom | luz que vaza | F6 + F1 (estourado) | S | skill | A 28 |
| V-I6 | Aparência do desfoque | do fundo (profundidade) e de movimento | F6 + F1 (nitidez) | S | skill | ficha 5; A 13 |
| V-I7 | Nitidez geral | — | F1 (`nitidez`) | A | skill | A 28 |

## V-J. Acabamento e correção de cor
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-J1 | Curva e tratamento de cor | contraste final, LUT, look | F1 (histograma) + F12 | S | `kromo-blocos-3d` | A 28 |
| V-J2 | Uniformidade entre planos | cor igual em planos vizinhos | F1 por plano | A | — | I-32 |
| V-J3 | Efeitos visuais | brilho mágico, fumaça, rachaduras | F6 | M | skill | A 27 |

## V-K. Grafismo e legenda (aparência)
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-K1 | Fonte da legenda | família, peso, maiúsculas ou minúsculas | F6 | M | identidade visual | A 29 |
| V-K2 | Cor, contorno, destaque | — | F6 | M | identidade visual | A 29 |
| V-K3 | Posição e tamanho | % da altura e da largura | F6 + medida | S (F1 falhou com legenda amarela) | identidade visual | A 29 |
| V-K4 | Outros grafismos | contadores, logos, ícones | F6 | M | skill | A 29 |

## V-L. Formato técnico da imagem
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| V-L1 | Proporção e resolução | 9:16, 1080x1920 | F14 | A | identidade visual | A 30 |
| V-L2 | Frames por segundo | 30 ou 60 | F14 | A | `kromo-blocos-3d` | A 30 |
| V-L3 | Codec e qualidade de entrega | sem recomprimir | F14 | A | `cerebro/postagem.md` | I-32 |
| V-L4 | Área segura | o que fica livre da interface do Shorts | F6 | M | identidade visual | C7 |

---

# IDENTIDADE DE CONTEÚDO (a história e como ela aparece)

## C-A. Premissa, mundo e perfil
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-A1 | Premissa (logline) | quem quer o quê, o que impede, o que está em jogo | F5+F12 | M | bíblia do formato | I-01; parte 2 |
| C-A2 | Pergunta dramática | — | F12 | M | bíblia do formato | I-02 |
| C-A3 | Regras do mundo | o que é possível, o que custa, o que nunca acontece | F5+F12 | M | bíblia do formato | I-14; parte 2 |
| C-A4 | Tema | o que a história diz no fundo | F12 | M | bíblia do formato | (filme) |
| C-A5 | Gênero, subgênero e tom | terror, comédia...; o tom | F12 + Bíblia C5 | M | bíblia do formato | parte 2; C5 |
| C-A6 | Limites de intensidade | um exemplo aceitável e um que passa | F12 | M | bíblia do formato | parte 2; C4 V-03, V-13 |
| C-A7 | Público, idade, idioma | — | — | — | bíblia do formato | parte 2; C6 |
| C-A8 | Ponto de vista e narrador | quem conta, em que pessoa, o que sabe | F5+F12 | M | bíblia do formato | A 2; parte 2 |
| C-A9 | Objetivo emocional | o que o público sente no fim | F12 | M | bíblia do formato | parte 2 |
| C-A10 | Classificação e sensibilidades | temas a evitar | F12 | M | bíblia do formato | parte 2; I-37 |

## C-B. Estrutura da história
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-B1 | Molde em passos | passos e onde cada um cai, em % e em segundos | F5 (tempo das palavras) + F12 em vários vídeos | S | skill do formato | I-04 |
| C-B2 | Gancho falado | molde da 1ª frase; o tempo | F5 + contagem (F7) | S | skill | I-17 |
| C-B3 | Abertura nos 2 primeiros segundos | o que se vê; quem reage | F6 (frames de 0,5 e 2 s) + F7 | S | skill | I-17 |
| C-B4 | A vez do herói | quando o perigo fica pessoal | F5 | S | skill | I-09 |
| C-B5 | Caso anterior | quem já sofreu; quando | F5+F12 | S | skill | I-05 |
| C-B6 | Exposição | como as regras são explicadas; mostrar antes de dizer | F5+F6 | M | skill | I-07 |
| C-B7 | Escalada | quantos degraus, intervalo, se é contada | F5+F12 | S | skill | I-06 |
| C-B8 | Pistas (preparação e recompensa) | onde a pista aparece e onde paga | F5+F12 | S | skill | I-05 |
| C-B9 | Ponto mais baixo | onde cai | F5+F12 | M | skill | — |
| C-B10 | Virada | tipo e onde cai; virada dupla | F5+F12 | S | skill | I-08 |
| C-B11 | Clímax | o momento mais intenso e se é legível | F12 + F1 (cortes, movimento) + F4 (volume) | S | skill | I-19 |
| C-B12 | Final | fechado, aberto, agridoce, escuro | F5+F12 | M | skill | I-08 |
| C-B13 | Última frase | tamanho; se retoma o começo | F5 | A+M | skill | I-38 |
| C-B14 | Pedido de inscrição | se existe e se está dentro da história | F5 | A | skill | I-39 |
| C-B15 | Alternância de intensidade | tensão e alívio ao longo do vídeo | F1 + F4 (curva) + F12 | S | skill | I-18 |
| C-B16 | Densidade de informação | ideias por minuto; repetição | F5+F12 | M | skill | C4 V-02 |
| C-B17 | Complexidade narrativa | linear ou não; quantos pontos de vista | F12 | M | skill | C4 V-11 |
| C-B18 | Clareza x ambiguidade | quanto fica aberto | F12 | M | skill | C4 V-04 |
| C-B19 | Duração e ponto de corte | segundos; corta logo depois da recompensa? | F14 + F5 | A | skill | I-20; C4 V-14 |
| C-B20 | Série ou história solta | continuação, gancho para outro episódio | F12 | M | skill | — |

## C-C. Personagens na história
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-C1 | Elenco e papéis | herói fixo, amigo, parente, mentor, vilão, monstro | F5+F6 | M | skill | parte 2 |
| C-C2 | Desejo e obstáculo | legíveis em cada cena? | F12 | M | skill | I-09 |
| C-C3 | Escolhas ativas | a virada vem de decisão do herói? | F12 | M | skill | I-10 |
| C-C4 | Arco | o que muda no herói | F12 | M | skill | I-13 |
| C-C5 | Especificidade | hábitos, bordões, jeito de falar | F5+F12 | M | personagens | I-11 |
| C-C6 | Âncora de afeto | alguém que o herói ama em perigo | F5 | S | skill | — |
| C-C7 | Quantidade em cena ⚑ | figurantes e multidão; número dito = número mostrado | F10 + contagem | S | ficha de planos | regra de 25/12 |
| C-C8 | Relações | rivalidade, amizade, família | F12 | M | skill | — |

## C-D. Texto falado e linguagem verbal
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-D1 | Narração ou diálogo | % de cada um; vozes diferentes | F4+F5 | S | skill | B 2 |
| C-D2 | Vocabulário e frases | palavras por frase; nível | F5 + contagem | A | skill | C4 V-12 |
| C-D3 | Humor | piadas por minuto; tipo | F5+F12 | M | skill (comédia) | C4 V-05 |
| C-D4 | Repetição e bordão | frase que volta; quantas vezes | F5 + contagem | A | skill | I-38 |
| C-D5 | Subtexto e ironia | o que é dito sem dizer | F12 | M | skill | C4 V-12 |
| C-D6 | Número de palavras | total para a duração | F5 | A | skill | — |

## C-E. Encenação e atuação (movimento dos personagens)
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-E1 | Marcação no espaço (blocking) | onde cada um está e para onde anda | F6+F12 | M | ficha de planos | A 4 |
| C-E2 | Atuação corporal | quanto o corpo se mexe; gestos | F2 (resto) + F6 | S | skill | A 5 |
| C-E3 | Uso das expressões ⚑ | troca de expressão por minuto; quem reage | F6 + contagem | S | skill | A 5 |
| C-E4 | Tempo de reação | intervalo entre o estímulo e a reação | F6 + frames | M | skill | I-12 |
| C-E5 | Peso e mecânica | contato com o chão, peso, impacto | F6 + frames | M | skill | A 22 |
| C-E6 | Movimentos secundários | cabelo, roupa e objetos acompanham | F6 | M | skill | A 23 |
| C-E7 | Tempo da animação | antecipação, pausas, curvas de aceleração | SF (esqueleto por frame) | SF | — | ficha 9 |
| C-E8 | Esqueleto por frame | ombros, cotovelos, mãos, quadril, pés | SF (estimador de pose) | SF | — | ficha 1 |
| C-E9 | Movimento dos objetos | corda, líquido, tecido: trajetória por frame | SF | SF | — | ficha 10 |
| C-E10 | Ações reais | contato, força, nada atravessando | F10 | S | ficha de planos | regra de 25/12 |
| C-E11 | Olhar e eixo | para onde olham; eixo de ação | F6+F12 | M | ficha de planos | A 15 |
| C-E12 | Dança e coreografia | quando há | F6 + F2 | S | skill (comédia) | — |
| C-E13 | Fala animada | boca acompanha a fala? | F6 | M | skill | ficha 2 |

## C-F. Câmera
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-F1 | Escala do plano | detalhe, close, médio, aberto: % de cada | F6 + contagem | S (SF automático) | skill | A 9 |
| C-F2 | Altura e ângulo | de baixo, de cima, na altura | F6 | M | skill | A 10 |
| C-F3 | Lente e campo de visão | distância focal aparente | SF (calibração) | SF | — | ficha 5; A 11 |
| C-F4 | Composição e hierarquia ⚑ | onde está o assunto; o que se vê primeiro | F6+F12 | M | skill | A 7, 8 |
| C-F5 | Profundidade e paralaxe | camadas na frente e atrás | F1 (resíduo) + F6 | S | skill | A 12 |
| C-F6 | Foco ⚑ | o que está em foco e quando muda | F6 + F1 (nitidez) | S | skill | A 13 |
| C-F7 | Movimento: tipo | parada, zoom, pan, giro, órbita | F1+F2 | A | skill | A 14 |
| C-F8 | Movimento: velocidade | zoom e pan por segundo | F1+F2 | A | skill | A 14 |
| C-F9 | Movimento: curva | linear, ease, soco | F2 | A | skill | A 14 |
| C-F10 | Soco no corte | zoom nos primeiros 0,2 s | F2 | A | skill | — |
| C-F11 | Tremor | câmera na mão | F1 (resíduo) | A (frágil) | skill | A 14 |
| C-F12 | Câmera em 3D | trajetória e altura reais no espaço | SF | SF | — | ficha 6 |
| C-F13 | Geografia | dá para entender onde cada um está? | F6+F12 | M | skill | A 15; I-16 |
| C-F14 | % de planos parados | — | F1 | A | skill | C4 V-07 |

## C-G. Montagem, ritmo e dinamismo
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-G1 | Cortes por minuto | (planos − 1) ÷ duração inteira | F1 | A | skill | A 25; C4 V-01 |
| C-G2 | Duração dos planos | mediana, mais curto, mais longo | F1 | A | skill | A 25 |
| C-G3 | Curva de ritmo | cortes por trecho (começo, meio, fim) | F1 por trecho | A | skill | I-18 |
| C-G4 | Transições | seco, desfoque, chicote, fusão, giro | F1 (corte, dif_hist) + F6 | S (frágil: giro com borrão) | skill | A 26 |
| C-G5 | Continuidade | posição, olhar e objetos batem entre planos | F6 | M | skill | A 26 |
| C-G6 | Dinamismo | movimento dentro da imagem (`mexe`) | F1 | A | skill | regra de 26/12 |
| C-G7 | Começo de 3 s | movimento e cortes nos 3 s contra o resto | F7 (`comeco_3s.py`) | A | skill | I-17 |
| C-G8 | Manipulação do tempo | câmera lenta, elipse, congelar | F6+F12 | M | skill | A 24 |
| C-G9 | Montagem paralela e flashback | — | F12 | M | skill | — |
| C-G10 | Cobertura | quantos ângulos por cena | F6 | M | ficha de planos | A 6 |

## C-H. Texto na tela (uso)
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-H1 | Tempo da legenda | palavra por palavra, junto com a fala | F6 + F5 | S | skill | A 29 |
| C-H2 | Texto dentro da cena | placas e faixas que contam algo | F6 | M | skill | A 29 |
| C-H3 | Contadores e relógios | quando aparecem | F6 | M | skill | A 29 |
| C-H4 | Quantidade de texto | — | F1 (área de legenda; frágil) + F6 | S | skill | C4 V-15 |

## C-I. Embalagem e entrega
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| C-I1 | Título | palavras, maiúsculas, emoji, promessa | F11 + contagem | A | `cerebro/postagem.md` | I-39 |
| C-I2 | Capa (thumbnail) | emoção, composição | F12 | M | `cerebro/thumbnail.md` | I-39 |
| C-I3 | Descrição, créditos e tags | — | F11 | A | pacote `postagem.json` | I-36 |
| C-I4 | Promessa cumprida | título e capa batem com os 1os segundos? | F12 | M | — | I-39 |
| C-I5 | Horário e frequência | — | F11 | A | `cerebro/postagem.md` | — |

## C-J. Resultado (valida a identidade; não é identidade)
| # | Item | Medidas | Método | Status | Guardado em |
|---|---|---|---|---|---|
| C-J1 | Visualizações e curtidas | por hora e por dia | F11 | A | `DECISOES.md`, estado |
| C-J2 | Retenção | % médio assistido; curva | F11 (Analytics, 1 a 2 dias depois) | A | estado |
| C-J3 | Assistido x deslizado | — | F11 (Studio) | M (só o usuário vê) | estado |
| C-J4 | Comentários | o que dizem | F11 | S | estado |

---

# IDENTIDADE SONORA (o som)

Separada em 26/12/2026 [usuário: "Terceira identidade"]. Tudo o que se ouve: voz, música, efeitos, ambiente, silêncio e mixagem. Valores gerais do canal: `cerebro/identidade-sonora.md`. Na Bíblia, é o Estudo B (20 elementos e 18 efeitos).

## S-A. Voz e narração
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| S-A1 | Timbre e voz do narrador | qual voz; modelo | escuta | M | `producao/voz.md` | B 3 |
| S-A2 | Interpretação vocal | emoção, ênfase, entonação | F8 + escuta | S | `producao/voz.md` | B 3 |
| S-A3 | Velocidade da fala | **sílabas por segundo** enquanto fala | F5+F7 | A | skill | B 2 |
| S-A4 | Ocupação da fala e pausas | % com voz; pausas maiores que 0,4 s e 1 s | F5 | A | skill | B 12 |
| S-A5 | Diálogos e vozes de personagens | quantas vozes; como diferem | F4 + escuta | S | roteiro | B 2 |

## S-B. Música
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| S-B1 | Música: escolha | qual; com dono ou livre; regras (Numbers só instrumental) | escuta + registro | M | `cerebro/musicas-3d.md` | B 9 |
| S-B2 | Música: onde entra e sai | — | F4 (faixa da música) | A | mapa de som | B 9, 16 |
| S-B3 | Música: volume em relação à voz | dB | F4 | A | `producao/som.md` | B 19 |
| S-B4 | Música: andamento e loop | BPM; ponto do loop | F4 | A | `cerebro/musicas-3d.md` | B 9 |
| S-B5 | Tema recorrente | música ou som que volta | escuta + F4 | M | skill | B 10 |
| S-B6 | Presença da música | rara ou contínua | F4 | A | skill | C4 V-09 |

## S-C. Efeitos sonoros e foley
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| S-C1 | Efeitos sonoros: quantidade | por minuto | F4 (eventos) | A | mapa de som | B 7 |
| S-C2 | Efeitos: tipos | vocabulário de 18 (whoosh, riser, impact, drone...) | escuta | M | `producao/efeitos.json` | B §3 |
| S-C3 | Efeitos presos à imagem | sincronia com a ação | F4 + F1 | S | mapa de som | B 1 |
| S-C4 | Foley | passos, roupa, objetos | escuta | M | mapa de som | B 4 |

## S-D. Ambiente, silêncio e espaço
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| S-D1 | Ambiente | mar, vento, cidade | escuta + F4 | M | mapa de som | B 5 |
| S-D2 | Silêncio | onde e quanto | F4 (volume baixo) | A | skill | B 12 |
| S-D3 | Espaço e perspectiva sonora | estéreo, perto e longe | escuta | M | — | B 13, 14 |
| S-D4 | Reverberação e acústica | sala, caverna, ar livre | escuta | M | — | B 15 |

## S-E. Mixagem e técnica
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| S-E1 | Camadas de som | quantas ao mesmo tempo | F4 | S | mapa de som | B 8 |
| S-E2 | Faixa dinâmica | diferença entre baixo e alto | F4 | A | `producao/som.md` | B 11; C4 V-10 |
| S-E3 | Transições sonoras | como o som passa de cena | escuta + F4 | M | mapa de som | B 16 |
| S-E4 | Equilíbrio de frequências | grave, médio, agudo | SF (espectro) | SF | — | B 17 |
| S-E5 | Volume final | LUFS; pico | F4 | A | `producao/som.md` | B 19, 20 |

## S-F. Assinatura sonora
| # | Item | Medidas | Método | Status | Guardado em | Bíblia |
|---|---|---|---|---|---|---|
| S-F1 | Assinatura sonora | som do canal ou do personagem | escuta | M | identidade | I-38 |

---

# CAMADA DE PRODUÇÃO (protege as identidades; Bíblia C3.5 a C3.10)
| # | Item | Onde | Bíblia |
|---|---|---|---|
| P1 | Documento de referência (bíblia, fichas, guia) | `cerebro/` | I-21 |
| P2 | Versão barata antes da cara (roteiro lido, animatic) | — | I-22 |
| P3 | Testes de aparência e voz (lookdev) | biblioteca | I-23 |
| P4 | Plano de produção (planos, assets, prazos) | `roteiros/*/planos.md`, tarefas | I-24 |
| P5 | Nomes e versões | padrão de arquivo | I-25 |
| P6 | Fonte única de verdade | este catálogo, as bíblias | I-26 |
| P7 | Margem de captura | frames sobrando | I-27 |
| P8 | Teste com público fresco | — | I-29 |
| P9 | Critério de pronto definido antes | lista de conferência | I-31 |
| P10 | Controle técnico | F10, F14 | I-32 |
| P11 | Teste no aparelho real | celular | I-33 |
| P12 | Masters e versões | Drive, `Kromo entregas` | I-34 |
| P13 | Acessibilidade | legenda, contraste, sem flash | I-35 |
| P14 | Direitos e licenças | créditos; Content ID | I-36 |
| P15 | Responsabilidade (classificação) | — | I-37 |
| P16 | Quem decide | o usuário | I-40 |

---

# ONDE GUARDAR E COMO PRESERVAR

| Arquivo | Papel | Regra |
|---|---|---|
| `cerebro/biblia/Biblia_de_Producao_Audiovisual.md` (2.4) | A bíblia mãe, de onde saem os itens | Intacta: nunca se edita |
| `cerebro/catalogo-de-identidade.md` (este) | A lista mestra de itens e métodos | Item novo entra aqui primeiro |
| `cerebro/identidade-visual.md`, `cerebro/identidade-de-conteudo.md` e `cerebro/identidade-sonora.md` | Os valores gerais do canal nas 3 identidades | Mudou? Anotar no `DECISOES.md` |
| Bíblia preenchida e skill de cada formato | Os valores de cada formato | **Ainda não criadas**: só depois da revisão do usuário [usuário, 26/12/2026] |
| `cerebro/biblia/kromo-lore.md` e `kromo-3d.md` | Identidades antigas preenchidas | Guardadas sem mudança |
| `cerebro/identidades.md` | Catálogo com nome e status | Entra no mesmo dia |
| `analises/*` | As medidas de origem | Número só muda com nova medida |
| `DECISOES.md` | Decisões com data e as palavras do usuário | Só acrescenta |
| `docs/metodo-anterior-2026-12-26/` e o ramo `claude/metodo-anterior-2026-12-26` | Volta de emergência dos métodos | Não apagar |

**Para preservar ao longo do tempo:**
1. Cada número cita de onde saiu.
2. O que o usuário aprovou só muda com pedido dele.
3. Um teste por vez, validado pela área C-J.
4. Conferir antes de entregar.
5. Toda sessão nova começa lendo este catálogo.

**Ferramentas que faltam** (status SF):
- estimador de pose (esqueleto por frame: C-E7, C-E8);
- rastreio de objetos (C-E9);
- calibração de lente e câmera em 3D (C-F3, C-F12);
- mapa de profundidade (V-E6);
- grão (V-I4);
- espectro de frequências (S-E4);
- escala do plano automática (C-F1);
- medida de legenda que veja qualquer cor (V-K3).
