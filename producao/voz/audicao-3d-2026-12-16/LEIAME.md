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

## Teste com a voz do usuário (16/12/2026)

- Pedido: "Quero que faça o teste colocando a minha voz Arthur jovem 02 na entonação e expressividade da voz 2" [usuário].
- A voz 2 passou pelo Voice Changer com a "Arthur jovem 02" (`y5jlc4QZgxwZaDDpHwNa`, clonada pelo usuário): `a1-vc2` (A), `a2-sts` (B), `a3-sts-fiel` (C);
  `a0-arthur-direto` é a voz dele lendo o texto direto no v4, para comparar. Tom medido: Arthur direto 217 Hz; A 220 Hz e a mais expressiva (variação 75),
  B 209 Hz (33), C 210 Hz (45); voz 2 162 Hz (37) [medido]. Vídeo `mistura-voz2-arthur.mp4` enviado ao usuário. Escolha: (a preencher).

## Correção: a numeração (16/12/2026)

- **Erro meu:** o vídeo da audição numera de 1 a 12 (VOZ 1 = `00-atual-voz3`), mas no chat eu contei de 0. O usuário corrigiu: "Está errado. Aquela não é a voz 2.
  A voz 2 é a do Matheus" [usuário]. Então, na fala do usuário: **voz 2 = Matheus** (`01-matheus`) e **voz 7 = Criada B** (`06-criada-b`).
  Os testes `m1`-`m3` (Lax + Keren) e `a1`-`a3` (Lax + Arthur) ficaram com as vozes erradas: guardados só para registro.
- **Regra daqui para frente [minha escolha]:** em audição, o número que falo ao usuário é o que aparece na tela (o arquivo leva o mesmo número).
- Refeito com o Matheus: `mb1`-`mb3` (jeito da voz 2 + timbre da Criada B) e `ma1`-`ma3` (jeito da voz 2 + Arthur jovem 02); A = Voice Changer v2,
  B = v1, C = v1 mais fiel ao timbre. Tom medido: Matheus 222 Hz (variação 51), Criada B 285 Hz; 7A 311 Hz (78), 7B 277 Hz (63), 7C 322 Hz (62);
  Arthur direto 217 Hz; Arthur A 229 Hz (65), B 213 Hz (42), C 212 Hz (37) [medido]. Vídeo `misturas-voz2-matheus.mp4` (9 telas, com o nome escrito em cada uma). Escolha: (a preencher).

## Versão única com a voz do usuário (16/12/2026)

- Pedido: "Faz um só na minha voz; Arthur jovem 02, mas deixe o som mais nítido. Parece estar meio chiado. Deixe um pouco mais rápido também" [usuário].
- Receita (`arthur-final.mp3`, 15,3 s):
  1. Matheus no eleven_v4 com velocidade 1,2 (`matheus-1.2.mp3`; o v4 quase não acelerou: 17,4 → 17,2 s [medido]).
  2. Voice Changer v2 (`eleven_voice_changer_v2`) para a Arthur jovem 02 (`arthur-rapido-cru.mp3`).
  3. ffmpeg: `atempo=1.12,highpass=f=70,afftdn=nr=12:nf=-45,equalizer=f=10000:t=o:w=1.2:g=-7,equalizer=f=7000:t=o:w=0.8:g=2,equalizer=f=3200:t=o:w=1:g=3,equalizer=f=160:t=o:w=1:g=3,deesser=i=0.4,loudnorm=I=-16:TP=-1.5:LRA=11`.
- O chiado [medido com `medir_chiado.py`]: não era ruído nas pausas (piso −57 dB), e sim um excesso de agudos entre 8 e 12 kHz na voz trocada (−29 dB, acima dos −32 de 6 a 8 kHz;
  no Matheus os agudos caem de forma suave). Depois do tratamento: 6-8 kHz −35 e 8-12 kHz −35 (sem o pico); presença (2,5-4 kHz) de −19 para −17 dB; 12% mais rápida.
- Situação: enviada ao usuário para ouvir. Se aprovar, é a receita da voz do Kromo 3D.

## O tratamento refeito (16/12/2026)

- O usuário: "Ficou ruim o áudio que você me mandou. Só faz um tratamento do áudio de forma que ele saia mais limpo e nítido. Assim está abafado o som" [usuário].
- O erro: o `arthur-final` cortou demais os agudos (−7 dB em 10 kHz e o de-esser): 4 a 12 kHz caíram para −29/−35/−35 dB, mais escuro que a própria voz crua.
  **Lição [minha escolha]:** não cortar agudos para tirar chiado; igualar o equilíbrio ao de uma voz que soa limpa (o Matheus) e conferir por faixas (`bandas.py`).
- Novo: `arthur-limpo.mp3`, do mesmo `arthur-rapido-cru.mp3`, com o filtro de `filtro-limpo.txt` (mais corpo em 140 Hz, menos embolado em 350 Hz, agudos de 5 a 8 kHz
  de volta, só −3 dB estreito em 10,5 kHz, redução de ruído leve, 12% mais rápida). Faixas (0-300 Hz até 12 kHz+): Matheus −5 −3 −8 −22 −25 −25 −28 −43;
  limpo −10 −2 −8 −16 −23 −26 −27 −41 [medido]. Enviado ao usuário.

## Mistura Arthur B mais rápida (16/12/2026)

- Pedido: "Gere mais um áudio mistura Arthur B um pouco mais rápido" [usuário].
- `arthur-b-rapido.mp3`: a `ma2.mp3` (jeito do Matheus + Arthur jovem 02, `eleven_multilingual_sts_v2`) com `atempo=1.1` (10% mais rápida, mesma altura) e
  volume igualado (`loudnorm=I=-16`); sem equalizador, igual à que o usuário ouviu no vídeo. 17,4 → 15,8 s [medido]. Enviado ao usuário.

## Mistura Arthur B na velocidade do Custki (16/12/2026)

- Pedido: "Adeque na mesma velocidade de fala do Cutski. Me mande para eu escutar" [usuário].
- Medida (`ferramentas/medir_voz.py`, a mesma da análise do Custki, `analises/01-custki-.../voz/medidas.txt`): Custki 6,99 sílabas por segundo de fala, 237 palavras
  por minuto, quase sem pausa (0,6 pausa de 0,25 s ou mais por minuto). Tempos das palavras: forced alignment da ElevenLabs.
- A `arthur-b-rapido` media 6,8 sílabas por segundo com 11,5 pausas por minuto (até 0,48 s). Feito: pausas entre palavras cortadas para no máximo 0,2 s
  (5 pausas) e `atempo` 1,028 × 1,039 (mesma altura de voz); volume igualado. Resultado `arthur-b-custki.mp3`, 14,4 s: **6,99 sílabas por segundo**,
  nenhuma pausa de 0,25 s ou mais [medido]. Dá 267 palavras por minuto, contra 237 do Custki: com a mesma velocidade de fala, o número de palavras muda com o
  tamanho das palavras do texto. Tempos das palavras em `custki2-palavras.json`. Enviado ao usuário.
