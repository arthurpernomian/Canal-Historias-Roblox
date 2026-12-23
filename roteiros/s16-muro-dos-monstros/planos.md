# S16: plano de cenas (23/12/2026, PC)

Pelos tempos de `narracao/palavras.json` (110,4 s de voz; a trilha tem 111,9 s). 30 quadros por segundo, 1080x1920. Cada plano vira uma pasta de
quadros em `Kromo3D/render-s16/` e a montagem junta tudo com a trilha e a legenda. Status: ✅ renderizado em 1080, 🔧 em produção, ⏳ falta.

| # | Tempo (s) | Fala | O que aparece | Cena / comando | Status |
|---|---|---|---|---|---|
| P01 | 0,00–6,33 | "Na minha cidade [...] zumbis e múmias" | sai do lado do zumbi gigante, sobe, mostra a horda e o muro, desce nos que cavam | `muro.py --cena1` | ✅ `cena1-final` |
| P02 | 6,33–7,77 | "cavando, dia e noite" | de perto: picaretas batendo na parede | `muro.py --cena cavando` | ⏳ |
| P03 | 7,77–10,64 | "E eu sou o único humano [...]" | a câmera chega no Kromo no meio da horda | `muro.py --cena kromo` (S16_KROMO) | ✅ `kromo-final` (1–86) |
| P04 | 10,64–13,59 | "Eu cresci no meio deles [...]" | outro ângulo: o Kromo entre os monstros, ninguém olha para ele | `muro.py --cena kromo2` | ⏳ |
| P05 | 13,59–19,52 | "trabalho mais importante [...] rádio" | close do Kromo falando no rádio | `muro.py --cena radio` | ⏳ |
| P06 | 19,52–23,22 | escadas / óleo de cozinha | monstros com escadas no muro; óleo descendo, eles escorregam | piada nova | ⏳ |
| P07 | 23,22–26,13 | túnel / encheram de água | buraco na areia; água jorrando, eles saem molhados | piada nova | ⏳ |
| P08 | 26,13–29,72 | torre de múmias / empurrãozinho | torre de múmias empilhadas tombando | piada nova | ⏳ |
| P09 | 29,72–33,26 | "perdem [...] voltam a cavar" | de longe, a horda inteira cavando de novo | `muro.py --cena cavando2` | ⏳ |
| P10 | 33,26–38,49 | o livro, o manual | livro velho na areia, a câmera chega nele | prop novo | ⏳ |
| P11 | 38,49–41,40 | "se você estiver sangrando [...]" | a múmia gigante vista de baixo, a câmera chegando nos olhos | `perto.py --plano gigante` | ⏳ |
| P12 | 41,40–43,32 | "caí e ralei o joelho" | o Kromo sentado na areia, curativo no joelho | `po.py` (monstros de perto) | ⏳ |
| P13 | 43,32–47,09 | o zumbi gigante chega, olha, volta a cavar | o zumbi gigante se curvando para o Kromo | `po.py` | ⏳ |
| P14 | 47,09–54,53 | "nunca morderam [...] tristes [...] perdeu" | closes de rostos cansados e tristes | `po.py` | ⏳ |
| P15 | 54,53–56,93 | "cada dia mais fracos" | a horda mais lenta, de longe | `muro.py --cena fracos` | ⏳ |
| P16 | 56,93–59,40 | "uma múmia parou de cavar" | a múmia abaixa a picareta | `po.py` | ⏳ |
| P17 | 59,40–62,46 | "um zumbi sentou na areia" | o zumbi senta e fica | `po.py` | ⏳ |
| P18 | 62,46–66,80 | "um deles virou pó" | os monstros se desfazem em areia | `po.py` | ✅ `po-final` (130 quadros) |
| P19 | 67,18–72,56 | a fenda / "de lado" | a fenda no muro; o Kromo entra de lado | `muro.py --cena fenda` | ⏳ |
| P20 | 72,56–75,25 | "entrei na cidade escondido" | o Kromo num corredor de pedra, escondido | `sala.py` | ⏳ |
| P21 | 75,25–78,95 | "sala de ouro [...] joia" | a sala e a joia no pedestal | `sala.py` | ⏳ |
| P22 | 78,95–93,68 | a conversa | o rico e o conselheiro; o Kromo atrás do pilar | `sala.py` | ⏳ |
| P23 | 93,68–101,87 | "tudo fez sentido [...] virava pó" | rosto do Kromo; a joia brilhando; lá fora, pó | `sala.py` + `po-final` | ⏳ |
| P24 | 102,02–105,77 | "O muro não protegia [...]" | o muro e a horda de longe | `muro.py --cena muro` | ⏳ |
| P25 | 106,22–108,07 | "Naquela noite [...] fenda" | a fenda de noite | `muro.py` noite | ⏳ |
| P26 | 108,22–111,90 | "quem roubou fui eu" | o Kromo pega a joia | `sala.py` (S16_ROUBO) | ⏳ |
