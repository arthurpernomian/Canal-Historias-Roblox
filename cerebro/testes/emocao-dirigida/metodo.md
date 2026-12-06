# Emoção Dirigida: o método (em teste)

**Em teste** desde 06/12/2026 [usuário]. Não é o padrão e não substitui o
**Choque do Kromo** (`cerebro/thumbnail.md`). O porquê de cada passo está em
`estudo.md`. O Blocos Vivos continua valendo: o Kromo oficial, pele de gente,
nenhum texto na imagem (o texto entra na edição), nada copiado e nada
assustador de verdade para uma criança de 8 anos.

## Os 6 passos

1. **Escolha a emoção-alvo da capa** e uma de apoio. A curiosidade entra
   sempre, porque é ela que faz clicar.
2. **Ponha a emoção no mapa:** a valência (agradável ou não), a energia
   (calma ou agitada) e o controle (o Kromo manda ou a ameaça manda).
3. **Preencha as 8 alavancas** com a receita da emoção (tabela abaixo).
4. **Confira a coerência:** cada alavanca aponta para a emoção? Alguma
   contradiz as outras? Na capa de duas emoções, cada alavanca tem um papel
   só.
5. **Faça o teste do 1 segundo:** olhe a imagem pequena (168 x 94, o tamanho
   do celular) por 1 segundo e diga a emoção. Se não sair a emoção escolhida,
   ajuste a alavanca mais fraca.
6. **Ponha no teste A/B** contra uma do Choque do Kromo (`teste-ab.md` do
   vídeo) e anote o resultado em `cerebro/identidades.md`.

## As 8 alavancas

| Alavanca | Pergunta |
|---|---|
| 1. Rosto | Que músculos do rosto mostram a emoção? (sobrancelhas, olhos, boca) |
| 2. Corpo | O corpo reage como? (para trás, encolhido, braços para cima) |
| 3. Luz | Clara e por igual, escura com sombras, contraluz ou luz de baixo? |
| 4. Cor | Brilho e saturação primeiro; depois, quente ou fria e o contraste |
| 5. Formas | Curvas (seguro, fofo) ou pontas (perigo)? Em quem fica cada uma? |
| 6. Câmera | De baixo (forte), de cima (fraco), inclinada (tensão) ou reta (calma)? |
| 7. Composição | Tamanho do Kromo contra a ameaça, espaço vazio, diagonais, para onde ele olha |
| 8. Lacuna | O que fica escondido para dar vontade de saber? |

## As receitas das emoções do canal

| Emoção | Rosto e corpo | Luz e cor | Formas e câmera | Composição e lacuna |
|---|---|---|---|---|
| **Medo divertido** | Sobrancelhas para cima e juntas no meio, olhos enormes, boca aberta; corpo encolhido ou jogado para trás | Saturada, mas com uma luz esquisita (verde ou roxa) de um lado; o rosto bem iluminado | O Kromo em curvas; a ameaça com pontas ou só a sombra dela; câmera de cima e levemente inclinada | O Kromo pequeno perto de algo grande; a ameaça meio escondida (sombra, porta, borda da imagem) |
| **Choque** | Boca em "O", mãos no rosto, olhos enormes | Clara e saturada, contraste alto | Câmera bem perto, reta ou pouco inclinada | O objeto do choque na frente dele, mas sem explicar tudo |
| **Mistério e curiosidade** | Olhos apertados ou espiando, meio rosto na sombra | Escura, com contraluz ou um feixe de luz (lanterna, porta) | Linhas que levam o olho a um ponto escondido | O objeto-chave iluminado e meio coberto; o Kromo olha para ele |
| **Vergonha engraçada** | Bochechas vermelhas, olhar para baixo ou para o lado, sorriso torto | Clara, quente, saturada | Formas curvas; câmera reta, na altura dele | Uma plateia ou o motivo da vergonha à vista; a causa exata escondida |
| **Triunfo e alegria** | Sorriso enorme, olhos fechados de alegria, braços para cima | Muito clara, dourada, quente | Câmera de baixo (ele forte), diagonais para cima | O Kromo grande, o prêmio na mão; o preço da vitória escondido |
| **Nojo engraçado** | Língua para fora, nariz franzido, corpo para trás | Saturada, com um verde doente na coisa nojenta | Curvas moles e gosmentas | A coisa nojenta grande, perto da cara dele |
| **Raiva cômica** | Sobrancelhas para baixo no meio, dentes à mostra, veia de desenho | Quente e vermelha, contraste alto | Câmera de baixo, um pouco inclinada | O culpado pequeno no canto, rindo |
| **Fofura e carinho** | Olhos brilhando, sorriso de boca fechada, mãos juntas | Clara, suave, tons pastel quentes | Tudo curvo; câmera na altura dos olhos | Dois personagens perto; o segredo deles escondido |

