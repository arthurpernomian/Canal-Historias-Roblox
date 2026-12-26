# Baseplate: a identidade visual e de conteúdo (26/12/2026, análise frame a frame)

Pedido [usuário, 26/12/2026]: "agora analise os vídeos do Baseplate [...] Gere a identidade visual e de conteudo dos vídeos dele no drive".

**Base:**
- os **7 Shorts do Baseplate** que estão no Drive (pasta `Referências/Baseplate`): One Sentence, Shawarma Shop, Stone Maker, The Diver, Last
  Stop, 100 Steps e The Mantis;
- de 0,3 a 29 milhões de visualizações cada.

**Como foi feito:**
- leitura de **todos os frames** (60 por segundo, uns 9.600 por vídeo) com `ferramentas/quadro_a_quadro.py`;
- transcrição da fala com o tempo de cada palavra (faster-whisper, local, sem gastar créditos);
- um frame do meio de cada plano olhado um por um (de 75 a 123 planos por vídeo).

**O que é proibido:** daqui saem só números e jeitos de fazer. Nada de copiar história, falas, personagens, monstros ou cenários (regra do canal).

**Marcas:** [medido] saiu de uma ferramenta; [observado] visto nos frames; [inferido] interpretação minha.

---

## 1. Números [medido]

| Medida | Mediana (mín.–máx.) | O nosso S18, para comparar |
|---|---|---|
| Duração | **162 s** (159–165) | 136 s |
| Cortes por minuto | **31,7** (27,8–44,6) | 17,7 |
| Duração do plano (mediana) | **1,4 s** (1,2–1,5) | 3,1 s |
| Plano mais longo | 8,4 s (4,2–15,9) | — |
| Palavras por minuto | **265** (261–273) | 197 (em português; em sílabas o ritmo é parecido, ver nota) |
| Tempo com fala | **82%** do vídeo (79–86%) | — |
| Pausas maiores que 1 s | **0** em 6 dos 7 vídeos | — |
| Primeira palavra | **0,0 s** nos 7 | 0,0 s |
| Saturação da cor (0 a 1) | **0,50** (0,44–0,69) | **0,29** |

**O que esses números dizem:**
- A narração é **contínua**: fala do primeiro ao último frame, quase sem respirar.
- O corte segue a fala, de 1 a 2 s por plano.
- A cor é viva, com quase o dobro da saturação do nosso S18.

---

## 2. Identidade de conteúdo: "Nesta Cidade" (regra, vez do herói e virada)

### 2.1 O molde (os 7 seguem a mesma ordem) [observado na fala]

| # | Momento | O que acontece | Onde cai |
|---|---|---|---|
| 1 | **A regra** | 1ª frase: "Nesta cidade, se [condição], [castigo]". Às vezes com o desempate da regra: "e se não disser nada, também". | 0–5 s |
| 2 | **"Ninguém nunca..."** | Uma frase absoluta que fecha as saídas: ninguém nunca saiu, nunca venceu. | 3–8 s |
| 3 | **A vez do herói** | "E hoje é a minha vez" ou "hoje de manhã aconteceu com o meu irmão". O narrador está em perigo já nos primeiros segundos. | 5–10 s |
| 4 | **O monstro descrito** | Tamanho comparado com coisa conhecida ("duas vezes a altura do meu pai", "do tamanho de uma casa"), um detalhe estranho e o fato de nunca falar. | 10–30 s |
| 5 | **O caso anterior** | Um amigo ou vizinho com nome sofreu a regra. Mostra o castigo acontecendo de verdade. | 20–50 s |
| 6 | **A escada** | A ameaça chega mais perto em 3 degraus (3 avisos, 3 noites, 3 erros), cada um pior. | 40–110 s |
| 7 | **A virada** | Ou o herói acha a brecha da regra (um paradoxo, trocar de corpo), ou o segredo escuro vem à tona (foi ele que empurrou o irmão). | 110–150 s |
| 8 | **A última frase** | Curta, repete algo do começo e fecha com emoção: "Oi, mãe", a palavra única que o monstro sabe, a frase do falso irmão de volta. | últimos 3 s |

