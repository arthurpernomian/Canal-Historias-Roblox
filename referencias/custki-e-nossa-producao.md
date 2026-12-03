# Como o Custki faz os vídeos, e o que isso muda para nós

Data: 03/12/2026. Perguntas do usuário: "Os vídeos do custki são gerados nesse
mesmo processo ou são feitos por código?" e "Analisando os vídeos que você tem
disponível. O que os vídeos deles indicam de diferença em relação a nossa
produção? O que tem de semelhante? O que dá para melhorarmos?"

Base:

- os 2 vídeos do Custki da pasta do Drive: "Cidade" (28 min) e "Casar"
  (30 min), já medidos quadro a quadro em `analises/01-...` e `analises/03-...`;
- o primeiro minuto do vídeo 01, como está hoje (`producao/testes/2026-12-03-primeiro-minuto/`).

Os outros 3 vídeos de referência só entram onde ajudam. Dos vídeos dele,
tiramos só números e jeitos de fazer; nada é copiado.

Marcas: [observado], [medido], [deduzido], [chute], [proposta].

## 1. Como o Custki faz

**As imagens dele não são de IA nem feitas por código: são feitas dentro do
próprio Roblox, em 3D.** [deduzido, com as provas abaixo]

O mais provável é o Roblox Studio, o editor de jogos do Roblox [deduzido]. Ele:

- monta os cenários com blocos;
- usa avatares de verdade e faz as poses;
- põe a câmera onde quer e grava.

Pode ser também o Blender com avatares do Roblox, mas a luz e os materiais
parecem os do Roblox [chute]. Depois, num editor de vídeo comum, entram a
legenda, o soco no corte, a música e os efeitos [deduzido].

Provas [observado nos quadros]:

- **Os personagens são avatares do Roblox.**
  - Os rostos são os adesivos clássicos do jogo: o "Oo" de espanto, o sorriso,
    o rosto com leite saindo do nariz ("Cidade", 9:48).
  - As roupas e os cabelos são do catálogo do jogo.
  - O mesmo personagem sai idêntico em todos os planos, de qualquer lado.
- **O mesmo lugar aparece de muitos ângulos, com tudo no lugar.** Nos primeiros
  26 s do "Cidade", a delegacia aparece em 13 planos, de uns 8 ângulos: de
  longe, a placa de perto, por trás da câmera de foto, a sirene e o narrador.
  É sempre a mesma cadeira, a mesma câmera no tripé e a mesma parede listrada.
- **Há movimento 3D de verdade.**
  - A câmera gira em volta de dois personagens, e o fundo se desloca atrás deles
    ("Cidade", 13:26).
  - Um personagem deitado chuta o ar (26:07).
  - Um cachorro de blocos corre pela rua e se afasta (4:28).
  - A sala enche de balões caindo (19:24).
  - Um gato atravessa a praça, e a câmera acompanha, passando por trás de uma
    pilastra ("Casar", 14:12).
- **As multidões têm pouca gente.** "O refeitório inteiro" são 3 ou 4
  personagens, e o público repara nos comentários. Em 3D, cada avatar é posto
  à mão; com IA, a multidão sairia de graça.
- **O título diz "Animação de Roblox".**

O que dá para deduzir das medidas [deduzido]:

- Na metade dos planos, só a câmera anda, num zoom chapado, sem o fundo se
  deslocar. Esses planos devem ser uma imagem parada do Roblox, com o soco e a
  deriva feitos no editor de vídeo.
- O soco é igual em 98% dos cortes do "Cidade", como um efeito pronto do
  editor. No "Casar", feito 3 semanas depois, ele está em só 11%.

Não dá para saber só pelo vídeo:

- o programa de edição;
- quanto tempo leva cada vídeo;
- quantas pessoas trabalham nele.

O canal publica uns 6 vídeos longos por semana (`referencias/analise-canais.md`),
o que sugere uma equipe, ou cenários reaproveitados de um vídeo para o outro
[chute].

Os outros canais, para comparar [observado]:

- **MSA:** desenho 2D animado de verdade; os personagens se mexem em mais da
  metade dos planos.
- **Tenkai:** arte de anime feita por IA, segundo os comentários
  (`referencias/analise-canais.md`).

O nosso jeito de fazer (imagens de IA e a montagem por código) é o do Tenkai,
com o estilo do Custki [deduzido].

## 2. O que é parecido

A edição é quase igual; isso já era o que a receita do cérebro buscava
[medido, com a mesma ferramenta nos dois]:

