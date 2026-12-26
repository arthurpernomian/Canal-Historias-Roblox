# Identidade sonora do Kromo

Criada em 26/12/2026 [usuário: "Terceira identidade"]. É tudo o que se ouve: voz, música, efeitos, ambiente, silêncio e mixagem. O que é
estética da imagem está em `cerebro/identidade-visual.md`; a história e como ela aparece, em `cerebro/identidade-de-conteudo.md`.

**Os itens** e o método para medir cada um estão no catálogo (`cerebro/catalogo-de-identidade.md`, áreas S-A a S-F).

**Na Bíblia** é o Estudo B (`cerebro/biblia/Biblia_de_Producao_Audiovisual.md`), com 20 elementos e 18 efeitos.

## 1. As regras que já valem (decididas pelo usuário; datas no `DECISOES.md`)

### Voz e narração (S-A)
- **Modelo:** toda voz no **eleven_v4**, ou no modelo mais novo e mais humano, direto na voz escolhida, **sem Voice Changer e sem acelerar**
  (18/12/2026).
- **Voz do Kromo no 3D:** "Killua" (`2MC8tbiiH8EO6tQxvS7N`); a "Jovem - Roblox huss huss" fica guardada (17/12/2026). Outras vozes de
  personagem por história (ex.: "Kile - Jovem Roblox" no S11).
- **Velocidade:** a do Custki, umas 7 sílabas por segundo (16/12/2026). Medido em 26/12: o Kromo fala de 7,5 a 7,9 sílabas por segundo
  enquanto fala, igual às referências em português (parte 2).
- **A narração começa no primeiro frame** e quase não tem buracos: nas referências, a voz ocupa uns 85% do vídeo; no S18, uns 75%. Encurtar
  as pausas, sem acelerar a voz.
- **Créditos da ElevenLabs:** só para a narração.

### Música (S-B)
- **Fundo padrão:** o loop da **Numbers** (a parte que o Ryex usa), **sempre só o instrumental**, ou a **7 Weeks & 3 Days** na versão C,
  começando no `pos_s` 4,45 e mais alta (17/12, 23/12 e 24/12/2026). Regras em `cerebro/musicas-3d.md`.
- **Libet's Delay** para cenário antigo em preto e branco; **Warm Nights** para coisas creepy.
- **A Burning Memory está PROIBIDA:** bloqueou o S15 no mundo todo (24/12/2026).
- **Música com dono:** pode vir reivindicação. Short de mais de 1 min com reivindicação ativa fica bloqueado no mundo todo. Nunca no
  repositório.

### Efeitos, ambiente e mixagem (S-C a S-E)
- **Padrão B** (17/12/2026): `ferramentas/mixar_som.py` com `musica_db` −9, `duck_db` 10 e `efeitos_db` −7. A voz fica uns 14 dB
  acima do resto.
- **Efeitos presos às palavras** da narração (mapa de som em `roteiros/*/som-3d/`); efeitos do Mixkit (`producao/efeitos.json`).
- **Volume final:** −11 LUFS, teto de −1 dBTP.

## 2. A velocidade da fala, conferida em sílabas (correção de 26/12/2026)

[usuário: "A parte da quantidade de palavras por minuto, confira se está certo, porque ele fala em ingles e o kromo é em portugues"]

**O usuário tinha razão.** Comparar palavras por minuto entre inglês e português não vale, porque as palavras em português são mais longas.
Contando sílabas (aproximação feita pelas vogais) [medido]:

| | Sílabas por segundo, no vídeo inteiro | Sílabas por segundo, só enquanto fala |
|---|---|---|
| Referências em inglês (38) | 5,4 | 6,5 |
| Referências em português (5: Custki, Dusk, Leifrango, 2 TikToks) | 6,4 | 7,5 |
| Baseplate | 5,5 | — |
| **Kromo, S18** | **5,7** | **7,5** |
| **Kromo, S15** | **5,9** | **7,9** |

**O que isso quer dizer:**
- **Enquanto fala, o Kromo já está na velocidade das referências em português** (7,5 a 7,9 sílabas por segundo, contra 7,5). A fala não é
  lenta, e o "falar mais rápido" sai das propostas.
- A diferença pequena está nas **pausas**: no S18 a voz ocupa uns 75% do vídeo, contra uns 85% nas referências.
- Se for mexer em algo, é encurtar as pausas, não acelerar a voz. A voz também não pode ser acelerada, pela regra de 18/12.

## 3. Como manter
- Cada regra nova entra aqui e no `DECISOES.md`, com a data e as palavras do usuário.
- Medir de novo com o método do catálogo: `ferramentas/audio_faixas.py`, `transcrever_local.py` e `medir_voz.py`.
