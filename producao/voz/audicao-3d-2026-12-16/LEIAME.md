# Audição: a voz nova do Kromo no 3D (16/12/2026)

Pedido do usuário: "Vamos mudar a voz do kromo também nesse novo modelo 3D" e "Mande modelos de vozes jovens rápidas do eleven v4. pode ser vozes
femininas também e pode ser em outros idiomas".

- Modelo `eleven_v4`, `language_code` pt, velocidade 1,1, o mesmo trecho do S04 (`texto.txt`, com a Ana). Nomes e códigos das vozes em `lista.txt`.
- 00 é a voz 3 de hoje, só para comparar. As 05 e 06 foram criadas por descrição (Voice Design) e salvas na conta como "Kromo 3D - criada A/B".
  A ElevenLabs recusou uma descrição com "boyish"/"kid" (não cria voz de criança) [observado].
- As da biblioteca pública (01-04, 07-11) funcionam direto pelo código, sem adicionar à conta [medido].
- Gasto: uns 2.389 créditos (12 amostras e 6 vozes criadas) [medido pela conta].
- Vídeo da audição: enviado ao usuário pelo chat (montado com `ferramentas/audicao_vozes.py lista.json`).
- Resposta do usuário: "Eu gostei do jeito que a voz 2 fala. Entonação, expressividade. Mas queria o timbre da voz 7 nela." [usuário]
- Feito: a gravação da voz 2 passou pelo Voice Changer (fala para fala) com a voz 7 (Keren): `m1-vc2` (eleven_voice_changer_v2), `m2-sts` e `m3-sts-fiel`
  (eleven_multilingual_sts_v2; a C com similaridade 1,0). Tom medido: voz 2 162 Hz, voz 7 267 Hz, misturas 258 a 275 Hz; a A varia mais (73 Hz, a mais expressiva) [medido].
  O tempo da fala fica igual ao da voz 2 (17,9 s). Vídeo `mistura-voz2-voz7.mp4` enviado ao usuário. Escolha: (a preencher).
