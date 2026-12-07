# O prompt

Duas partes: o pedido que começa um vídeo novo (para o Claude) e os modelos
de prompt de imagem (para o ChatGPT). Os blocos e modelos desta página são a
fonte única: a biblioteca visual lê daqui, e o teste
`ferramentas/test_cerebro.py` confere se os exemplos seguem iguais.

## 1. O pedido de vídeo novo

O usuário só precisa mandar a ideia:

```
Ideia nova: [A IDEIA]. (Se quiser: tema, duração, o que não pode faltar.)
```

Se for uma sessão nova e o Claude não seguir o caminho abaixo sozinho, o
pedido completo é este (o "prompt mestre"):

```
Ideia nova: [A IDEIA]. Siga o cérebro do canal (cerebro/LEIAME.md): monte a ficha de estilo e a base da história para eu aprovar. Depois do meu ok: roteiro, cena por cena, os prompts das imagens para eu gerar no ChatGPT e o plano de cena, sempre a partir da biblioteca e no mesmo estilo de sempre.
```

O caminho, na ordem do tutorial ("biblioteca → roteiro → cena por cena →
storytelling"):

1. **Leia o cérebro:** `regras.md`, `temas.md`, esta página e a biblioteca
   (`cerebro/biblioteca/LEIAME.md`).
2. **Ficha de estilo e base da história:** a ficha (`temas.md`, parte 6) vai no
   começo da `roteiros/NN-nome/historia.md`, seguida da base (premissa,
   pergunta, personagens, blocos; o modelo é a `historia.md` do vídeo 01).
   **O usuário aprova antes de seguir.**
3. **Roteiro:** a narração em partes, como no `plano.md` do vídeo 01. O
   usuário vê a parte 1 antes das outras.
4. **Cena por cena:** a `imagens.md` do vídeo, com um prompt por imagem, feito
   com os modelos abaixo. O que já está na biblioteca (peças do Kromo,
   cenários, objetos) não se gera de novo.
5. **Plano de cena:** o `montagem.json`, com os planos-tipo da biblioteca
   (`biblioteca.json`, parte `planos_tipo`) e a receita de
   `cerebro/biblioteca/movimento.md`.
6. **Teste (B'):** monte, meça e compare (skill `recriar-animacao`).
7. **Validação:** o que o usuário aprova vira [validado] e entra na
   biblioteca, para o próximo vídeo pegar pronto.

## 2. Como montar um prompt de imagem

Um prompt tem três partes, nesta ordem:

1. **A linha do tema** (`temas.md`, parte 2), igual, sem mudar uma palavra. Só
   em cenários e cenas completas. Folhas de personagem e objetos recortados
   não levam a linha do tema: a luz fica neutra, para o recorte servir em
   qualquer cena.
2. **O que a imagem mostra**, com um dos modelos da parte 4. Personagem
   sempre com a descrição fixa dele (a mesma em todos os prompts do vídeo).
3. **O bloco de estilo** do tipo de imagem (parte 3), inteiro, sem mudar uma
   palavra.

Sempre em português. Nunca o nome de outro canal, de marca, de jogo de
verdade ou de personagem famoso; nunca "no estilo de...". Nenhum texto na
imagem: o que é letra ou número entra na edição.

**Ângulos variados** [proposta, 03/12/2026, a pedido do usuário]: o
`[ÂNGULO]` das cenas e dos objetos muda de uma imagem para a outra, dentro de
um bloco. Os que servem: "de longe, mostrando o lugar inteiro"; "na altura dos
olhos"; "de baixo para cima" (quem manda, o monstro, o prédio enorme); "de
cima para baixo" (quem está encrencado, a multidão, a cidade); "por cima do
ombro de [PERSONAGEM]"; "bem de perto" (o objeto, a mão, o rosto); "em
primeira pessoa" (o que o personagem vê). Nunca duas imagens seguidas no
mesmo ângulo. Os cenários vazios ficam na altura dos olhos, porque os
personagens recortados são desenhados de frente.

## 3. Os blocos de estilo (iguais em todo vídeo, de qualquer tema)

**Cena completa** (com personagens desenhados dentro):

<!-- bloco: estilo-cena -->
```
Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato horizontal 16:9. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Cenário vazio** (o personagem entra recortado por cima):

<!-- bloco: estilo-cenario -->
```
Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

**Folha de personagem** (fundo transparente):

<!-- bloco: estilo-folha -->
```
Estilo: render 3D de jogo de blocos, no visual do Roblox: superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Engraçado e para crianças, nada assustador. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

**Objeto recortado** (fundo transparente):

<!-- bloco: estilo-objeto -->
```
Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Sem texto, sem letras, sem números, sem logotipo, sem marca-d'água.
```

**Shorts: cena completa e cenário vazio em pé.** Cada Short tem as próprias imagens, feitas em pé
[usuário, 04/12/2026: "Cada shorts vai precisa das próprias imagens"]. Os blocos são os de cima, palavra por
palavra, só com "Formato vertical 9:16" no lugar de "Formato horizontal 16:9" [minha escolha]. Folhas e
objetos (fundo transparente) usam os mesmos blocos do vídeo longo. O ChatGPT entrega 1024 x 1536 (2:3); a
montagem corta só as beiradas para chegar a 9:16.

<!-- bloco: estilo-cena-short -->
```
Estilo: render 3D de jogo de blocos, no visual do Roblox: personagens com cabeça e corpo de blocos e rosto 2D simples de desenho, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Divertido e para crianças, nada assustador. Formato vertical 9:16. Sem texto, sem letras, sem logotipo, sem marca-d'água.
```

<!-- bloco: estilo-cenario-short -->
```
Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato vertical 9:16. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

## 4. Os modelos

O que está entre colchetes é para preencher. `[LINHA DO TEMA]` é a linha do
tema e `[ESTILO]` é o bloco indicado no título do modelo. Na biblioteca
visual, cada colchete vira um campo, e o prompt sai pronto para copiar.

### Cenário vazio (estilo: cenário)

<!-- modelo: cenario-vazio; estilo: estilo-cenario -->
```
[LINHA DO TEMA]

[LUGAR], visto na altura dos olhos de uma criança, [DETALHES DO LUGAR]. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

[ESTILO]
```

### Folha de personagem (estilo: folha)

<!-- modelo: folha-personagem; estilo: estilo-folha -->
```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: [DESCRIÇÃO FIXA DO PERSONAGEM].

1. Em cima, à esquerda: [POSE E EXPRESSÃO 1].
2. Em cima, à direita: [POSE E EXPRESSÃO 2].
3. Embaixo, à esquerda: [POSE E EXPRESSÃO 3].
4. Embaixo, à direita: [POSE E EXPRESSÃO 4].

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

[ESTILO]
```

A descrição fixa segue este jeito: "[idade], com cabeça e corpo de blocos e
rosto 2D simples de desenho, no visual do Roblox; [cabelo], [rosto], [roupa],
[sapatos]". O montador de personagem da biblioteca visual monta a descrição
a partir das peças escolhidas.

Para quem aparece em muitos planos, as poses da folha são de ação (andando,
correndo, apontando, pulando, de braços cruzados), para a montagem ter o que
mexer. [proposta, 03/12/2026: o usuário pediu mais ação e mais movimentação]

### Folha de expressões (estilo: folha)

Para todo personagem que volta em muitos planos: as expressões são trocadas na
montagem, na palavra-chave, como as do Kromo. Anexe a imagem em que o
personagem já apareceu, para ele sair igual. [proposta, 03/12/2026: o usuário
pediu qualidade nas expressões faciais]

<!-- modelo: folha-expressoes; estilo: estilo-folha -->
```
Folha de expressões com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, da cintura para cima, de frente, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: [DESCRIÇÃO FIXA DO PERSONAGEM]. Se houver uma imagem anexada, ele é exatamente o personagem dela.

Muda só o rosto 2D (olhos, sobrancelhas e boca) e o gesto das mãos; o cabelo, a roupa e as cores continuam iguais. Expressões bem exageradas, fáceis de entender de longe:
1. Em cima, à esquerda: [EXPRESSÃO 1].
2. Em cima, à direita: [EXPRESSÃO 2].
3. Embaixo, à esquerda: [EXPRESSÃO 3].
4. Embaixo, à direita: [EXPRESSÃO 4].

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

[ESTILO]
```

### Folha de transformação (estilo: folha)

Para quem vira outra coisa no meio do plano (gente virando zumbi, fantasma,
bicho). Os desenhos 1 a 3 ficam na mesma pose e no mesmo ângulo, para a fusão
da montagem (`"trocas"` com `"funde"`) ficar suave. O exemplo é a folha da
aluna, no `imagens.md` do vídeo 01.

<!-- modelo: folha-transformacao; estilo: estilo-folha -->
```
Folha de personagem com 4 desenhos do mesmo personagem, numa grade de 2 por 2, cada desenho inteiro dentro do seu quarto da imagem, de corpo inteiro, da cabeça aos pés, com bastante espaço vazio em volta. Fundo transparente (PNG), sem chão, sem sombra, sem moldura e sem cenário.

O personagem: [DESCRIÇÃO FIXA DO PERSONAGEM].

1. Em cima, à esquerda: [POSE E EXPRESSÃO], antes da transformação.
2. Em cima, à direita: a mesma pose e o mesmo ângulo, no meio da transformação em [TRANSFORMAÇÃO]: [O QUE JÁ MUDOU].
3. Embaixo, à esquerda: a mesma pose e o mesmo ângulo, já transformado: [COMO FICA]. A roupa e o cabelo continuam iguais.
4. Embaixo, à direita: o personagem já transformado, [OUTRA POSE].

Os 4 desenhos do mesmo tamanho, com a mesma luz e as mesmas cores.

[ESTILO]
```

### Objeto recortado (estilo: objeto)

<!-- modelo: objeto; estilo: estilo-objeto -->
```
[OBJETO], sozinho, visto [ÂNGULO], inteiro dentro da imagem, com margem em volta. [DETALHES]. Fundo transparente (PNG), sem chão, sem sombra e sem cenário.

[ESTILO]
```

### Cena completa (estilo: cena)

Só quando ninguém precisa se mexer: multidão, plano de lugar, uma cena vista
em primeira pessoa.

<!-- modelo: cena-completa; estilo: estilo-cena -->
```
[LINHA DO TEMA]

[O QUE A CENA MOSTRA E ONDE], visto [ÂNGULO]. [QUEM ESTÁ NA CENA, COM A DESCRIÇÃO FIXA DE CADA UM]. [DETALHES DO MOMENTO].

[ESTILO]
```

### Expressões do Kromo (anexe a folha de 4 vistas)

<!-- modelo: kromo-expressoes; estilo: nenhum -->
```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

Faça 4 expressões do mesmo personagem numa grade 2x2, cada uma da cintura para cima, de frente, com espaço entre elas e fundo transparente. Muda só o rosto 2D (olhos, sobrancelhas e boca); o capuz, as cores e a roupa continuam iguais. Expressões: [EXPRESSÃO 1]; [EXPRESSÃO 2]; [EXPRESSÃO 3]; [EXPRESSÃO 4]. Sem texto, sem logotipo, sem marca-d'água.
```

### Pose do Kromo (anexe a folha de 4 vistas)

<!-- modelo: kromo-pose; estilo: nenhum -->
```
Use a imagem anexada como referência exata do personagem: mesmo rosto, mesmo capuz de zumbi com o curativo em X, mesmas cores e mesmo estilo.

O mesmo personagem de corpo inteiro, [POSE]. Fundo transparente, formato quadrado, o corpo inteiro dentro da imagem com uma pequena margem. Não mude nada no personagem. Sem texto, sem logotipo, sem marca-d'água.
```

## 5. Quando o ChatGPT erra

| Aconteceu | Responda no ChatGPT |
|---|---|
| O personagem mudou | "Mantenha exatamente o personagem da imagem de referência. Mude só a pose (ou a expressão)." Se continuar, conversa nova, com a referência anexada |
| Saiu texto, letra ou logotipo | "Refaça igual, sem nenhum texto" |
| O fundo veio branco | "Refaça igual, com o fundo transparente" |
| Recusou por causa da palavra "Roblox" | Troque "no visual do Roblox" por "no visual de um jogo de blocos" |
| Ficou escuro ou apagado demais | "Refaça com cores mais vivas e saturadas, mantendo a luz do tema" |
| As pessoas vieram com a pele amarela (o amarelo do Roblox clássico) | "Refaça igual, mudando só a pele das pessoas: tons de pele de gente de verdade, do bege-rosado ao marrom-escuro, variados, e nenhuma pele amarela" |
| No terror, ficou assustador demais | "Refaça mais fofo e engraçado, como num desenho para crianças" |
| Nas folhas de transformação, a pose mudou | "Deixe os desenhos 2 e 3 exatamente na pose do 1, mudando só [o que transforma]" |

Antes de mandar um prompt ao usuário, confira a lista da parte 7 de
`regras.md`.

## Cabelo das personagens [usuário, 06/12/2026]

Em toda menina ou mulher nova, escreva o cabelo com aspecto liso ("cabelo liso...", "rabo de cavalo liso", "tranças lisas") e nunca cacheado, crespo, armado ou volumoso. Nos meninos, prefira liso também. Detalhes em `cerebro/regras.md`.

## Folhas dos Shorts [usuário, 07/12/2026]

Nos Shorts, no máximo 2 desenhos por folha (comece o prompt por "Folha de personagem com 2 desenhos do mesmo personagem, lado a lado, cada desenho inteiro dentro da sua metade da imagem..."); o total de desenhos continua o mesmo, em mais folhas. Detalhes em `cerebro/shorts/identidade.md`.
