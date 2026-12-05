# O cérebro do canal no ChatGPT

O usuário gera as imagens no ChatGPT (decisão de 03/12/2026). Este pacote leva
para lá o estilo do canal: as regras que nunca mudam, o Kromo e as imagens de
referência. Assim, toda imagem sai no mesmo estilo, seja qual for o tema.
[proposta]

## Montar uma vez (uns 5 minutos)

1. No ChatGPT, no menu do lado esquerdo, crie um **projeto** novo
   ("Novo projeto"). Nome sugerido: "Kromo: imagens do canal".
2. Nas **instruções do projeto**, cole o texto inteiro de
   `cerebro/chatgpt/instrucoes.txt`.
3. Nos **arquivos do projeto**, suba as 4 imagens de
   `cerebro/chatgpt/referencias/`:
   - `01-kromo-folha-4-vistas.jpg`: o Kromo de frente, de três quartos, de
     perfil e de costas;
   - `02-kromo-expressoes.jpg`: as 12 expressões oficiais;
   - `03-kromo-poses.jpg`: as 10 poses oficiais;
   - `04-cenarios-e-figurantes.jpg`: o jeito dos lugares e das pessoas do
     fundo (a escola, a rua, o corredor, a saída da escola e a merendeira).

Se a sua conta não tiver projetos, crie um GPT próprio ("Explorar GPTs" →
"Criar"): cole o mesmo texto nas instruções, suba as 3 imagens como
conhecimento e deixe a geração de imagens ligada.

## Usar em toda imagem

1. Abra uma conversa nova **dentro do projeto** para cada vídeo e gere nela
   todas as imagens dele, na ordem do `imagens.md`: os lugares e os
   personagens saem mais parecidos de uma imagem para a outra. Os pedidos do
   Kromo (`pedidos.md`) vão cada um na sua conversa. Se um personagem começar
   a mudar, abra outra conversa, com a referência anexada.
2. Cole o prompt que o Claude mandar (ou copie da biblioteca visual,
   `cerebro/biblioteca/biblioteca-visual.html`).
3. Quando o prompt pedir, **anexe a imagem de referência na conversa**. Os
   arquivos do projeto ajudam, mas o personagem só sai igual com a referência
   anexada no pedido.
4. Baixe em PNG, no maior tamanho que der, e mande no chat do Claude com o
   nome que o prompt indicar.

Se algo sair errado, a tabela "Quando o ChatGPT erra" de `cerebro/prompt.md`
diz o que responder. Se um lugar ou uma pessoa sair fora do estilo (céu cinzento,
rosto realista), anexe a `04-cenarios-e-figurantes.jpg` e peça: "Refaça no estilo
da imagem anexada, com o que o pedido descreve".

## A imagem 04

Pedido do usuário em 03/12/2026: "Mande um arquivo com imagens feitas que
você já tem de cenários e outros personagens. O objetivo é ele não mandar
resultados que fiquem fora do desejado". A `04` junta as 5 imagens dos
testes, feitas no OpenArt, que estão no estilo, com as cores reforçadas até a
saturação do canal (0,42; elas tinham de 0,33 a 0,38). Ficaram de fora as que
têm texto (a faixa da festa, o boletim, a prova), as de céu cinzento e cores
apagadas (a quadra, a multidão, o zumbi do refeitório), a Duda (rosto de
filme de animação), a diretora (sem o coque alto da história), o zumbi
verde-vivo do teste de 20 s (a pele da história é verde-acinzentada), a sala
escura e o meteoro. Quem monta: `ferramentas/referencia_cenarios.py`.

## O que pedir primeiro

A lista, com os prompts prontos, está em `cerebro/chatgpt/pedidos.md`.

## Quando atualizar este pacote

- O usuário aprovou lugares ou personagens novos, gerados no ChatGPT: troque
  as imagens da `04` por eles (listas `EM_CIMA` e `EMBAIXO` de
  `ferramentas/referencia_cenarios.py`), rode o script e suba a `04` de novo.
- O Kromo ganhou imagens oficiais novas (zumbi, expressões novas): refaça as
  referências (`cerebro/biblioteca/LEIAME.md`, "Quando atualizar") e suba de
  novo no projeto.
- Mudou uma regra do estilo (`cerebro/regras.md`): mude o `instrucoes.txt` e
  cole de novo nas instruções do projeto.

## As 50 referências visuais (05/12/2026)

Pedido do usuário: "crie um arquivo com as 50 referências visuais mais
importantes do canal... para ele usar como base de referência visual na
criação das novas imagens". O arquivo é
`cerebro/chatgpt/referencias-visuais-do-canal.pdf` (51 páginas): na primeira,
as regras do estilo e do Kromo (tiradas do `instrucoes.txt`); depois, uma
imagem aprovada por página, com o que copiar dela, as cores principais
medidas e a saturação. São 10 do Kromo, 10 de outras pessoas, 12 cenários, 13
cenas e 5 objetos, todas do vídeo 01 e do avatar oficial. Fixe o PDF na
conversa (ou nos arquivos do projeto) do ChatGPT; a referência do personagem
continua anexada em cada pedido que mandar anexar.

Para trocar uma imagem ou uma nota: edite
`cerebro/chatgpt/referencias-visuais.json` e rode
`python3 -I ferramentas/referencias_visuais.py`.
