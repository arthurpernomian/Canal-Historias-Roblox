# S17: a narração (23/12/2026, PC)

- Feita pelo PC, como no S16, porque a NUVEM ainda não tinha mandado.
- Voz "Kile - Jovem Roblox" (`YazSAF6k0vEUami9OEMw`), `eleven_v4`, pelo conector da ElevenLabs, sem Voice Changer e sem acelerar (regra de 18/12). Texto: `../historia.md`.
- `kile-v4-bruta.mp3`: 78,2 s, como saiu. Tempos das palavras no PC com faster-whisper (large-v3-turbo, na placa), sem `initial_prompt` (com ele o
  whisper inventava frases repetidas), conferido com o texto.
- `narracao.mp3`: pausas de no máximo 0,15 s, e de 0,45 s nos pontos [pausa] (com silêncio a mais onde a voz veio curta); −16 LUFS, 320 kbps;
  78,9 s. `palavras.json` no formato do PC. Refazer: `python preparar.py kile-v4-bruta.mp3` (Python do kromo3d-venv).
- Créditos da ElevenLabs: 703.
