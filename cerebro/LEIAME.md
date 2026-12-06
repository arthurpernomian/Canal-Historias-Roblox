# O cérebro do canal

Tudo o que é preciso para fazer qualquer vídeo do canal no mesmo estilo, seja
qual for a ideia. Pedido do usuário em 03/12/2026: "Crie um cérebro para esse
projeto local, para que a gente recrie esse mesmo estilo fielmente
independente da ideia que eu for te mandar. Não importa se forem temas
extremamente diferentes (curiosidade ou terror), você vai deixar nesse mesmo
estilo". Segue os passos 8 e 9 do tutorial da LABS
(`referencias/tutorial-animacao-labs.md`): uma pasta com as regras, a
biblioteca, os assets e o prompt, e uma biblioteca visual que a IA entende.

## Para o usuário: como pedir um vídeo novo

Mande só a ideia, de qualquer tema:

```
Ideia nova: [A IDEIA]. (Se quiser: tema, duração, o que não pode faltar.)
```

O Claude responde com a **ficha de estilo** e a **base da história** para você
aprovar. Depois vêm o roteiro, os prompts das imagens (você gera no ChatGPT) e
a montagem. O pedido completo, para colar se uma sessão nova não seguir o
caminho sozinha, está em `prompt.md`, parte 1.

Para gerar as imagens no ChatGPT, monte uma vez o projeto do canal lá
(`chatgpt/LEIAME.md`, uns 5 minutos).

## Para o Claude: o caminho de toda ideia nova

Siga a skill `cerebro-do-canal` (`.claude/skills/cerebro-do-canal/SKILL.md`).
Em resumo: leia `regras.md`, `temas.md`, `prompt.md` e a biblioteca; monte a
ficha de estilo e a base da história; só depois da aprovação, o roteiro, a
`imagens.md` e o plano de cena, sempre a partir da biblioteca.

## O mapa

| Arquivo ou pasta | O quê |
|---|---|
| `retencao.md` | Como prender a atenção, gerar curiosidade e segurar até o fim nos vídeos longos (análise dos vídeos do Drive, 05/12/2026), com a conferência de 10 perguntas de todo roteiro |
| `regras.md` | O DNA: o vídeo modelo aprovado (parte 0), o que nunca muda (quem conta, o visual, o movimento, a voz, a história, a embalagem) e a lista de conferir antes de mostrar |
| `modelo/montagem-base.json` | A receita da montagem do vídeo modelo (câmera, cor, legenda, tratamento da voz, música). Todo `montagem.json` começa com `"base"` apontando para ela |
| `modelo/alvos.json` | Os números que todo vídeo precisa ter (cortes, câmera, cores, volume, música, ritmo da voz). Quem confere: `ferramentas/conferir_padrao.py` |
| `temas.md` | O que muda com o tema: os 9 temas (8 e a noite de apoio), a linha de cada um, o terror "de brincadeira", a curiosidade, a ficha de estilo do vídeo e dois exemplos |
| `prompt.md` | O pedido de vídeo novo, como montar um prompt de imagem, os 4 blocos de estilo, os 7 modelos e o que responder quando o ChatGPT erra |
| `biblioteca/` | O que já existe para reaproveitar (`biblioteca/LEIAME.md`) |
| `biblioteca/biblioteca.json` | O índice da biblioteca, com um id que não muda para cada item: temas, personagens, 26 expressões, 10 poses, as peças do montador de personagem, cenários, objetos, materiais, movimentos, câmera, inserções e planos-tipo |
| `biblioteca/biblioteca-visual.html` | A biblioteca visual: tudo isso numa página, com os montadores de prompt, de personagem e de cena. Abre no navegador. Também publicada como página: https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp |
| `biblioteca/pranchas/` | A biblioteca em 8 imagens com o id de cada item escrito embaixo, para a IA olhar (ela não abre a página nem assiste vídeo) |
| `biblioteca/movimento.md` e `estilo.md` | Os números medidos nas referências, a receita da câmera e dos personagens, e o jeito de montar |
| `biblioteca/catalogo/` | O vídeo com cada movimento do motor |
| `assets/kromo/` e `assets/cenarios/` | As peças do Kromo e os cenários, em tamanho leve, para a página e as pranchas |
| `chatgpt/` | O pacote para o projeto do ChatGPT: as instruções, as 4 imagens de referência e os pedidos do que falta gerar |
| `identidades.md` | O catálogo das identidades do canal, com nome e resumo |
| `shorts/identidade.md` | A identidade visual e de conteúdo dos Shorts, separada da dos vídeos longos: mapa da tela em pé, legenda, contador, prompt em pé, os tempos da história e o checklist [proposta, 05/12/2026] |
| `testes/` | Os testes do cérebro com ideias de temas diferentes (sem o cérebro e com ele) |

