# S15: a narração (22/12/2026, NUVEM)

- Voz "Kile - Jovem Roblox" (`YazSAF6k0vEUami9OEMw`), `eleven_v4`, `pt`, pela API com tempos (`with-timestamps`), sem Voice Changer e sem acelerar (regra de 18/12).
- `texto.txt` sai da `../historia.md`. `kile-v4-bruta.mp3` tem 132,4 s, e `alinhamento-bruto.json` traz o tempo de cada letra.
- `python3 -I ferramentas/pausas_elevenlabs.py PASTA "marcas"`: pausas de no máximo 0,15 s (0,45 s nas marcadas), −16 LUFS, 320 kbps.
- **Medido:** `narracao.mp3` tem 132,0 s, 462 palavras, 210 palavras por minuto. `palavras.json` está no formato do PC: `{"palavras": [[início, fim, "palavra"], ...]}`.
- Créditos da ElevenLabs: uns 2.358 caracteres.
