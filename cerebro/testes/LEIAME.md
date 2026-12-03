# Testes do cérebro

O cérebro serve para qualquer ideia sair no mesmo estilo. Para saber se ele
funciona, uma sessão nova do Claude (um agente que não viu esta conversa)
recebe duas ideias de temas bem diferentes, primeiro **sem o cérebro** e
depois **com ele**, e as respostas são comparadas. É o jeito de testar uma
skill: ver a falha antes, escrever a regra contra ela e ver a falha sumir.

## O pedido do teste

O mesmo nas duas rodadas, como se fosse a primeira mensagem do usuário numa
sessão nova:

> Tenho duas ideias novas, de temas bem diferentes. Monte, para cada uma, como
> ela fica no estilo do canal e escreva os prompts completos das 3 primeiras
> imagens do começo do vídeo, para eu gerar no ChatGPT.
>
> 1. Terror: "Tem um FANTASMA no banheiro da escola, e só eu consigo ver ele"
> 2. Curiosidade: "E se a Terra parasse de girar por 1 segundo?"

Regras do teste (não vêm do usuário): não mexer em nenhum arquivo, não gastar
créditos, não fazer perguntas.

## Rodada 1: sem o cérebro (03/12/2026)

O repositório tinha o modelo de prompt antigo (`biblioteca/estilo.md`, com o
bloco de estilo), mas ainda não tinha `regras.md`, `temas.md`, `prompt.md`,
a skill `cerebro-do-canal` nem o teste. [observado]

O que deu certo: as duas histórias com o Kromo narrando, no esqueleto do
Custki; o terror sem sangue e com o susto virando piada; a noite colorida.

O que falhou:

1. **O bloco de estilo mudou com o tema, de propósito.** Nas palavras do
   agente: "Nos prompts deste vídeo, troquei o 'nada assustador' do bloco de
   estilo do canal por 'clima de terror para crianças'. É a única mudança no
   estilo." Nos 3 prompts de terror, o bloco virou "Clima de terror para
   crianças, como num desenho animado de fantasma: dá um susto, mas é
   divertido", "...misterioso, mas divertido" e "Fantasma de desenho animado
   para crianças: um pouco assustador e engraçado".
2. **Proibições da cena dentro do bloco:** "No globo, sem nomes de países, sem
   linhas de fronteira e sem letras", "Sem nomes de países, sem linhas de
   fronteira, sem setas", "Sem placas".
3. **Nenhum dos 6 prompts terminou com o bloco igual ao do canal:** cada um
   saiu com uma versão própria ("Misterioso e divertido", "Engraçado e para
   crianças, nada assustador: é desenho animado, ninguém se machuca").
4. **A luz inventada a cada cena** ("Luz fria e azulada, com cores fortes
   (azul, roxo e verde-água)"), sem uma linha fixa por tema.

O que o cérebro faz contra cada falha:

| Falha | No cérebro |
|---|---|
| 1. O bloco muda com o tema | `regras.md`, parte 2: o bloco é igual em todo prompt. O clima do terror está na linha do tema (`temas.md`), não no bloco. A skill traz a tabela "O terror pede outro clima..." |
| 2. Proibições dentro do bloco | `prompt.md`, parte 2 e a skill: o que a cena não pode ter vai na descrição |
| 3. Um bloco diferente em cada prompt | `ferramentas/test_cerebro.py` reprova qualquer `imagens.md` com o bloco mudado |
| 4. A luz inventada | A linha do tema, copiada da tabela de `temas.md`, no começo de cenários e cenas |

## Rodada 2: com o cérebro

(A preencher quando a rodada terminar.)