## A regra de ouro

**O tema muda a luz, as cores, os cenários, os personagens, a música e os
efeitos. O resto não muda.** Num prompt de imagem: a linha do tema no começo,
o que a imagem mostra no meio e o bloco de estilo no fim, inteiro, sem mudar
uma palavra. O que um tema pede a mais (menos medo, sem números) vai na
descrição da cena, nunca dentro do bloco.

## Fonte única: o que se escreve e o que se gera

Cada coisa mora num lugar só; o resto sai dela por script.

| Escreva em | Sai daí, por script |
|---|---|
| `regras.md`, `temas.md`, `prompt.md`, `biblioteca/biblioteca.json`, `chatgpt/pedidos.md` | a biblioteca visual (`ferramentas/biblioteca_visual.py`) e as pranchas (`ferramentas/pranchas.py`) |
| `producao/avatar/oficial/` (as imagens do Kromo) | `assets/kromo/` (`ferramentas/cerebro_assets.py kromo`) |
| a imagem de um cenário novo | `assets/cenarios/` (`ferramentas/cerebro_assets.py cenario`) |
| `ferramentas/movimento.py` e `montar_teste.py` (o motor) | o vídeo do catálogo (`ferramentas/catalogo_movimentos.py`) |

Depois de mudar qualquer fonte:

```
python3 -I ferramentas/cerebro_assets.py kromo          # só se o Kromo mudou
python3 -I ferramentas/pranchas.py
python3 -I ferramentas/biblioteca_visual.py
python3 -I -m pytest -q ferramentas/test_cerebro.py
```

O teste confere se os blocos de estilo estão inteiros em todos os prompts (os
exemplos do cérebro e as `imagens.md` dos vídeos), se a tabela de temas bate
com a biblioteca e se tudo o que a biblioteca cita existe. Para atualizar a
página publicada, gere com `--assets assets` e publique de novo
(`biblioteca/LEIAME.md`).

## O vídeo modelo e a produção em série

Em 03/12/2026, o usuário aprovou o modelo ("Esse modelo de vídeo já está
completo para mim. Vamos começar a criar conteúdo em massa a partir de agora.
Garanta a preservação desse estilo e características ao longo do tempo"). O
vídeo modelo é o primeiro minuto do vídeo 01. Para nenhum vídeo sair
diferente dele:

1. A receita da montagem fica num arquivo só, `modelo/montagem-base.json`;
   o `montagem.json` de cada vídeo começa com `"base"` e não repete os
   números dela.
2. Todo vídeo passa na conferência antes de ir para o usuário:
   `python3 -I ferramentas/conferir_padrao.py VIDEO.mp4`.
3. Mudar a receita ou um alvo é decisão do usuário; depois de mudar, o vídeo
   modelo é montado de novo e conferido.

## As marcas

**[usuário]** decidido pelo usuário; **[medido]** nas referências; **[minha
escolha]**; **[proposta]** espera o usuário; **[validado]** aprovado vendo um
vídeo. O vídeo modelo (escola) está [validado]; os outros temas ainda são
[proposta] até o usuário aprovar um vídeo de cada um. Mudar uma regra é
decisão do usuário (anote em `regras.md` e em `DECISOES.md`).
