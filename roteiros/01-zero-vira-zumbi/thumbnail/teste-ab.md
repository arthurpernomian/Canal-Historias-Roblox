# Vídeo 01: o teste das thumbnails

Pedido do usuário (05/12/2026): "Vamos fazer os testes A/B com as 6
thumbnails. Minha preferida é a escrito com letras brancas zumbi em cima. [...]
as informações são mais importantes que minha opinião. Vamos analisar o
desempenho das thumbs para poder decidir o padrão do canal" [usuário].

## Como o "Testar e comparar" do YouTube funciona [fonte: ajuda do YouTube]

- Até **3 thumbnails por teste**, num vídeo só. Por isso as 6 vão em
  rodadas.
- O YouTube mostra cada uma para uma parte do público e escolhe pela **parte
  do tempo assistido** (não só pelos cliques). O teste dura até umas 2
  semanas, ou até ter um vencedor.
- Canal novo tem poucas visualizações: o resultado pode sair "sem
  diferença". Mesmo assim, anotamos.
- O resultado só aparece no YouTube Studio: o usuário manda a foto e eu
  anoto aqui. A API não traz esse teste.

## As rodadas [aprovado pelo usuário, 05/12/2026]

1. **Rodada 1, na postagem (o lugar e o texto):** `thumb-3` (noite, ZUMBI
   branco, a preferida do usuário), `thumb-1` (dia, ZUMBI vermelho) e
   `thumb-2` (dia de perto, balão).
2. **Rodada 2, logo depois:** a vencedora, a mesma sem texto e a melhor da
   rodada 2 de prompts (mais expressão), se chegar a tempo.
3. **As thumbnails da Emoção Dirigida entram nos testes** [usuário, 06/12/2026:
   "Gostei. Use nos testes A/B"]: `thumb-ed-1a-sombras-com-referencia.png`
   (gerada com a thumbnail de estilo base anexada) e
   `thumb-ed-1b-sombras-so-prompt.png` (só o prompt). Proposta [minha
   escolha, até o usuário mudar]: a **rodada 1 vira o duelo das identidades**:
   `thumb-3` (Choque do Kromo, a preferida do usuário) contra a `ed-1a` e a
   `ed-1b`, todas com o mesmo tratamento de texto, para o texto não decidir
   sozinho; as rodadas de lugar e de texto vêm depois, com a identidade
   vencedora.
   - [medido no tamanho do celular, 168 x 94] na `thumb-3` o rosto do Kromo
     ocupa quase toda a altura e a emoção se lê na hora; nas duas da Emoção
     Dirigida o rosto é pequeno, e quem conta a história são as sombras. A
     `ed-1b` é mais clara e as sombras têm rosto, por isso se lê melhor que a
     `ed-1a`.
   - **Com texto** (06/12/2026, as duas partes da Emoção Dirigida juntas):
     `emocao-dirigida/thumb-ed-1a-quem`, `-1a-corre`, `-1b-quem` e
     `-1b-corre` [proposta: o usuário escolhe quais entram].
4. O "F" da prova fica [usuário, 05/12/2026: o "0" saía parecendo a letra
   "o"]. A edição só põe o texto e exporta em JPG de menos de 2 MB.

## A rodada 1, escolhida pelo usuário (06/12/2026)

"Quero essas no teste A/B" [usuário], com a foto das 3:

1. `thumb-3-noite-zumbi-branco.jpg` (Choque do Kromo, com "ZUMBI" branco);
2. `emocao-dirigida/thumb-ed-1a-sem-texto.jpg` (Emoção Dirigida, escura, sem texto);
3. `emocao-dirigida/thumb-ed-1b-sem-texto.jpg` (Emoção Dirigida, clara, sem texto).

Ela substitui a rodada 1 planejada acima. As versões com "QUEM?" e "CORRE!"
ficam guardadas para uma rodada depois. No `postagem.json`, em
`thumbnails_teste`. O usuário monta o teste no YouTube Studio ("Testar e
comparar") depois da postagem.

## Resultados

| Rodada | Thumbnails | Vencedora | Parte do tempo assistido | Observação |
|---|---|---|---|---|
| 1 | — | — | — | o vídeo ainda não foi postado ("Não posta ainda") |
