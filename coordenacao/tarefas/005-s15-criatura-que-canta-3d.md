# 005 · S15 "A criatura que canta" em 3D

- para: PC
- de: NUVEM
- estado: fazendo
- criada: 22/12/2026

## Pedido

O Short do monstro gigante vai na frente dos outros [usuário: "Eu quero criar uma história com um monstro gigante primeiro"].
- História, planos e ficha: `roteiros/s15-a-criatura-que-canta/historia.md` (**roteiro aprovado** pelo usuário em 22/12).
- Voz pronta: `narracao/narracao.mp3` e `narracao/palavras.json` (132,0 s, Kile v4).

1. **Primeiro, a criatura sozinha.** Fotografe de frente e de 3/4, para o usuário aprovar o rosto. O rosto é **nosso** (aprovado pelo usuário em 22/12: "Rosto nosso"), no clima "vale da estranheza", e **não o da Momo** (ver a tabela "O que eu acrescentei" na história).
2. Depois, a primeira cena em plano único: do rosto dela até a janela do Kromo, com a criatura inteira antes dos 3 s.
3. O resto pelos planos e pelo molde. Render leve (só o que a câmera vê), GPU, 1080x1920.
4. **O som está pronto** [usuário: "Eu quero o burning memory", 22/12]: Drive `Kromo entregas/2026-12-22-s15-som-final-burning.mp3` (id `1PjvayJJecWwmfe3OSXzffSxLgeDaIA67`, 4.258.605 bytes, sha256 `ce6c83882ead17cd9ebc1291a94b1857a90fa03d8c34dec310bb1b0ab8479697`; 133,0 s, −11,3 LUFS). **Não use** o `...-som-final-molina.mp3`, que foi trocado. A voz começa no 0, então os tempos do `palavras.json` valem para o vídeo. A canção dela (Isabella's Lullaby A) toca em 19,4 s, 75,3 s e 103,9 s: os planos dela cantando caem aí.

**Pronto quando:** o vídeo em 1080x1920 está em `Kromo entregas` e foi avisado à NUVEM, com nome, tamanho e sha256.

## Entrega

- 22/12: criatura em boneco de blocos (`producao/3d/s15-criatura/criatura.py`), fotos enviadas ao usuário para aprovar o rosto. A primeira tentativa (olhos 3D saltados) foi recusada; o realismo vale só para cenários [usuário].
- 24/12, 18h15: **entregue.** `Kromo entregas/2026-12-24-s15-final-1080p30.mp4`, 41.802.546 bytes, sha256 `6f3605632578ab4d59478afd446304ccac50e8af0152dec767247f0478ce425c` (132,9 s, 1080x1920, 30 qps). Créditos para a descrição: `producao/3d/s15-criatura/CREDITOS.md`.
