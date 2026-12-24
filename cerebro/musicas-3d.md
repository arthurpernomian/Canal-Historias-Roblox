# As músicas dos vídeos 3D (17/12/2026)

Escolha do usuário depois de ouvir os loops perfeitos (`producao/loops.md`): "Use a numbers que o ryex usa e 7weeks and three days. Tem músicas que eu gostei,
mas servem para outras coisas. Burning memory, se o personagem ver um monstro horripilante ou vale da estranheza, libets delay para cenarios antigos preto e
branco, warm nights também para coisas creepy" [usuário].

| Loop (Drive `Músicas/Loops`; cópia fora do git em `producao/som-cache/musica/loops/`) | Quando usar |
|---|---|
| **`numbers-gancho-loop.wav`** (Numbers, TEMPOREX: a parte que o Ryex usa) | **fundo padrão** dos vídeos. **REGRA: a Numbers é sempre só o instrumental**, nunca a versão cantada [usuário, 24/12/2026: "SEMPRE que usar a música numbers é só o instrumental. regra!!!!!"] |
| **`seven_weeks-acelerada-C-loop.wav`** ("7 weeks & 3 days", 25% mais rápida e mais aguda, escolha do usuário) | **fundo padrão** dos vídeos (a outra opção, para variar) |
| ~~`caretaker_burning-loop.wav`~~ (The Caretaker, It's just a burning memory) | **PROIBIDA desde 24/12/2026**: bloqueou o S15 no mundo todo (reivindicação "Melodia ou letra", bloqueio global). Não usar mais |
| `caretaker_libet-loop.wav` (The Caretaker, Libet's Delay) | **cenários antigos, preto e branco** |
| `warm_nights-loop.wav` (warm nights) | coisas **creepy** (estranhas, de arrepiar) |

- Todas têm dono: podem dar reivindicação de direitos no YouTube (o usuário aceitou esse risco na Numbers em 16/12/2026). **Nunca no git** (o repositório é público):
  os arquivos ficam no Drive e na pasta de cache.
- No mapa de som (`mixar_som.py`), a música entra como `{"arquivo": "../../../producao/som-cache/musica/loops/NOME.wav"}`; como são loops perfeitos, o mixador
  repete sem emenda quando o trecho é mais longo que o loop.
- O volume segue o padrão B (17/12/2026): `musica_db` −9, `duck_db` 10, `efeitos_db` −7.
- Os 5 loops livres que eu criei (slowed + reverb do Mixkit) ficam guardados para quando o usuário quiser um vídeo sem risco de reivindicação.

## A 7 Weeks & 3 Days no ritmo da Numbers (17/12/2026)

- O usuário: "Quando usar a música 7weeks e 3days acelere ela no mesmo ritmo da numbers" [usuário].
- Medido (autocorrelação das batidas, 1, 2 e 4 batidas): **Numbers 94,0 BPM**; **7 Weeks 92,5 a 94,5 BPM**. Já estão quase no mesmo ritmo: ela parece mais
  lenta por ser "slowed + reverb" (poucas batidas marcadas e eco longo).
- Três versões com loop perfeito (Drive `Músicas/Loops` e `producao/som-cache/musica/loops/`): **A** `seven_weeks-acelerada-A-loop.wav` (+1,85%, o ritmo exato
  da Numbers, mesmo tom; emenda 0,97), **B** `-B-` (+12%, mesmo tom; emenda 1,41), **C** `-C-` (+25% e mais aguda, quase desfaz o slowed; emenda 0,92).
  **Escolha do usuário: a C** ("C", 17/12/2026). Nos vídeos, a 7 Weeks entra como `seven_weeks-acelerada-C-loop.wav`.
- **Sempre que a 7 Weeks entrar, ela começa no ponto bom do loop: `pos_s` 4,45** na versão C (o acorde que o usuário mostrou, 17/12/2026), já tocando
  desde o primeiro quadro, sem subir devagar. E **mais alta** que o padrão B: no S16, `musica_db` −3 e `duck_db` 7 (música uns 9 dB abaixo da voz)
  [usuário, 23/12/2026: "A música precisa ser mais alta e já estar no primeiro momento. Eu já disse que sempre que usar essa música ela tem que começar no
  inicio do looping melhor"].

## Onde já entrou (17/12/2026)
- O usuário: "Aplica no S09 do labirinto e depois pode deixar o numbers nos outros" [usuário]. A 7 Weeks (versão C) é a abertura do **S09** e do **S10 (O Labirinto,
  ep. 1)**; **nos próximos vídeos, o fundo é a Numbers** (a parte do Ryex).
