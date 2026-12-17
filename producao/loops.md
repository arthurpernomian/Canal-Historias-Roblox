# Loops perfeitos de música (17/12/2026, NUVEM)

Pedido: "Crie loopings perfeitos de música. A música numbers que fica legal nos vídeos é assim e um outro canal que tem um video no drive 'minha vida em 3D'
também. Crie no estilo desses dois canais e mande para eu ouvir e procure na internet também" [usuário].

## O estilo [medido]
- **"Sua Vida em 3D"** (a pasta do Drive; o vídeo "Como acertar um black flash!"): o Shazam reconhece **"S0N6F0RMYD34TH (Ultra Slowed)"**, de STAKILLAZ &
  DISGRACEMODE (phonk bem desacelerado).
- **A pasta Músicas** do usuário (Drive, `Canais/Histórias Roblox/Músicas`): Numbers (TEMPOREX), Comfort Chain e Six Forty Seven (Instupendo), It's just a burning
  memory e Libet's Delay (The Caretaker), warm nights e "7 weeks & 3 days" (slowed + reverb). Em comum: **lentas, quentes e abafadas** (quase nada acima de
  4 kHz; a Numbers tem 0,9%, as outras 0%), teclado, órgão, vibrafone, cordas antigas; clima nostálgico de "slowed + reverb". **Todas têm dono.**

## As ferramentas
- `ferramentas/loop_perfeito.py ENTRADA SAIDA.wav [--min 20 --max 45 --de S --ate S --demo X.mp3]`: acha o trecho de compassos inteiros cujo fim "continua"
  igual ao começo, corta na batida e emenda com 80 ms de cruzamento. Mede a emenda contra as batidas de dentro do loop (abaixo da batida mais forte = não se
  percebe). Guardar em **WAV**: o mp3 põe um silêncio no começo e estraga a emenda.
- `ferramentas/slowed_reverb.py ENTRADA SAIDA.wav [--vel 0.85 --reverb 0.35]`: cria a versão slowed + reverb (mais lenta e mais grave junto, sala grande, sem
  agudo acima de uns 5 kHz). Só em música livre.

## A internet [observado, 17/12/2026]
- O Pixabay (a maior biblioteca grátis) bloqueia o acesso automático; entrar pelo navegador foi recusado pela segurança da sessão. Uppbeat pede conta. Epidemic,
  Artlist, TunePocket e Melody Loops são pagos (e os de Content ID dão reivindicação). Sobra o **Mixkit** (grátis, sem crédito) e o **Kevin MacLeod** (CC BY).
- Das 67 músicas de ambiente e tristes do Mixkit e das 93 de antes, as mais parecidas com a pasta (classificador AST) foram Torey, Yoga Song, Shame, Romantic 04 e
  Hip Hop 03: viraram as 5 "criadas" (slowed + reverb + loop).

## Os loops (Drive: `Canais/Histórias Roblox/Músicas/Loops`, ID `1LDfwusF_NxgCTwEs7pjXkfpKXbCbaIcg`)

| Arquivo | Origem | Trecho, andamento e emenda [medido] | ID no Drive |
|---|---|---|---|
| `numbers-loop.wav` | da pasta Músicas (tem dono) | 85,7–106,1 s (20,4 s), 96 BPM, emenda 0,94 | `1GgnWgRIwnTxKasU6fcXzyn8xCZecz3YH` |
| `numbers-gancho-loop.wav` | da pasta Músicas (tem dono) | 28,2–48,7 s (20,4 s), a parte do começo, emenda 1,17 | `1aa6-1yrgRPM4onOZSizlzqVI0JqMi_vn` |
| `comfort_chain-loop.wav` | da pasta Músicas (tem dono) | 103,2–138,1 s (34,9 s), 112 BPM, emenda 1,65 (batida mais forte 2,44) | `1Mxnl3umG1re1BnLoa9XYm74GUWq16jwq` |
| `six_forty_seven-loop.wav` | da pasta Músicas (tem dono) | 17,4–39,2 s (21,8 s), 66 BPM, emenda 1,75 (batida mais forte 1,67: no limite) | `19GRrZC6QXr4RUfqI-jkmAqJ2tQVgGBfd` |
| `caretaker_burning-loop.wav` | da pasta Músicas (tem dono) | 91,6–135,6 s (44,0 s), emenda 1,41 | `1lATHgIzTJRA_k58-inBXmcI6_qG_DpzJ` |
| `caretaker_libet-loop.wav` | da pasta Músicas (tem dono) | 117,5–137,9 s (20,4 s), emenda 0,76 | `1nu5xJXMC_vYkfF-DgkI15bY0Faag_qeG` |
| `warm_nights-loop.wav` | da pasta Músicas (tem dono) | 43,1–75,1 s (32,0 s), emenda 5,06 (batida mais forte 5,22) | `1kxfRBbu3d00L0irSf0ORV9oOCF-yw90s` |
| `seven_weeks-loop.wav` | da pasta Músicas (tem dono) | 114,6–155,0 s (40,4 s), emenda 1,52 | `127Ko_5jhD_HXytr2FUSmqpRY41sE8vaf` |
| `livre-Torey-slowed-loop.wav` | livre (Mixkit, feita por mim) | 30,3 s, emenda 1,53 | `1Aa7W0HJIwvJI7s9Pz3suymVQoo4VsOvK` |
| `livre-Yoga_Song-slowed-loop.wav` | livre (Mixkit, feita por mim) | 36,6 s, emenda 1,61 | `1QpbtOJwYHB3BxH-S_xqVp7gmH-2x_QZc` |
| `livre-Shame-slowed-loop.wav` | livre (Mixkit, feita por mim) | 42,4 s, emenda 1,13 | `1zP9WiJuatFACKV-6LrWdji0MpfcfFe7Y` |
| `livre-Romantic_04-slowed-loop.wav` | livre (Mixkit, feita por mim) | 41,1 s, emenda 2,06 (batida mais forte 2,88) | `1KcwEU3Qd0Mv2lO-BdNTLM-AMbOBdY38q` |
| `livre-Hip_Hop_03-slowed-loop.wav` | livre (Mixkit, feita por mim) | 24,0 s, emenda 0,93 | `1mZTeQw_Wq_mThUK_XMzR6qrGasKaoYlg` |

Escolha do usuário (17/12/2026): ver `cerebro/musicas-3d.md`.

Audição enviada ao usuário: `LOOPS-perfeitos-audicao.mp4` (10 s antes e 10 s depois de cada emenda).
