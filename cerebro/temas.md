# Qualquer tema, o mesmo estilo

Pedido do usuário em 03/12/2026: "recrie esse mesmo estilo fielmente
independente da ideia que eu for te mandar. Não importa se forem temas
extremamente diferentes (curiosidade ou terror), você vai deixar nesse mesmo
estilo".

Como funciona: as regras fixas (`cerebro/regras.md`) valem para todo vídeo. O
tema só gira oito "botões", sempre dentro dessas regras. Tudo nesta página é
[proposta] até o usuário aprovar um vídeo de cada tema.

## 1. O que o tema muda e o que não muda

| O tema muda | O tema não muda (`regras.md`) |
|---|---|
| 1. A luz e a hora do dia | O bloco de estilo dos prompts, palavra por palavra |
| 2. As cores de destaque (sempre vivas) | O Kromo, o narrador, a voz 3 e o humor |
| 3. Os cenários | Cenário vazio + personagem recortado |
| 4. Os personagens e as criaturas da história | O ritmo: cortes, câmera que nunca para, curvas |
| 5. A música e os efeitos (sempre sem bateria) | A legenda e o formato |
| 6. A dose dos acentos de câmera (soco forte, tremor, aproximação) | Música uns 15 dB abaixo da voz |
| 7. As inserções gráficas mais usadas | Nada que assuste de verdade uma criança de 8 anos |
| 8. As expressões do Kromo mais usadas | Nada copiado |

**No prompt de imagem**, o tema entra numa linha só, a **linha do tema**,
antes do bloco de estilo (modelo em `cerebro/prompt.md`). Uma criatura não
muda o tema: os zumbis do vídeo 01 são de dia, na escola, então o tema é
"escola".

## 2. Os temas

A linha do tema vai inteira no começo de cada prompt. Os detalhes de cada tema
(paleta, cenários, criaturas, música, efeitos, câmera, inserções e expressões)
estão em `cerebro/biblioteca/biblioteca.json` (parte `temas`) e na aba "Temas"
da biblioteca visual.

| Tema | Quando | Linha do tema (vai no prompt) | Cores de destaque |
|---|---|---|---|
| `escola`: escola e cidade | o dia a dia: escola, casa, rua, amigos, comédia | Luz e cores: dia ensolarado, luz suave de manhã, céu azul-claro, destaques em verde-limão, amarelo e laranja. | #5EC8F2 #A5D22B #FFD23F #FF8A3D #8E6CEF |
| `terror`: terror de brincadeira | fantasma, casa assombrada, monstro, noite | Luz e cores: noite com luar azul-arroxeado e uma luz quente de lanterna ou de janela; sombras coloridas, nunca pretas; névoa lilás leve; brilho verde-claro no que é sobrenatural. Suspense de brincadeira, como num desenho para crianças: dá um friozinho na barriga, mas nada assustador de verdade (sem sangue, sem feridas, sem armas, sem rostos deformados). | #2E3A8C #5B3FA8 #7CFF8A #FFB547 #B9A7FF |
| `curiosidade`: curiosidade e ciência | "e se...", "o que acontece se...", fatos, corpo, natureza | Luz e cores: dia claro, luz limpa e brilhante, céu azul, destaques em amarelo, laranja e ciano, como num laboratório de desenho animado. | #3FA9F5 #FFD23F #FF8A3D #2ED3C6 #F5F7FA |
| `misterio`: mistério e detetive | sumiço, segredo, pista, suspeito | Luz e cores: fim de tarde e luz de abajur, âmbar e quente, com sombras longas em azul-petróleo; destaques em vermelho nas pistas. | #1F5F7A #F2A541 #EB2328 #F3E3C3 #3B2A5A |
| `aventura`: aventura e ação | perseguição, viagem, desafio, sobrevivência | Luz e cores: sol forte da tarde com contraluz dourado, céu azul profundo, verdes vivos de mata e laranja de pôr do sol. | #FF7A2F #4CB5F5 #3FBF5A #FFD23F #A0643C |
| `fantasia`: magia e poderes | poder secreto, desejo, portal, criatura mágica | Luz e cores: luz mágica com brilhos e partículas douradas, céu roxo e rosa, destaques em turquesa e dourado. | #8E6CEF #FF6FB5 #FFC83D #2ED3C6 #2E3A8C |
| `espaco`: espaço, robôs e futuro | nave, alien, robô, invenção | Luz e cores: luz fria de neon azul e ciano com acentos quentes em laranja e magenta; estrelas e planetas coloridos; metal de blocos brilhante. | #3D7BFF #2EE6F0 #E040FB #FF8A3D #141A3A |
| `games`: games e esporte | campeonato, partida, rival, time | Luz e cores: luz de arena, holofotes brancos e destaques em verde de gramado, azul elétrico, amarelo e vermelho. | #3FBF5A #3D7BFF #FFD23F #EB2328 #FFFFFF |
| `noite`: noite tranquila (só de apoio) | cenas de noite em vídeo que não é de terror: quarto, rua, festa, céu | Luz e cores: noite tranquila, céu azul-arroxeado com lua e estrelas, luzes quentes de abajur, de poste e de janela; sombras coloridas, nunca pretas. | #2E3A8C #6B5BD6 #FFC857 #FF9F68 #9FD8FF |

