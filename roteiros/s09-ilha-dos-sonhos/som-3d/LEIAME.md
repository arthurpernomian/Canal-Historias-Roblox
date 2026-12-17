# S09 em 3D: o som (16/12/2026, NUVEM)

- **`s09-som-completo.mp3`**: voz + música + efeitos, 128,7 s, −11,6 LUFS. A voz começa no 0 (tempos do `narracao/01-kromo-3d/palavras.json`).
- **`mapa-som.json`**: o mapa, no mesmo jeito do S04 aprovado (versão 6): 61 efeitos presos às palavras (pela palavra escrita, não pela posição), música
  −5 dB, a de abertura +3 dB, −11 LUFS. Mixar: `python3 -I ferramentas/mixar_som.py roteiros/s09-ilha-dos-sonhos/som-3d/mapa-som.json SAIDA.mp3`.
- **Música** [minha escolha]: abertura **"Hip Hop 03"** (Mixkit, a livre mais parecida com a Numbers, sem risco de reivindicação), as vidas e o tema de casa
  **Dreamy Flashback**, a fuga **Run Amok**, a dúvida e o Tito **Comfortable Mystery 4**, a ilha dando sono **Scheming Weasel faster**, o fim **Merry Go**; a
  abertura volta depois da última palavra. **Assinaturas:** o plim curto do começo (o mesmo do S04) e um "plim de vida" a cada VIDA nova; a rosquinha
  crocante em toda mordida; sino de arrepio no fim.
- Conferência: transcrição 99,2% igual à voz sozinha [medido]. Não ouvi.
- **Padrão B (17/12/2026):** "Deixa. mude para o padrão B. Musica mais baixa" [usuário]. Remixado com a medida do S04 aprovado: `musica_db` −9, `duck_db` 10, `efeitos_db` −7 (música e efeitos uns 17 dB abaixo da voz cada um, uns 14 dB somados) [medido].
- **Versão com a 7 Weeks (17/12/2026):** "Aplica no S09 do labirinto e depois pode deixar o numbers nos outros" [usuário]: a música de abertura (Hip Hop 03)
  virou o loop da **7 Weeks & 3 Days, versão C** (`seven_weeks-acelerada-C-loop.wav`); o resto igual, no padrão B. Transcrição igual à voz sozinha [medido].
  Como a música tem dono, a trilha **saiu do git** e está no Drive: `Kromo entregas/2026-12-17-s09-som-7weeks.mp3` (ID `10NJN6SNWgQoUx3aTrqLKamjTKz0PIv3X`). Para mixar de novo, precisa do loop em
  `producao/som-cache/musica/loops/` (está no Drive, `Músicas/Loops`).
- **Final (17/12/2026): voz "Jovem - Roblox huss huss" (do PC, `narracao/02-kromo-huss/`) + abertura com a 7 Weeks (versão C), padrão B.** Drive `Kromo entregas/2026-12-17-s09-som-voz-huss-7weeks.mp3`. As versões "som-7weeks" sem "voz-huss" ficaram com a voz antiga: não usar.