### 2.2 Como prende a atenção [observado + medido]
- **Perigo pessoal nos primeiros 10 s:** não é "um mundo estranho", é "hoje é comigo".
- **Regras com número:** 100 passos, 3 erros, 1 frase. O espectador conta junto.
- **O castigo mostrado num amigo com nome** antes de chegar no herói.
- **A narração não para** (82% do tempo com fala, 0 pausas de mais de 1 s): não sobra espaço para deslizar.
- **Final que volta ao começo**, que faz querer rever.
- **Metade das viradas é triste ou escura.** O Baseplate não tem medo de final ruim: em Last Stop e The Diver, o herói perde ou é culpado.
- **Sem pedido de inscrição no fim** (0 de 7), ao contrário do Ryex, que pede em quase todos.

### 2.3 Personagem fixo [observado]
O narrador é **o mesmo menino em todos os vídeos**: loiro, camisa listrada amarela e preta, calça preta. É o "Kromo" do canal. Os outros
personagens (amigo, mãe, irmão) mudam de vídeo para vídeo.

---

## 3. Identidade visual: "Cenas Leves" (3D com foco na história)

### 3.1 O que se vê nos frames [observado]
- **Roblox de verdade:** corpo R6 clássico, roupa pintada, rosto em decalque 2D. Feito com cara de Roblox Studio (imagem de jogo, em tempo
  real), não de render de cinema.
- **O rosto carrega a cena.** As expressões são exageradas, feitas pelo formato dos elementos:
  - boca: um "O" preto enorme no grito; um arco para baixo no choro; um sorriso largo; uma onda no medo;
  - lágrimas: duas faixas azuis escorrendo;
  - sobrancelhas: inclinadas;
  - olhos: pontos ou grandes com brilho.
- **Os corpos quase não se mexem.** Ficam de pé, de braços abertos, e o que muda de plano para plano é a cara e o enquadramento.
- **A câmera fica perto:** um personagem no centro, de corpo inteiro ou da cintura para cima, de frente ou levemente de baixo. O fundo fica
  atrás e um pouco desfocado.
- **Poucos cenários por vídeo, repetidos o tempo todo.** Por exemplo, a janela da lanchonete ocupa quase todo o Shawarma Shop, e a praça
  com a torre do relógio se repete.
- **O capricho vai para o monstro.** Ele é um modelo detalhado, apresentado numa sequência de 4 a 6 planos de detalhe (pés, mãos, rosto,
  corpo inteiro), um a cada palavra da descrição.
- **Objetos em close** contam a regra sem texto por cima: o recibo com a marca de erro, as estátuas, a placa.
- **Cor viva e luz clara**, com céu de pôr do sol ou noite azul; sombras suaves.
- **Legenda:** uma palavra por vez, branca com contorno preto, no meio da tela.

### 3.2 Por que é leve de fazer [inferido]
- **Bonecos quase parados:** o trabalho de animação vai para o rosto, uma troca de imagem e não um movimento.
- **Cenário pequeno, um ou dois por vídeo**, aproveitado em dezenas de planos.
- **Imagem de jogo:** sai na hora, sem render pesado.
- O resultado são **3 vídeos por dia** [medido pela API do YouTube].

### 3.3 O que isso quer dizer para o Kromo [proposta]
- **A nossa imagem é melhor:** os bonecos de blocos aprovados, com textura, contorno e luz de verdade. A do Baseplate é mais simples.
- **O ganho está em quatro escolhas:**
  - menos cenário, e mais perto;
  - rosto expressivo em todo plano;
  - monstro caprichado;
  - cor mais viva.
- **Não está em imitar o Roblox Studio.**
- **Cuidado com os cortes:** os nossos 17,7 cortes por minuto no S18 estão bem abaixo dos 31,7 dele. Mudar isso mexe na montagem e precisa
  de teste.
- **Nota (26/12/2026):** palavras por minuto não servem para comparar inglês com português. Em sílabas por segundo, o Baseplate faz 5,5 e o
  S18 faz 5,7, praticamente igual (`cerebro/perfis-de-historia.md`, parte 3).
- **Cor:** a do S18 veio da névoa, não do canal (S11: 0,48).

---

## 4. Ferramentas para recriar (regra de 15/12/2026)
- **Blender**, com os bonecos de blocos do canal (`kromo-blocos-3d`) e a biblioteca de expressões (a ampliar: ver o recado ao PC de 26/12).
- **Sketchfab** para o monstro, um modelo detalhado por vídeo (CC BY, com crédito), e **Poly Haven** para texturas e luz.
- **ElevenLabs** (eleven_v4, voz do Kromo) para a narração contínua.
- `ferramentas/mixar_som.py` para o som.
- `ferramentas/conferir_acoes.py` antes de postar.