| | Custki "Cidade" | Custki "Casar" | Nosso primeiro minuto |
|---|---|---|---|
| Cortes por minuto | 25,5 | 34,0 | 26 |
| Plano mediano | 2,1 s | 1,7 s | 2,4 s |
| Soco no corte | 3,0% (em 98% dos cortes) | 0,3% (em 11%) | 2,9% (em todos) |
| A câmera aproxima, por segundo | 2,2% | 1,6% | 1,9% |
| A câmera anda para o lado, por segundo | 0,6% | 0,6% | 0,60% |
| Personagens parados (só a câmera anda) | 51% | 58% | 56% |
| Pequenos movimentos | 21% | 16% | 19% |
| Saturação das cores | 0,43 | 0,50 | 0,47 |
| Brilho | 0,64 | 0,52 | 0,62 |
| Música abaixo da voz | 16 dB | — | 16,1 dB |
| Volume final | −14,2 LUFS | — | −14,0 LUFS |
| Formato | 1920 × 1080, 30 quadros por segundo | igual | igual |

No nosso minuto, o detector de cortes conta 35 planos, porque o clarão do
relâmpago e os títulos que aparecem parecem cortes para ele. Os cortes de
verdade são 27, e são eles que estão na tabela.

Também se repete [observado]:

- o narrador é o protagonista e fala com quem assiste;
- uma imagem que mostra o que a frase diz;
- cortes secos, com a câmera sempre andando;
- a legenda de uma palavra por vez, branca com contorno preto, com as
  palavras-chave em vermelho;
- a música o tempo todo por baixo, sem bateria;
- efeitos sonoros do que a narração diz;
- inserções gráficas: ele tem TV com a tarja "URGENTE", câmera de segurança e
  celular com mensagens; nós temos o telão, o carimbo, o título e a nota da
  prova;
- um mundo de blocos colorido, com céu azul e luz suave.

## 3. O que é diferente

1. **De onde vem cada imagem.**
   - **Ele:** filma um cenário 3D. Um ângulo novo é só mexer a câmera, e ele
     quase nunca repete um enquadramento [medido]:
     - "Cidade": 605 enquadramentos diferentes em 666 planos (28 min);
     - "Casar": 802 em 1.016 planos (30 min);
     - em média, uns 21 a 26 por minuto.
   - **Nós:** cada ângulo novo é uma imagem nova no ChatGPT. O primeiro minuto
     tem 27 enquadramentos, tirados de 14 imagens: cerca de 2 cortes por imagem
     [medido].
   - Nesse ritmo, um vídeo de 25 min pediria umas 350 imagens [calculado]. Com
     3 vídeos por semana, é a maior diferença de trabalho entre nós e ele.
2. **Movimento de verdade.**
   - Os personagens dele se mexem boa parte do plano em 17% a 18% dos planos,
     em 3D: andam, correm, chutam, e a câmera gira em volta deles. No nosso
     minuto, só em 7% [medido].
   - Os nossos movimentos são de recorte em 2D: a peça desliza, pula ou leva
     susto [observado].
   - A nossa câmera aproxima a imagem inteira de uma vez. Por isso o Kromo e o
     fundo nunca se deslocam um em relação ao outro, como no 3D [observado no
     `montar_teste.py`].
3. **Os ângulos.**
   - Ele usa muitos:
     - de cima e de baixo;
     - por cima do ombro;
     - o objeto bem de perto;
     - a câmera passando por trás das coisas.
   - Nós usamos quase sempre a cena de frente, na altura dos olhos, e a mesma
     imagem com outro corte [observado]. Os prompts de cenário vazio pedem
     "na altura dos olhos de uma criança".
4. **Os personagens.**
   - Os dele são sempre idênticos.
   - Os nossos podem mudar de uma imagem para outra.
     - O Kromo sai igual, porque tem folhas oficiais.
     - Os outros, nem sempre: a diretora teve de ser refeita por causa do
       coque.
     - Na cena 13, as mães vieram com a pele amarela do Roblox clássico, e
       todas as outras pessoas do vídeo têm a pele bege-rosada ou morena clara
       [medido].
5. **O acabamento.**
   - As nossas imagens são mais caprichadas e cheias de detalhe.
   - As dele são mais simples, mas têm a cara do Roblox de verdade, que a
     criança reconhece do jogo.
   - [observado; o efeito no público é dedução]
6. **A legenda.**
   - A dele é em letras minúsculas e fica mais embaixo: no meio, a 87% da
     altura da tela.
   - A nossa é toda em maiúsculas e fica a 82%, por isso parece bem maior.
   - [medido nos quadros, aproximado]
7. **A velocidade da fala.**
   - Ele: 237 palavras por minuto.
   - Nós: 167, com a voz E, que o usuário escolheu.
   - Ela fica como está; a diferença é só registrada.