Um tema que não está aqui: use o mais parecido e anote a escolha na ficha de
estilo. Se ele se repetir, proponha ao usuário um tema novo nesta tabela.

O `noite` não é tema principal: entra de apoio, nas cenas de noite de um vídeo
que não é de terror (o quarto do Kromo antes de dormir, a festa à noite).
Noite com medo usa a linha do `terror`. [proposta, 03/12/2026, depois do teste
do cérebro]

## 3. Terror no nosso estilo: "terror de brincadeira"

- **O medo vem da situação, não do que se vê:** um barulho, uma sombra, uma
  porta que abre sozinha. O que assusta, quando aparece, é engraçado, fofo ou
  tem um motivo bobo.
- **O susto dura um plano:** a música some de 0,6 a 1 s antes
  (`"pausas"`), depois soco forte (`"soco": 0.04`), tremor de 0,3 s
  (`"tremor": 0.3`), um efeito sonoro e o Kromo assustado ou gritando. Em até
  dois planos, uma piada alivia.
- **A noite é colorida:** azul-arroxeado, com uma luz quente (lanterna,
  abajur, janela) e brilho verde no sobrenatural. Sombras coloridas, nunca
  pretas. A saturação continua em 0,40 ou mais; o brilho médio pode cair para
  uns 0,35.
- **As criaturas são de blocos, de olhos grandes**, mais bobas que feias:
  fantasma de bloco translúcido azul-claro, zumbi que adora brócolis, vampiro
  baixinho de capa, monstro do armário peludo de blocos, múmia de papel
  higiênico.
- **Nunca:** sangue, ferida, faca ou arma, morte mostrada, demônio,
  possessão, palhaço assassino, rosto deformado, criança machucada, tela
  piscando.
- **Música:** suspense de desenho animado (pizzicato grave, sinos, órgão de
  brinquedo), sem bateria. **Efeitos:** porta rangendo, passos, vento,
  coruja, trovão ao longe, "buuu".
- **Expressões do Kromo:** assustado, gritando, apavorado, aliviado,
  desconfiado, sorriso nervoso.

## 4. Curiosidade no nosso estilo

