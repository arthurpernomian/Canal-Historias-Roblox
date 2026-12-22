# S15: o som

- **A canção da criatura** [usuário, 22/12/2026: "use a canção isabella lubally, mas deixe um pouco mais assustadora"]: a "Isabella's Lullaby" (Drive `Músicas`, id `1sxuMJbYGXeRC8hN8gD-eTVXRvrAGRFOm`). A cópia de trabalho fica em `producao/som-cache/musica/isabella.wav`, fora do git.
  - **A** (mais leve): `asetrate` 0,9 (mais grave e lenta), vibrato 0,5 Hz, eco 180/430/950 ms e um zumbido grave de 49 Hz.
  - **B** (mais assustadora): `asetrate` 0,84, vibrato mais largo, eco longo até 2,1 s, um "fantasma" invertido por baixo e um zumbido de 41 Hz.
  - Os comandos ffmpeg estão no histórico desta pasta (commit de 22/12). As duas versões foram mandadas ao usuário para ele escolher.
  - **Aviso:** a música tem dono, então pode vir reivindicação de direitos autorais no YouTube, como pode acontecer com a "Hey Kids" no S11.
- `cancao.py` / `cancao-criatura.mp3`: a melodia nossa, feita por código. Foi **substituída** pela Isabella's Lullaby e fica guardada.

## Os dois testes de fundo (22/12/2026)

[usuário: "Como música de fundo quero testar duas. Molina e its just a burning memory. Use a versão A da canção. Quando o monstro cantar coloque não demore com a música, toque o trecho que começa lá pelos 28 segundos"]
- `mapa-som-molina.json`: só o instrumental da Molina (Demucs `htdemucs`, como no S11), a partir dos 30 s. Fundo medido a −4,2 dB da voz.
- `mapa-som-burning.json`: o loop da Burning Memory (Drive `Músicas/Loops`). Fundo medido a −3,2 dB da voz.
- **A canção (versão A, a partir dos 28 s)** entra direto, sem introdução, toda vez que ela canta, com o fundo 10 dB mais baixo:
  - em "de noite, ela canta… ela anda" (palavras 64–72);
  - na crise: alta (+3 dB) de "a canção ficou alta" até "pararam de remar"; depois mais baixa, e **corta seco** no "Eu cantei";
  - em "quando ela começou a cantar": some aos poucos enquanto a ilha canta de volta (até "a ilha inteira").
- Efeitos do Mixkit: ondas, tranca, um grave a cada dia que ela chega mais perto, vento, pulo e nado, barco, gaivotas de manhã, mar calmo e grilos.
- Os dois saem com 133,0 s e −11,3 a −11,4 LUFS. Mixar: `python3 -I ferramentas/mixar_som.py roteiros/s15-a-criatura-que-canta/som-3d/mapa-som-NOME.json SAIDA.mp3`. As músicas ficam em `producao/som-cache/musica/` (fora do git; numa máquina nova, baixar do Drive e refazer o instrumental e a versão A).
