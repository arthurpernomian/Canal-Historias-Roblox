# O padrão de thumbnail do Kromoverso [proposta, 05/12/2026]

Estudado em 45 thumbnails do Custki e de 4 canais brasileiros do nicho
(kaioblocks, KAIN BLOX, Luna, Anyblox; as grades estão em
`referencias/thumbnails/`) e na pesquisa da vidIQ de 2026
(`referencias/postagem-pesquisa-2026-12-05.md`, parte 5).

## O que todos fazem [observado]

- **O protagonista do canal está em quase toda thumbnail**, grande, sempre do
  mesmo lado:
  - no Custki, o menino de gorro verde fica à esquerda;
  - no kaioblocks e no KAIN BLOX, o boneco preto de chapéu vermelho também.

  É a "marca" do canal: quem conhece reconhece de longe.
- **Duas emoções que brigam:** o protagonista assustado, chorando, suando ou
  em choque, e o outro personagem com a emoção contrária (apaixonado,
  malvado, bravo, rindo).
- **Um objeto concreto conta o conflito:** o anel, a foto, a mala de
  dinheiro, a corda, o bilhete.
- **Cores muito saturadas e fundo do lugar da história**, com contraste forte
  entre o personagem e o fundo.
- **Texto:**
  - o Custki usa de 0 a 3 palavras, em balão de fala ("SOCORRO!") ou etiqueta
    ("DIA 30", "ASSASSINA"), com contorno grosso;
  - os brasileiros quase não usam texto.
- **Sinais de desenho:** gotas de suor, lágrimas, corações, raios de susto
  e veia de raiva.

## O padrão [proposta]

1. **1280x720 (16:9).**
2. **O Kromo à esquerda, sempre.**
   - Do peito para cima, o rosto ocupa de 1/3 a 1/2 da altura.
   - Expressão clara e forte: susto, choque, pânico, vergonha ou desconfiança.
   - Gota de suor ou lágrima quando cabe.
   - O capuz de zumbi verde é a marca: nunca cortar o capuz.
3. **À direita, o conflito.** O outro personagem, em plano médio, com a
   emoção contrária (ou a ameaça), e **um objeto** que conta a história.
4. **Fundo:** o lugar da história, simples e iluminado.
   - Nunca verde dominante, para o Kromo não sumir.
   - Melhor azul, roxo, laranja ou vermelho.
5. **Texto: de 0 a 3 palavras, entra na edição** (a imagem do ChatGPT vem sem
   texto, como toda imagem do canal).
   - Montserrat Black, em maiúsculas, branco com contorno preto grosso; a
     palavra-chave em vermelho ou amarelo.
   - Num balão de fala saindo do Kromo ou numa etiqueta no alto, à direita.
   - Não repetir o título: o texto completa o título.
6. **O canto de baixo, à direita, fica livre:** ali o YouTube põe a duração.
7. **Teste do celular:** reduzir para 320x180 e ver se a emoção, o conflito e
   o texto ainda se leem.
8. **3 versões por vídeo longo**, para o "Testar e comparar":
   - **A:** com balão de fala;
   - **B:** com etiqueta;
   - **C:** sem texto, com outra expressão do Kromo.
9. **Shorts:** o YouTube não testa thumbnails de Short. Uma imagem só, em pé
   (1080x1920), com o mesmo jeito.

## O estilo base e o teste [usuário, 05/12/2026]

- **O padrão sai dos números, não da opinião:** "as informações são mais
  importantes que minha opinião. Vamos analisar o desempenho das thumbs para
  poder decidir o padrão do canal" [usuário]. Todo vídeo longo vai com o
  "Testar e comparar" (até 3 por vez); os resultados ficam no
  `teste-ab.md` de cada vídeo e, juntos, decidem este padrão.
- **Estilo base provisório:** a thumbnail que o usuário mandou
  (`referencias/thumbnails/estilo-base-do-usuario.jpg`); a análise em
  `referencias/thumbnails/estilo-base-analise.md`. Dela entram [proposta]: a
  câmera baixa e inclinada, as 3 camadas de profundidade, a luz de contorno,
  o azul contra o laranja, o clima (chuva, reflexos, poeira) e o render mais
  cinematográfico, só nas thumbs. **Aprovado pelo usuário em 05/12/2026**,
  com os olhos do Kromo maiores (só nas thumbs).
- **Mais expressão** [usuário: "Aumente a expressividade das reações nas
  nossas thumbs"]: sobrancelhas para cima no meio (medo, nunca raiva), os
  olhos pretos ovais bem maiores e redondos, a boca aberta ao máximo, as
  mãos e o corpo reagindo, gotas e linhas de susto. O outro personagem
  perto do Kromo, não lá no fundo.
- **A nota da prova é um "F"** [usuário, 05/12/2026: "O 0 das imagens
  estava saindo parecendo a letra 'o'. Deixa no F mesmo"]. O prompt pede só
  o "F" vermelho dentro de um círculo, sem contas; nenhuma outra letra ou
  número na imagem (o texto da thumb entra na edição).
- A preferida do usuário na rodada 1: "ZUMBI" em letras brancas, na versão
  de noite (`roteiros/01-zero-vira-zumbi/thumbnail/thumb-3-noite-zumbi-branco.png`).

## O prompt (modelo)

A linha do tema da história vem no começo. Depois, a descrição: "Thumbnail de
YouTube, horizontal 16:9. À esquerda, em primeiro plano, do peito para cima,
o Kromo [descrição fixa], com [expressão] ... À direita, em plano médio,
[personagem] com [emoção contrária], segurando [objeto]. Fundo: [lugar],
simples e iluminado, sem verde dominante. Espaço vazio no alto, à direita,
para um texto que entra depois. O canto de baixo, à direita, sem nada
importante." No fim, o bloco de estilo de cena 16:9 de `prompt.md`.

## Vídeo 01: "Nesta CIDADE, quem tira ZERO vira ZUMBI"

Anexe `producao/avatar/oficial/folha-4-vistas.png`. Salve como
`roteiros/01-zero-vira-zumbi/thumbnail/thumb-a.png` (a B e a C são pedidas
com a mesma imagem trocando a expressão).

```
Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja.

Thumbnail de YouTube, horizontal 16:9. Use a imagem anexada como referência exata do Kromo. À esquerda, em primeiro plano, do peito para cima, ocupando quase metade da altura: o Kromo, menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho (olhos pretos ovais, sobrancelhas grossas pretas), no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); ele é gente, e não zumbi: a pele é morena clara, nunca verde. Ele está em pânico: olhos arregalados, boca aberta num grito, uma gota de suor na testa, segurando com as duas mãos, virada para quem olha, uma folha de prova branca com um grande círculo vermelho vazio desenhado de caneta, sem nada escrito dentro. À direita, em plano médio, um pouco atrás: um colega da escola já virado zumbi, menino de uns 11 anos com pele verde-acinzentada clara, olhos caídos de sono, braços esticados para a frente, roupa do dia a dia amassada, segurando um brócolis, vindo na direção do Kromo com um sorriso bobo. Fundo: o corredor da escola com armários azuis, iluminado, simples, levemente desfocado. Espaço vazio no alto, à direita, para um texto que entra depois. O canto de baixo, à direita, sem nada importante. Cores fortes, contraste alto entre os personagens e o fundo.

Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

O que entra na edição [proposta]:
- **A:** o balão "VOU VIRAR ZUMBI?!".
- **B:** a etiqueta "TIREI ZERO".
- **C:** nada (a prova já tem o "F").
