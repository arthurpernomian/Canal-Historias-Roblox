# Identidade de conteúdo do Kromo: regras gerais e perfis por tipo de história

Criada em 26/12/2026; antes se chamava `cerebro/perfis-de-historia.md`.

[usuário, 26/12/2026]:
- "Identidade de conteudo é tudo aquilo que está relacionado com a história e como elas aparecem para o espectador. Movimento de camera,
  cortes, dinamismo, transicão, ritmo, movimento de personagens e outras coisas que eu não vou saber citar agora."
- "A identidade de conteudo muda bastante de um para o outro. Vamos separar de um jeito que a gente use o melhor tipo de perfil e estilo para
  cada tipo de história."
- "Deixe a identidade do kromo lore separada."
- "por enquanto vamos começar fazendo no estilo terror com virada. Não exclua os outros tipos de história."

O que é estética (cor, luz, sombra, como os personagens e o rosto são desenhados) está em `cerebro/identidade-visual.md`.

## Como fica

| Camada | Muda? | Onde |
|---|---|---|
| **Identidade visual** | quase nunca | `cerebro/identidade-visual.md` |
| **Regras gerais de conteúdo** | valem para todo perfil | parte 1, abaixo |
| **Perfil de conteúdo** | muda com o tipo de história; cada roteiro usa **um** | parte 2, abaixo |
| **Kromo Lore** | separada, sem mudança | `cerebro/biblia/kromo-lore.md` |

## 1. As regras gerais de conteúdo (todo vídeo, todo perfil)

**As 4 que o usuário escolheu do estudo** (26/12/2026):
1. **"O dinamismo vem de coisas se mexendo."**
   - O começo é vivo pelo movimento dentro da imagem (personagens, monstro, objetos), não por cortar mais.
   - Medido: mais movimento nos 3 primeiros segundos em 29 de 43 referências; mais cortes, só em 13.
2. **A regra ou a bizarrice aparece na imagem, e a narração começa no primeiro frame** (43 de 43 referências).
3. **As expressões exageradas na atuação:**
   - o personagem reage com o rosto em todo plano, e a expressão muda quando a emoção muda;
   - nas cenas leves, o rosto pode fazer o trabalho da animação, com o corpo quase parado;
   - o desenho de cada expressão (a boca em "O", as lágrimas, as sobrancelhas) fica na identidade visual, parte 2.
4. **A regra acontecendo e o Kromo reagindo, no mesmo frame, antes de 2 segundos.**

**As que já valiam:**
- **As ações dos personagens são reais** (regra de 25/12/2026):
  - a mão encosta no que segura;
  - nada atravessa nada;
  - quantidade dita é quantidade mostrada.
  - Ficha de planos: `cerebro/3d/ficha-de-planos.md`; conferência antes de postar: `ferramentas/conferir_acoes.py`.
- **A narração quase sem buracos:**
  - nas referências, a voz ocupa uns 85% do vídeo; no S18, uns 75%;
  - encurtar as pausas, sem acelerar a voz (regra de 18/12).
  - A velocidade, contada em sílabas, já está certa (parte 3).
- **Os cortes:** o perfil diz quantos.
  - Nas referências, há dois jeitos que viralizam: corte rápido (20 a 45 por minuto, plano de 1 a 2 s) e câmera contínua (5 a 15 por minuto).
  - O S18 teve 17,7 por minuto.
- **A câmera:** fica perto de quem age e mostra a ação e o contato (a mão na corda, o pé no chão).
- **Os detalhes do monstro:** é apresentado numa sequência de 4 a 6 planos curtos (pés, mãos, rosto, corpo inteiro), um a cada palavra da
  descrição.
- **A legenda:** entra palavra por palavra, junto com a fala. A aparência dela é visual.
- **A duração:** de 2 min 20 s a 2 min 50 s, a faixa das referências (mediana de 155 s).

## 2. Os perfis de conteúdo

Os quatro tipos saíram das 43 referências de Roblox (`analises/09-referencias-roblox/ESTUDO.md`, parte 2). **Todos ficam guardados**
[usuário: "Não exclua os outros tipos de história"].

| Perfil | Status | Quando usar |
|---|---|---|
| **A. Terror com virada** | **em uso: o primeiro a testar** [usuário] | Regra que castiga, monstro que aplica a regra, o Kromo é o próximo |
| B. Desigualdade com herói exceção | guardado | O mundo divide ricos e pobres; o Kromo é o de baixo |
| C. Aventura e sobrevivência | guardado | Um problema físico do mundo que é preciso atravessar |
| D. Comédia e meme | guardado | Regra boba, bordão, final de piada |
| (Kromo Lore) | separada | Fábula de humor com os 8 passos, em `cerebro/biblia/kromo-lore.md` |

