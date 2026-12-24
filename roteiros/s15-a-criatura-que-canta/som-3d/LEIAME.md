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

## A troca da música (24/12/2026)

- O 1º envio (https://youtu.be/20_SMLdGzFY) foi **bloqueado no mundo todo** pela reivindicação da Burning Memory [observado, print do usuário].
- [usuário: "Coloque a música seven weeks instrumental loop. Coloque a música da criatura mais alta e num ponto que ela a voz dela está fazendo alguma melodia"].
- `mapa-som-seven.json`: fundo 7 Weeks C (desde o `pos_s` 4,45, contínuo), `musica_db` 1,5 (fundo a −2,9 dB da voz). A canção entra **na melodia da voz**: o Demucs mostrou que a voz da Isabella começa aos 12 s da original (13,3 s na versão A) e fica quase sozinha até uns 28 s; a 1ª e a 2ª vez começam em 13,3 s e a 3ª em 22,2 s; 5 dB mais alta (+7 na crise); fundo −15 dB enquanto ela canta.
- A versão A foi refeita (o comando de 22/12 não ficou salvo): `ffmpeg -i isabella.mp4 -f lavfi -i "sine=f=49:d=400" -filter_complex "[0:a]asetrate=44100*0.9,aresample=48000,vibrato=f=0.5:d=0.25,aecho=0.8:0.6:180|430|950:0.4|0.3|0.2[c];[1:a]volume=0.03,aresample=48000[h];[c][h]amix=inputs=2:duration=first:normalize=0" -ac 2 isabella-A.wav`.
- Reenviado com o áudio trocado no vídeo final do PC (imagem copiada, sem novo render): https://youtu.be/uya2ZDBxsLs, agendado para 25/12 às 12h (`postagem-v2.json`). Testes que não foram usados: `mapa-som-warm/shame/torey.json`.
