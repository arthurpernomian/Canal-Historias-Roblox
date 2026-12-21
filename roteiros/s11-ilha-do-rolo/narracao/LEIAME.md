# S11: a narração (18/12/2026, PC)

- Pedido: "quero que faça com a voz jovem roblox huss huss" [usuário].
- **Receita:**
  1. O texto (`texto.txt`, da `../historia.md`) foi gerado pelo Matheus (`36rVQA1AOIPwpA3Hg1tC`), no `eleven_v4`, em `pt`. O flow do MCP não aceita velocidade, por isso a fala sai a 1,0.
  2. Voice Changer `eleven_multilingual_sts_v2` para a "Jovem - Roblox huss huss" (`OnEwwz38XcjRkhNk4du3`). Resultado: `huss-bruta.mp3`, com 146,3 s.
  3. `preparar.py huss-bruta.mp3 1.25` faz quatro coisas:
     - acelera para o ritmo do canal com `atempo` 1,25;
     - tira os tempos de cada palavra com o faster-whisper;
     - encurta as pausas para no máximo 0,2 s. A exceção são as pausas marcadas no roteiro (panqueca, ronca, "também não", bateria dele, centímetro, dormindo), que ficam com até 0,6 s;
     - normaliza o volume para −16 LUFS.
- **Medido:** `narracao.mp3` tem 116,2 s, 441 palavras e 228 palavras por minuto. `palavras.json` está no formato do PC: `{"palavras": [[início, fim, "palavra"], ...]}`.
- **Créditos da ElevenLabs:** uns 2.380 (1.161 da fala e 1.219 da troca de voz).
- **Ouvido do usuário:** pendente. Os 21 primeiros segundos foram enviados em 18/12.

## Versão Kile (18/12/2026), a que vale agora

- Pedido: "use a voz kile - jovem roblox. Faça duas versões. Use a música numbers de fundo e outra que eu coloquei no drive molina" [usuário].
- **Receita:** a mesma fala do Matheus passou pelo Voice Changer para a "Kile - Jovem Roblox" (`YazSAF6k0vEUami9OEMw`). O resultado é `kile-bruta.mp3`.
- **Ajuste:** `preparar.py kile-bruta.mp3 1.25 huss-bruta.mp3 kile`. Ele tira os tempos e os cortes da gravação huss.
- **Resultado:** `kile/narracao.mp3` e `kile/palavras.json`, com os mesmos tempos da huss (diferença medida: 0,0 s). Os quadros servem para as duas vozes.
- **Créditos:** mais uns 1.219.
- **A huss continua guardada** na raiz desta pasta.

## Versão Kile no v4 (18/12/2026), a que vale agora

- Pedido: "o audio que você gerou está ruim. use o modelo v4" e "na melhor qualidade" [usuário].
- **Receita:** o texto foi gerado direto na voz "Kile - Jovem Roblox" (`YazSAF6k0vEUami9OEMw`), no `eleven_v4`, em `pt`, sem Voice Changer. O resultado é `kile-v4-bruta.mp3`.
  O flow do MCP só sai em mp3 de 128 kbps: não aceita outro formato.
- **Ajuste:** `PAUSA=0.3 preparar.py kile-v4-bruta.mp3 1.0 kile-v4-bruta.mp3 kile-v4`. Não acelera a fala, para não perder qualidade; só corta pausas maiores que 0,3 s (2 foram cortadas). Sai em 320 kbps.
- **Medido:** 133,3 s, 441 palavras, 199 palavras por minuto (entre o Leviathan, com 186, e o S09, com 232).
- **Os planos:** foram escritos nos tempos da huss. O `T()` do `historia.py` leva cada tempo para esta voz, palavra por palavra.
- **Créditos:** mais uns 1.161.