### A. Terror com virada (o perfil em uso)
**Referências:** Baseplate (7 vídeos), KirbyFloats, Volze, Zennik, Custki e Zuppo. O molde medido está em
`analises/08-baseplate/identidade.md`, parte 2.

| # | Momento | Onde cai num vídeo de ~150 s | Como fazer |
|---|---|---|---|
| 1 | A regra com castigo | 0–5 s | 1ª frase: "Nesta cidade, se [coisa normal], [castigo]". **Na imagem: a regra acontecendo e o Kromo reagindo** (regra geral 4). |
| 2 | "Ninguém nunca..." | 3–8 s | Uma frase que fecha as saídas. |
| 3 | A vez do herói | 5–10 s | "E hoje é a minha vez." |
| 4 | O monstro descrito | 10–30 s | Tamanho comparado com coisa conhecida e um detalhe estranho. O monstro é o capricho do vídeo, em 4 a 6 planos de detalhe. |
| 5 | O caso anterior | 20–50 s | Alguém com nome, que o Kromo conhece, já sofreu a regra. |
| 6 | A escada | 40–110 s | A ameaça chega mais perto em 3 degraus, cada um pior. |
| 7 | A virada | 110–140 s | O Kromo acha a brecha da regra, ou o segredo vem à tona. A pista da virada aparece antes, no meio. |
| 8 | A última frase | últimos 3 s | Curta, retomando algo do começo, com emoção. |

**O tom:**
- medo moderado, sem sangue (pesquisa: o medo moderado agrada mais e o forte afasta);
- o monstro segue regras e não é nojento;
- o S15 mostrou que o monstro feio demais derrubou a retenção.

**A virada:**
- de começo, a brecha da regra, com o Kromo vencendo por esperteza;
- o final escuro, em que o herói perde ou é culpado, fica como teste depois.

**A música:** o fundo padrão (Numbers só o instrumental, ou 7 Weeks). A Burning Memory está proibida.

### B, C e D (guardados) [proposta, a detalhar quando forem testados]
- **B. Desigualdade com herói exceção** (Ryex, Loremaxing, OrangeBlox, RoStoriez):
  - 1ª frase: a regra que divide ("neste mundo, o seu QI é o seu dinheiro");
  - logo depois: "todo mundo faz X; eu fiz Y";
  - vitória por esperteza;
  - às vezes, o pedido de inscrição dentro da história no fim.
- **C. Aventura e sobrevivência** (SensBlox, CusterkMC, OddlyBlox, ItsGuest, Dusk):
  - 1ª frase: o problema físico com prazo ("o trilho acaba hoje");
  - escada de obstáculos;
  - final de alívio, que retoma o começo.
- **D. Comédia e meme** (TikToks do "Patrick", Yoshi Roblox, Leifrango):
  - regra boba;
  - um bordão repetido 3 vezes;
  - final de piada que vira o bordão.

## 3. A velocidade da fala, conferida em sílabas (correção de 26/12/2026)

[usuário: "A parte da quantidade de palavras por minuto, confira se está certo, porque ele fala em ingles e o kromo é em portugues"]

**O usuário tinha razão.** Comparar palavras por minuto entre inglês e português não vale, porque as palavras em português são mais longas.
Contando sílabas (aproximação feita pelas vogais) [medido]:

| | Sílabas por segundo, no vídeo inteiro | Sílabas por segundo, só enquanto fala |
|---|---|---|
| Referências em inglês (38) | 5,4 | 6,5 |
| Referências em português (5: Custki, Dusk, Leifrango, 2 TikToks) | 6,4 | 7,5 |
| Baseplate | 5,5 | — |
| **Kromo, S18** | **5,7** | **7,5** |
| **Kromo, S15** | **5,9** | **7,9** |

**O que isso quer dizer:**
- **Enquanto fala, o Kromo já está na velocidade das referências em português** (7,5 a 7,9 sílabas por segundo, contra 7,5). A fala não é
  lenta, e o "falar mais rápido" sai das propostas.
- A diferença pequena está nas **pausas**: no S18 a voz ocupa uns 75% do vídeo, contra uns 85% nas referências.
- Se for mexer em algo, é encurtar as pausas, não acelerar a voz. A voz também não pode ser acelerada, pela regra de 18/12.
