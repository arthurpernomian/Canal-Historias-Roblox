# S15: plano de cenas (24/12/2026, PC)

O usuário mandou fazer o vídeo em 24/12/2026: "vamos fazer o video do monstro que se aproxima toda dia da ilha" [usuário].

Os tempos vêm de `narracao/palavras.json`: 132,1 s de voz, a 30 quadros por segundo, em 1080x1920.
- Cada plano renderiza numa pasta própria: `Kromo3D/render-s15/pNN/`. O comando é `producao/3d/s15-criatura/planos15.py -- PASTA --plano PNN`.
- Cada plano monta só o que a câmera dele vê (render leve).
- Status: ✅ pronto em 1080, 🔧 em produção, ⏳ falta.

Os cenários:
- **ilha**: a ilha da cena 1, de dia, de noite ou de madrugada;
- **quarto**: o quarto do Kromo;
- **casa**: a sala, com a porta, a vó e a mãe;
- **mar**: o mar de noite, com o barco do avô, o Davi nadando e ela de perto.

| # | Tempo (s) | Fala | O que aparece | Cenário |
|---|---|---|---|---|
| P01 | 0,00–9,58 | a regra | do rosto dela até a janela do Kromo, num plano só | `cena1.py` ✅ `final-c1` |
| P02 | 9,58–11,98 | cortinas | fachadas do lado do mar; uma cortina se fecha | ilha, dia |
| P03 | 12,02–13,98 | a escola | a escola de costas para o mar: a parede do lado do mar sem janela | ilha, dia |
| P04 | 14,02–15,64 | pescador de costas | pescador sentado no píer, de costas para o mar; ela lá atrás na névoa | ilha, dia |
| P05 | 15,68–18,44 | de dia ninguém tem medo | gente andando na rua, calma; ela parada lá longe | ilha, dia |
| P06 | 18,52–21,88 | de noite ela canta e anda | noite: olhos acesos na névoa; ela dá um passo e a água abre em anéis | ilha, noite |
| P07 | 21,92–25,48 | trancar, tampar, esconder | a mãe passa a tranca na porta; o Kromo debaixo da cama tampando o ouvido | casa e quarto, noite |
| P08 | 25,56–29,23 | uma criança sai e não volta | porta aberta com luz quente; uma criança pequena andando para o píer, de costas | ilha, noite |
| P09 | 29,26–32,27 | o Davi | o Davi sentado na escada, lendo, de óculos | ilha, dia |
| P10 | 32,35–35,22 | eu canto o dia inteiro, até dormindo | o Kromo cantando; depois na cama, dormindo e cantando | quarto, dia e noite |
| P11 | 35,30–36,90 | a mãe manda parar | a mãe de mãos na cintura | casa, dia |
| P12 | 36,93–40,98 | a vó | a vó no tricô, na cadeira de balanço, falando | casa, dia |
| P13 | 41,02–46,72 | o bebê da vizinha | de noite, a janela acesa da vizinha, ela embalando o bebê e cantando | ilha, noite |
| P14 | 46,75–52,78 | eu nunca ouvi a canção | o Kromo na janela de noite, cantando; os olhos dela lá longe | quarto, noite |
| P15 | 52,82–54,86 | 1º dia: no fim do mar | da janela: ela pequena no horizonte | quarto, dia |
| P16 | 54,90–57,02 | 2º dia: os olhos | da janela: mais perto, os olhos | quarto, dia |
| P17 | 57,06–60,14 | 3º dia: o sorriso maior que o porto | o porto em primeiro plano e ela enorme atrás | ilha, dia |
| P18 | 60,18–62,70 | uma cama vazia a mais | cama vazia, janela aberta, cortina mexendo | quarto, manhã |
| P19 | 62,74–65,26 | acordei com sede, calado | o Kromo senta na cama no escuro | quarto, noite |
| P20 | 65,34–67,18 | olhei pela janela, vi o Davi | por cima do ombro: o Davi na rua | quarto, noite |
| P21 | 67,26–70,14 | de pijama, olhos brancos | close do Davi andando, olhos brancos | ilha, noite |
| P22 | 70,18–73,09 | entrou no mar e nadou | o Davi nadando para ela | mar, noite |
| P23 | 73,13–75,25 | peguei o barco do avô | o Kromo empurra o barco e rema | mar, noite |
| P24 | 75,29–80,44 | a canção ficou alta, era linda, braços pararam | o Kromo no barco, cara de encantado; ela enorme na frente; o remo parado | mar, noite |
| P25 | 80,52–89,99 | eu lembrei de tudo | close do Kromo; lembranças: o bebê (P13), o Kromo cantando (P10), a vó (P12) | mar + trechos já prontos |
| P26 | 90,07–95,27 | cantei, alto, desafinado | o Kromo de pé no barco cantando, com linhas de impacto | mar, noite |
| P27 | 95,31–99,11 | o Davi piscou: "por que eu tô no mar de pijama?" | o Davi na água, os olhos voltam ao normal | mar, noite |
| P28 | 99,15–101,10 | voltamos remando e cantando | o barco indo para as luzes da ilha | mar, noite |
| P29 | 101,14–103,02 | contei para a ilha inteira | o Kromo de pé num caixote, gente em volta | ilha, dia |
| P30 | 103,10–105,10 | ela começou a cantar | os olhos acendem na névoa | ilha, noite |
| P31 | 105,18–109,69 | uma casa, dez, cem, a ilha inteira | a câmera sobe e as janelas acendem em contagem | ilha, noite |
| P32 | 109,77–112,79 | cada um uma música, desafinado | gente cantando nas janelas | ilha, noite |
| P33 | 112,84–114,30 | ela não deu nem um passo | ela parada, a água lisa | ilha, noite |
| P34 | 114,34–117,65 | no outro dia mais longe | da janela: ela menor; depois menor ainda | quarto, dia |
| P35 | 117,73–119,73 | o mar vazio | nascer do sol dourado, mar vazio | ilha, madrugada |
| P36 | 119,77–123,79 | as crianças voltaram, todas | crianças de pijama chegando na praia, com sono | ilha, madrugada |
| P37 | 123,87–128,34 | a ilha canta antes de dormir | a ilha de noite, janelas acesas e quentes | ilha, noite |
| P38 | 128,38–132,6 | a mãe nunca mais mandou parar. Mas o Davi manda | o Kromo cantando; o Davi tampa a boca dele | quarto, dia |
