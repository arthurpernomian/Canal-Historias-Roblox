# S04 em 3D: a narração com a voz nova do Kromo (16/12/2026)

Pedido: "Quero que refaça antes o shorts do preso no armário com a minha crush. Use essa voz" [usuário], sobre a mistura Arthur B na velocidade do Custki
(`producao/voz/audicao-3d-2026-12-16/`).

- **`narracao.mp3`**: 151,0 s (a antiga tinha 223,4 s). **`palavras.json`**: o tempo de cada uma das 602 palavras, no formato do PC (`{"palavras": [[início, fim, "palavra"], ...]}`); o mesmo no formato do `medir_voz.py` em `palavras-elevenlabs.json` (forced alignment da ElevenLabs).
- Texto (`texto.txt`): o do S04 com a Ana no lugar da Nina ("Ana mora do outro lado do muro da minha casa.", sem o "A", como o PC fez; "a mãe da Ana também").
- Receita da voz do Kromo 3D:
  1. Matheus (`36rVQA1AOIPwpA3Hg1tC`, biblioteca da ElevenLabs), `eleven_v4`, `language_code` pt, velocidade 1,1 (`gerar.py`; 178 s).
  2. Voice Changer `eleven_multilingual_sts_v2` para a Arthur jovem 02 (`y5jlc4QZgxwZaDDpHwNa`, a voz clonada do usuário), sem ajustes.
  3. `custki.py`: `atempo` 1,16 (mesma altura de voz) e pausas entre palavras de no máximo 0,2 s (64 pausas encurtadas); depois `loudnorm=I=-16:TP=-1.5:LRA=11`.
- Medido (`ferramentas/medir_voz.py`): **239 palavras por minuto, 6,97 sílabas por segundo, 0,4 pausa por minuto** (Custki: 237; 6,99; 0,6).
- Conferido pela transcrição (`transcricao.txt`, scribe_v1): 95% igual; as diferenças são números escritos em algarismos e "trollagem"; só o "o" de
  "o meu caderno" parece ter sumido [medido]. Ouvido do usuário: pendente.
- Créditos: uns 6.200 nesta narração (voz, troca de voz, alinhamentos e transcrição) [medido pela conta].
