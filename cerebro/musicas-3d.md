# As músicas dos vídeos 3D (17/12/2026)

Escolha do usuário depois de ouvir os loops perfeitos (`producao/loops.md`): "Use a numbers que o ryex usa e 7weeks and three days. Tem músicas que eu gostei,
mas servem para outras coisas. Burning memory, se o personagem ver um monstro horripilante ou vale da estranheza, libets delay para cenarios antigos preto e
branco, warm nights também para coisas creepy" [usuário].

| Loop (Drive `Músicas/Loops`; cópia fora do git em `producao/som-cache/musica/loops/`) | Quando usar |
|---|---|
| **`numbers-gancho-loop.wav`** (Numbers, TEMPOREX: a parte que o Ryex usa) | **fundo padrão** dos vídeos |
| **`seven_weeks-loop.wav`** ("7 weeks & 3 days", intro loop, slowed + reverb) | **fundo padrão** dos vídeos (a outra opção, para variar) |
| `caretaker_burning-loop.wav` (The Caretaker, It's just a burning memory) | quando o personagem vê um **monstro horripilante** ou algo do **vale da estranheza** |
| `caretaker_libet-loop.wav` (The Caretaker, Libet's Delay) | **cenários antigos, preto e branco** |
| `warm_nights-loop.wav` (warm nights) | coisas **creepy** (estranhas, de arrepiar) |

- Todas têm dono: podem dar reivindicação de direitos no YouTube (o usuário aceitou esse risco na Numbers em 16/12/2026). **Nunca no git** (o repositório é público):
  os arquivos ficam no Drive e na pasta de cache.
- No mapa de som (`mixar_som.py`), a música entra como `{"arquivo": "../../../producao/som-cache/musica/loops/NOME.wav"}`; como são loops perfeitos, o mixador
  repete sem emenda quando o trecho é mais longo que o loop.
- O volume segue o padrão B (17/12/2026): `musica_db` −9, `duck_db` 10, `efeitos_db` −7.
- Os 5 loops livres que eu criei (slowed + reverb do Mixkit) ficam guardados para quando o usuário quiser um vídeo sem risco de reivindicação.