- **A pergunta vira uma história do Kromo:** ele vive a curiosidade ("E se eu
  encolhesse?" → o Kromo acorda do tamanho de uma formiga). A pergunta do título
  é respondida com clareza até o fim.
- **Quando a resposta verdadeira é perigosa** (a Terra parando, o Sol
  apagando), ela não acontece na história: o Kromo vive a pergunta como uma
  ameaça que precisa impedir, e a resposta aparece nas cenas de "e se", só com
  coisas, ar e água, sem ninguém se machucando. Assim o vídeo não ensina nada
  falso nem mostra criança em perigo. [proposta; veio do teste do cérebro,
  `cerebro/testes/LEIAME.md`]
- **Fato é fato:** tudo o que o vídeo diz como verdade é conferido numa fonte
  confiável, anotada na `historia.md` do vídeo. O que é imaginação é dito como
  imaginação ("e se...", "imagina..."). [proposta]
- **Nada que a criança possa imitar e se machucar:** fogo, choque, altura,
  produto de limpeza, ficar sem comer ou sem dormir.
- **Luz de dia, limpa e clara**; cenários de laboratório, museu, sala de aula,
  natureza, espaço, mundo em miniatura.
- **Inserções:** telão com número, comparação de tamanho, setas, ranking,
  relógio. O número entra com pulo, num corte (o soco vem junto).
- **Música:** curiosa e saltitante (pizzicato, marimba, xilofone), sem
  bateria. **Efeitos:** "ding", "pop", "whoosh", tique-taque, bolhas.
- **Expressões do Kromo:** pensativo, surpreso, maravilhado, confuso, com
  nojo, confiante, chocado.

## 5. Misturar temas

- Uma ideia pode ter dois temas. O **principal** dá a luz e as cores; o
  **de apoio** entra nos cenários, nos personagens e em algumas cenas.
- A luz pode mudar de bloco para bloco (o dia na escola com a linha de
  `escola`; a noite com a de `noite`, ou com a de `terror` quando a cena é de
  medo). Cada cena do `imagens.md` diz qual linha usa.
- **A crush de leve** não é um tema: é um tempero que entra em qualquer um.

## 6. A ficha de estilo do vídeo

Todo vídeo novo começa por ela, antes da história. Ela fica no começo da
`historia.md` do vídeo, e o usuário aprova as duas juntas.

```
## Ficha de estilo
- Tema principal: ___ | tema de apoio: ___ (de cerebro/temas.md)
- Linha do tema: ___ (copiada da tabela, sem mudar)
- Cenários (vazios, para o personagem recortado): ___
- Personagens do vídeo, com a descrição fixa de cada um: ___
- Criaturas ou transformações: ___
- O Kromo: o de sempre | objeto na mão: ___ | versão especial: ___
- Música: ___ | efeitos: ___
- Acentos de câmera: ___
- Inserções gráficas: ___
- Expressões mais usadas: ___
- Fatos a conferir (curiosidade): ___
- O que não pode aparecer: ___
- Título e thumbnail: ___
- Short: ___ | duração do vídeo: ___ min
```

## 7. Dois exemplos

Os dois usam o mesmo bloco de estilo; só a linha do tema muda.

### Terror: "Minha CASA nova é ASSOMBRADA... e o FANTASMA tem medo de MIM"

- Tema principal `terror`; de apoio `escola` (o dia na escola nova).
- Cenários vazios: a sala da casa nova à noite, a escada do sótão, o sótão
  com caixas, o quarto do Kromo à noite.
- Criatura: um fantasma criança, de bloco translúcido azul-claro, que flutua
  e morre de medo de gente. O susto é dele, não do Kromo.
- O Kromo de sempre, com uma lanterna na mão nas cenas da noite.
- Música de suspense de desenho; efeitos: rangido, vento, "buuu" fofo.
- Câmera: aproximação lenta na escada; soco forte e tremor no primeiro susto.
- Nunca: o fantasma ameaçando, machucado ou com cara deformada.

Prompt do cenário do sótão (modelo "cenário vazio" de `prompt.md`):

```
Luz e cores: noite com luar azul-arroxeado e uma luz quente de lanterna ou de janela; sombras coloridas, nunca pretas; névoa lilás leve; brilho verde-claro no que é sobrenatural. Suspense de brincadeira, como num desenho para crianças: dá um friozinho na barriga, mas nada assustador de verdade (sem sangue, sem feridas, sem armas, sem rostos deformados).

O sótão de uma casa, visto na altura dos olhos de uma criança, com caixas de papelão empilhadas, um baú velho, um cavalinho de balanço e uma janela redonda por onde entra o luar. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o teto.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```

### Curiosidade: "Fiquei do tamanho de uma FORMIGA por 1 dia"

- Tema principal `curiosidade`; de apoio `aventura`.
- Cenários vazios: o quintal visto do chão (grama gigante), o formigueiro por
  dentro, a mesa da cozinha vista de cima de um grão de açúcar.
- Personagem: uma formiga operária de blocos, simpática.
- O Kromo de sempre, encolhido (só o tamanho muda).
- Inserções: comparação de tamanho; telão com quantas vezes o próprio peso
  uma formiga carrega [fato a conferir, com fonte, antes de usar].
- Música curiosa; efeitos: "pop" ao encolher, passinhos, "whoosh".
- Expressões: maravilhado, chocado, com nojo, confuso.

Prompt do cenário do quintal:

```
Luz e cores: dia claro, luz limpa e brilhante, céu azul, destaques em amarelo, laranja e ciano, como num laboratório de desenho animado.

Um quintal visto do chão, do tamanho de uma formiga: folhas de grama enormes como árvores, uma pedrinha do tamanho de uma montanha, uma gota de orvalho gigante brilhando e, ao longe, o tênis de uma criança do tamanho de um prédio. O lugar está totalmente vazio, sem nenhuma pessoa, e o meio da imagem fica livre, do chão até o céu.

Estilo: render 3D de jogo de blocos, no visual do Roblox: formas de blocos, superfícies lisas de plástico com facetas low-poly, cores vivas e saturadas, luz suave. Para crianças. Formato horizontal 16:9. Sem pessoas, sem texto, sem letras, sem logotipo, sem marca-d'água.
```