8. **As multidões.**
   - As nossas são cheias (a cena 2 tem dezenas de zumbis).
   - As dele têm 3 ou 4 pessoas.
   - Aqui a IA nos dá vantagem.

## 4. O que dá para melhorar [proposta]

Em ordem de quanto ajuda. Nada disso muda a câmera que o usuário aprovou.

1. **Menos imagens por vídeo, mais cortes por imagem.**
   - Cada lugar do vídeo vira um cenário vazio em 2 ou 3 ângulos.
   - Cada personagem que volta ganha uma folha de poses e expressões, como as
     do Kromo.
   - Os cortes saem do personagem recortado por cima do cenário, com
     enquadramentos diferentes.
   - Alvo: uns 8 cortes por imagem, umas 80 imagens por vídeo, no lugar de 350.
   - É o item que já estava em aberto na parte 9 do `DECISOES.md`; a
     comparação mostra que é o mais urgente.
2. **Ângulos variados nos prompts.** Para cada lugar:
   - um plano de longe (o lugar inteiro);
   - um de frente;
   - um de cima ou de baixo (de baixo para a diretora brava, de cima para
     quem está com medo);
   - closes de objeto (a prova, o boletim, o celular).

   Custa só texto, em `cerebro/prompt.md`.
3. **A câmera com profundidade.**
   - O Kromo e o fundo andam em velocidades diferentes, e o fundo se desloca
     atrás dele, como na câmera 3D do Custki.
   - É uma coisa nova no `montar_teste.py`: precisa de um vídeo teste antes de
     valer.
4. **Mais ação.** A receita já pede uma ação a cada 6 planos: entrar, andar,
   pular, levar susto ou sair. O primeiro minuto está em 7%. O motor já sabe
   fazer essas ações.
5. **A legenda como a dele.** Em minúsculas, um pouco mais baixa, com o
   vermelho só nas palavras-chave. É uma troca rápida; dá para montar o minuto
   nas duas versões para comparar.
6. **Inserções novas na edição.**
   - Todas feitas na montagem, como o telão e o carimbo, e não imagens geradas:
     - o celular com mensagens;
     - a TV com a tarja "URGENTE";
     - a câmera de segurança com "REC";
     - confete e balões.
   - Servem para qualquer tema.
7. **A pele das pessoas.**
   - Tons de pele de gente de verdade, do bege-rosado ao marrom-escuro,
     variados numa multidão.
   - O verde fica só para os zumbis, porque nessa história a cor da pele conta
     quem virou zumbi.
   - Entrou no cérebro como proposta, junto com a resposta para o ChatGPT
     quando ele erra.
8. **O ritmo ao longo do vídeo.**
   - O Custki corta mais devagar no meio (14 a 21 cortes por minuto) e acelera
     depois da virada (24 a 30) (`analises/01-.../C.md`, parte 8).
   - Vale planejar o mesmo na montagem do vídeo inteiro.

### O outro caminho: fazer como ele, no Roblox Studio

O que ganharia:

- personagens sempre idênticos;
- qualquer ângulo de graça;
- movimento 3D de verdade;
- a cara do Roblox que a criança conhece.

O que custaria:

- o usuário aprenderia o Roblox Studio;
- montaria os cenários e faria as poses e as animações no computador dele;
- o Kromo teria de ser refeito como avatar do Roblox (o capuz de zumbi não é
  uma peça do catálogo).

Daqui da nuvem eu não consigo abrir o Roblox Studio [observado: ele roda no
Windows e no Mac].

Minha recomendação: continuar no nosso caminho, fazendo os itens 1, 2 e 3.
Voltar a pensar no Roblox Studio só se, depois do primeiro vídeo inteiro, o
número de imagens continuar pesado demais.

## 5. Como foi medido

- Os números do Custki são os de `cerebro/biblioteca/movimento.md` (parte 1),
  medidos com o `ferramentas/medir_movimento.py`.
- Os do nosso minuto são do mesmo medidor
  (`producao/testes/2026-12-03-primeiro-minuto/movimento/resumo.txt`).
- Os cortes de verdade vêm da lista da montagem.
- Os enquadramentos foram contados com o
  `ferramentas/contar_enquadramentos.py`.
  - Ele pega o quadro do meio de cada plano e o reduz a 48 × 27, em cinza.
  - Planos com miniaturas muito parecidas (correlação de 0,80 ou mais) contam
    como o mesmo enquadramento.
  - É uma conta aproximada: a mesma imagem com um zoom bem diferente conta como
    outro enquadramento.
- A legenda foi medida em 8 quadros de cada vídeo: a faixa branca das letras na
  parte de baixo da tela.
