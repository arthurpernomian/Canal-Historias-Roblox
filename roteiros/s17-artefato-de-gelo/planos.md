# S17: plano de cenas (23/12/2026, PC)

Pelos tempos de `narracao/palavras.json` (78,9 s de voz). 30 quadros por segundo, 1080x1920. Cada plano vira uma pasta de quadros em
`Kromo3D/render-s17/` e a montagem junta tudo com a trilha e a legenda. Status: ✅ renderizado em 1080, 🔧 em produção, ⏳ falta.

Três cenários, para o render ficar leve e a produção rápida [minha escolha]:
- **Ruína** (`producao/3d/s17-gelo/ruina.py`): a câmara de pedra, o suporte, as runas, o cristal, o homem rico e o gigante nascendo.
- **Cidade de gelo** (`cidade.py`, a fazer): uma praça de pedra de areia com fonte, casas e uma rua, que vai do normal ao congelado (`gelo` de 0 a 1);
  o gigante, o povo, a luta e o final.
- **Casa do Kromo** (`casa.py`, a fazer): o quarto de noite, a caixa velha trancada, a relíquia do fogo.

**O gigante nos 3 primeiros segundos** (regra de 20/12): o P01, de 1,6 s, mostra o gigante de gelo por cima da cidade congelada, com o rico no peito,
enquanto a voz diz "O homem mais rico da minha cidade"; a ruína entra no "achou". A história começa na ruína, como o usuário pediu; o P01 é só a
abertura de 1,6 s [minha escolha].

| # | Tempo (s) | Fala | O que aparece | Cenário | Status |
|---|---|---|---|---|---|
| P01 | 0,00–1,58 | "O homem mais rico da minha cidade" | de baixo: o gigante de gelo por cima da cidade congelada, o rico no peito dele | cidade | ⏳ |
| P02 | 1,58–4,44 | "achou um cristal [...] ruína antiga" | a câmera entra na câmara escura de pedra e vai até o brilho azul | ruína | ⏳ |
| P03 | 4,44–7,71 | "flutuava em cima de um suporte [...] runas" | gira em volta do cristal; as runas do chão acendem uma a uma | ruína | ⏳ |
| P04 | 7,71–9,77 | "pegou o cristal e subiu no ar" | a mão do rico pega o cristal; ele sobe rápido, o manto balançando | ruína | ⏳ |
| P05 | 9,77–14,86 | "olhos azuis [...] nasceu um gigante" | close: os olhos ficam azuis; a câmera recua e o gigante cresce em volta dele | ruína | ⏳ |
| P06 | 14,86–17,27 | "o gelo virou o brinquedo dele" | o rico no peito do gigante, cristais girando na mão dele como brinquedo | cidade | ⏳ |
| P07 | 17,27–19,64 | "escorregador gigante, só pra ele" | um escorregador de gelo em espiral descendo do gigante; ele desce sorrindo | cidade | ⏳ |
| P08 | 19,64–21,59 | "fonte da praça pra patinar" | a fonte congela num estalo; ele patina em volta | cidade | ⏳ |
| P09 | 21,59–24,29 | "quem reclamava, virava boneco de neve" | um morador bravo aponta o dedo; puf: vira boneco de neve com o chapéu dele | cidade | ⏳ |
| P10 | 24,29–25,93 | "congelou a praça" | o gelo se espalha pelo chão da praça | cidade | ⏳ |
| P11 | 25,93–27,13 | "Depois, as ruas" | o gelo corre rua abaixo, subindo nas paredes | cidade | ⏳ |
| P12 | 27,13–28,74 | "a cidade inteira" | do alto: a cidade fica branca e azul | cidade | ⏳ |
| P13 | 28,74–34,10 | "país de gelo [...] obedecer" | neve caindo; o povo de joelhos na praça, o gigante atrás | cidade | ⏳ |
| P14 | 34,10–37,43 | "caixa velha, trancada há muitos anos" | a caixa no quarto, com correntes e cadeado, poeira; a câmera chega nela | casa | ⏳ |
| P15 | 37,43–40,97 | "uma regra: ninguém abre essa caixa" | o Kromo olhando a caixa, olha para os lados | casa | ⏳ |
| P16 | 40,97–42,70 | "Naquela noite, eu abri" | de noite; a tampa abre e a luz vermelha bate no rosto dele | casa | ⏳ |
| P17 | 42,70–47,17 | "pedra vermelha, quente, pulsando" | close da relíquia do fogo, pulsando | casa | ⏳ |
| P18 | 47,17–50,55 | "o fogo subiu pelo meu braço e não queimou" | o fogo sobe pelo braço; cara de espanto, depois sorriso | casa | ⏳ |
| P19 | 50,55–51,89 | "Eu fui direto pra praça" | o Kromo entra na praça congelada, fogo na mão, o vapor saindo do chão | cidade | ⏳ |
| P20 | 51,89–53,67 | "O gigante me viu e veio com tudo" | o gigante vira, os olhos acendem, avança | cidade | ⏳ |
| P21 | 53,67–55,35 | "O soco dele desceu do céu" | de baixo: o punho de gelo descendo | cidade | ⏳ |
| P22 | 55,35–58,11 | "levantei a mão [...] derreteu o braço" | jato de fogo; o braço de gelo derrete em água e vapor | cidade | ⏳ |
| P23 | 58,11–61,12 | "chuva de lanças de gelo. Virou vapor" | lanças caindo; viram vapor antes de chegar nele | cidade | ⏳ |
| P24 | 61,12–65,14 | "bola de fogo [...] no peito dele" | o Kromo junta o fogo numa bola e lança no peito | cidade | ⏳ |
| P25 | 65,14–68,33 | "rachou e desmoronou em mil pedaços" | rachaduras de luz; o gigante quebra em pedaços | cidade | ⏳ |
| P26 | 68,33–71,47 | "O cristal caiu [...] derreter" | o cristal cai na neve; o gelo pinga dos telhados | cidade | ⏳ |
| P27 | 71,47–73,77 | "só um velho, sentado na neve" | o rico sentado na neve, a coroa torta | cidade | ⏳ |
| P28 | 73,77–75,90 | "pessoas saíram de casa, olhando pra mim" | portas abrindo, o povo olhando para o Kromo | cidade | ⏳ |
| P29 | 75,90–79,20 | "um rei novo. Eu." | a coroa no Kromo, sorriso, o povo comemorando | cidade | ⏳ |
