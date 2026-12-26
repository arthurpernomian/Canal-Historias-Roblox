# Ficha de planos com ações reais (26/12/2026)

Para que serve: o plano de cenas de todo vídeo 3D (`roteiros/<pasta>/planos.md`) passa a dizer, em cada plano, **a ação física, o
contato e quantas pessoas aparecem**. Assim o que a narração diz acontece de verdade na tela.

De onde veio:
- a regra do usuário de 25/12/2026, depois do S18: "se ele falou que as pessoas estão segurando a corda, então ele tem que segurar
  a corda [...] é uma vila, coloque pelo menos de 20 a 30 [...] a corda e as pessoas tem que parecer serem puxadas pela corda";
- o achado A10 da revisão externa dos métodos (`docs/recebidos/revisao-metodos-2026-12-25/`): as análises descreviam o estilo,
  mas não cada ação (quem, em qual objeto, com qual contato), e por isso dava para errar sem perceber.

A volta ao jeito anterior: a tabela antiga (`| # | Tempo | Fala | O que aparece | Cenário |`) continua valendo para os vídeos já
feitos. Os arquivos de antes das correções estão em `docs/metodo-anterior-2026-12-26/` e no ramo
`claude/metodo-anterior-2026-12-26`.

## A tabela

| # | Tempo (s) | Função | Narração (as palavras exatas) | Ação física: quem faz o quê, em quê | Contato e força | Pessoas na tela | Câmera | Cenário |
|---|---|---|---|---|---|---|---|---|

- **Tempo (s):** "ini–fim" com ponto ou vírgula (ex.: 66,2–68,0). O `medir_ritmo.py` lê esta coluna.
- **Função** (desde 26/12/2026 [usuário: "Criar os dois"]): o que o plano faz na história. Uma palavra da lista:
  `regra`, `reação`, `detalhe`, `explicação`, `caso`, `pista`, `escada`, `ponto-baixo`, `virada`, `eco`, `respiro`.
  - **Onde cortar:** o plano começa no fim de uma frase da narração, por padrão. Plano que começa no **meio** de uma frase só pode ser
    `detalhe` (a rajada dos detalhes do monstro) ou `reação` (o rosto de quem reage). As referências cortam no fim da frase em 56% das
    vezes no terror, contra 31% se fosse ao acaso (`analises/10-formatos/ritmo-da-montagem.md`).
  - **Duração:** varie. Rajadas curtas (`detalhe`, `reação`, 0,5 a 1,2 s) e respiros longos (`respiro`, `explicação`, até uns 4 s, com a
    câmera andando). Nas referências de terror, 11% dos planos têm menos de 0,8 s e 16% têm mais de 3 s.
  - **Conferir o ritmo antes do render:**
    `python3 -I ferramentas/medir_ritmo.py --fala roteiros/<pasta>/narracao/palavras.json --ficha roteiros/<pasta>/planos.md --formato <formato>`.
    A faixa de cortes do formato é regra (terror: 17 a 26 por minuto [usuário]); o resto é referência e vira aviso.

- **Narração:** copiar as palavras do trecho, não um resumo. Toda palavra de ação (segurar, puxar, correr, pular, cair, abrir,
  amarrar...) e toda palavra de quantidade (todo mundo, a vila inteira, dez, cem...) tem que aparecer na coluna de ação.
- **Ação física:** sujeito + verbo + objeto, como numa ordem para o animador. Exemplo: "o Kromo puxa a corda 3 vezes com as
  duas mãos". Nada de "clima", "sensação" ou "ideia": só o que o boneco faz.
- **Contato e força:**
  - onde encosta: a mão fechada na corda, os pés no chão, o ombro na porta;
  - o que nada pode atravessar;
  - quem é puxado ou empurrado e como se vê a força: corda esticada, corpo inclinado na direção da força, pés arrastando, roupa e
    cabelo indo para trás.
- **Pessoas na tela:** um número.
  - "vila", "todo mundo", "a vila inteira", "multidão": pelo menos 20 a 30 pessoas, com roupas e cabelos variados;
  - "dez": dez;
  - quem é citado pela narração (o ancião, a mãe) aparece.
- **Câmera:** o enquadramento tem que deixar ver a ação e o contato. Se a mão na corda é o que importa, a mão está na imagem.

## Exemplo (o S18, como deveria ter sido)

| # | Tempo (s) | Função | Narração | Ação física | Contato e força | Pessoas | Câmera | Cenário |
|---|---|---|---|---|---|---|---|---|
| P20 | 66,2–68,0 | explicação | "Todo mundo segurou a corda e foi." | a vila inteira anda em fila segurando a corda, com malas | cada um com uma mão fechada na corda e a outra na mala; a corda passa por fora dos corpos | 25 a 30 | aberta, de lado, a fila inteira | vila, manhã |
| P31 | 102,4–103,6 | escada | "E puxei três vezes." | o Kromo dá 3 puxões fortes na corda | as duas mãos fechadas na corda; a cada puxão, o corpo vai para trás e a corda estica | 1 | média, mãos e rosto na imagem | campo |
| P33 | 106,1–107,5 | virada | "Ele amarrou a corda nas pás do moinho." | o ancião dá o nó da corda numa pá do moinho | as mãos dele no nó; a corda sai esticada da pá | 1 | média, o ancião e a pá | moinho, noite |
| P34 | 107,5–113,0 | virada | "E o vento puxou. Primeiro eu. Depois a minha mãe. Depois dez. Depois a vila inteira." | as pás giram e a corda arrasta todo mundo de volta: o Kromo, depois a mãe, depois 10, depois a vila | a corda esticada; os corpos inclinados para a frente, os pés arrastando na grama, todos segurando a corda | 1, 2, 10, 25 a 30 (crescendo) | aberta, acompanhando a corda | campo até a vila |

## Antes de entregar e antes de postar

- **PC:** conferir plano por plano se a coluna de ação está na imagem, no mesmo momento da fala.
- **NUVEM:** rodar `python3 -I ferramentas/conferir_acoes.py VIDEO.mp4 roteiros/<pasta>/narracao/palavras.json PASTA` e olhar
  todas as folhas. Achou ação falsa, número errado ou algo atravessando: **não posta**, manda a lista com os tempos para o PC e
  avisa o usuário (`cerebro/postagem.md`).