## O modelo do prompt

Segue a ordem de `cerebro/prompt.md`: a linha de luz e cor primeiro, depois o
que a imagem mostra, depois o bloco de estilo inteiro.

```
Luz e cores: [alavancas 3 e 4].

Thumbnail de YouTube, horizontal 16:9, com cara de cena de cinema. Use a imagem anexada como referência exata do Kromo. [Alavanca 6: a câmera]. [Alavanca 7: onde está cada um, o tamanho e o espaço vazio]. O Kromo, menino de uns 11 anos, [a descrição fixa do Kromo, igual à do prompt-modelo]. [Alavancas 1 e 2: o rosto músculo por músculo e o corpo]. [Alavanca 5: as formas]. [Alavanca 8: o que fica escondido]. Espaço vazio no alto, à direita, para um texto que entra depois. O canto de baixo, à direita, sem nada importante.

Estilo: [o bloco de estilo cinematográfico das thumbnails, inteiro].
```

## Primeiro teste: vídeo 01, "medo divertido + curiosidade" [proposta]

É diferente das 3 da rodada 2 do Choque do Kromo. Ali, a ameaça aparece
inteira. Aqui, só a sombra dela aparece, e a câmera fica de cima.

- **Alavancas:**
  1. Rosto: medo de sobrancelhas para cima.
  2. Corpo: encolhido, de costas para a parede.
  3. Luz: corredor escuro e azul, com uma luz verde de baixo.
  4. Cor: o Kromo saturado e bem iluminado.
  5. Formas: as sombras com pontas; o Kromo em curvas.
  6. Câmera: de cima, inclinada.
  7. Composição: o Kromo menor, à esquerda; as sombras enormes na parede.
  8. Lacuna: não se vê quem faz as sombras.
- **Salve como:** `thumb-ed-1-sombras.png`.
- **Anexe:** `producao/avatar/oficial/folha-4-vistas.png`.

```
Luz e cores: noite no corredor da escola, azul-arroxeado escuro, com uma luz verde-limão forte vindo de baixo, do fim do corredor; o Kromo bem iluminado e com cores vivas, destacado do fundo; sombras coloridas, nunca pretas.

Thumbnail de YouTube, horizontal 16:9, com cara de cena de cinema. Use a imagem anexada como referência exata do Kromo. Câmera alta, olhando de cima para baixo, levemente inclinada, deixando o Kromo pequeno e indefeso. À esquerda, de corpo inteiro, encolhido de costas contra os armários azuis: o Kromo, menino de uns 11 anos, com cabeça de cubo e rosto 2D simples de desenho, no visual do Roblox; pele morena clara; cabelo preto espetado; moletom verde-limão com punhos verde-escuros, bolso canguru e cordões pretos, com o capuz de cabeça de zumbi na cabeça (o olho grande de pálpebra caída, o outro olho coberto por um curativo bege em X, costuras e dentes tortos em volta do rosto); ele é gente, e não zumbi: a pele é morena clara, nunca verde. Expressão exagerada de desenho animado, de medo: as sobrancelhas levantadas bem alto e inclinadas para cima no meio (medo, nunca raiva); os olhos pretos ovais muito maiores que o normal, bem redondos, com um pontinho de brilho; a boca aberta num grito; gotas de suor voando; ele aperta contra o peito uma folha de prova branca, sem linhas e sem contas, com um único "F" vermelho enorme no meio, escrito à mão e com um círculo vermelho em volta; nada mais escrito na folha. Ele olha para a direita, para a parede. Na parede da direita, enormes, subindo até o teto: as sombras compridas e pontudas de várias crianças zumbis, com os braços esticados para a frente, chegando perto dele; quem faz as sombras não aparece na imagem. O Kromo e tudo perto dele têm formas arredondadas; só as sombras têm pontas. Espaço vazio no alto, à direita, para um texto que entra depois. O canto de baixo, à direita, sem nada importante. Contraste alto: a luz verde contra o azul-arroxeado.

Estilo: render 3D cinematográfico de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, materiais com textura e reflexos, luz volumétrica, profundidade de campo, cores vivas e saturadas. Divertido e para crianças, nada assustador de verdade. Formato horizontal 16:9. Nenhum texto além do "F" da prova: sem outras letras, sem números, sem logotipo, sem marca-d'água.
```
