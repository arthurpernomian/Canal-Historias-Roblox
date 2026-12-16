# S04 em 3D: o som (música, efeitos e mixagem) — 16/12/2026, NUVEM

Pedido: "Eu preciso de uma música no fundo que chame mais a atenção e efeitos sonoros mais chamativos. A parte do audio é extremamente importante...
eu queria colocar uma música no fundo que chama bastante a atenção igual as que o ryex coloca nos vídeos dele. os efeitos sonoros também" [usuário].
O usuário mandou um guia de áudio cinematográfico para testar; **não foi salvo no repositório** (pedido dele: "Não salve esse arquivo... Quero testar").
Este trabalho seguiu o guia (mapa de som por cena, assinatura sonora, tema recorrente, silêncio estratégico, eco, ducking, checklist).

- **`s04-som-completo.mp3`**: a trilha inteira (voz + música + efeitos), 153,3 s, **−11,5 LUFS** (Ryex: −10,3 a −11,9). A voz começa no segundo 0:
  os tempos do `narracao/03-kromo-3d/palavras.json` valem para o vídeo.
- **`mapa-som.json`**: o mapa (cada música e cada efeito preso a uma palavra). Mixar de novo: `python3 -I ferramentas/mixar_som.py roteiros/s04-preso-no-armario/som-3d/mapa-som.json SAIDA.mp3`
  (baixa músicas e efeitos para `producao/som-cache/`, fora do git).

## O som do Ryex [medido em r1, r3 e r7, do Drive; Demucs + classificador AudioSet (AST)]
- Música **sem bateria**, de teclado, órgão e sintetizador (o classificador ouve "theremin", órgão, teclado e um grave que zumbe), clara (ré maior em r1 e r7),
  72/144 ou 96/136 BPM; **constante e alta**: a faixa sem voz fica 0,7 a 3,6 dB **acima** da voz (inclui os efeitos).
- Efeitos de sino, plim, vidro e pancada; volume final −10 a −12 LUFS. Não deu para "ouvir" com um modelo de áudio (a OpenAI está sem créditos).

## O que foi feito
- **Músicas** (Kevin MacLeod, CC BY 4.0, o compositor já usado no canal; o crédito vai na descrição), uma por virada da história:
  | Trecho (palavras) | Música | Por quê |
  |---|---|---|
  | 0 a "Clec" | Pixel Peeker Polka - faster | abertura engraçada e rápida; **corta seco no "Clec"** (silêncio) |
  | escola apagou a "Hora dez" | Comfortable Mystery 4 | trancados: mistério de teclado (o timbre mais perto do Ryex) |
  | 3 da manhã a "Era o Turbinho" | Bump in the Night | medo; corta seco antes da revelação |
  | Turbinho a "parou de brigar" | Scheming Weasel faster | alívio cômico |
  | "parou de brigar" a "foi aí que ela viu" | Dreamy Flashback | **tema do Kromo e da Ana**, 1ª vez, interrompido pela descoberta |
  | "Quem tira a porta" a "Domingo" | Merry Go | livres: festa |
  | as estrelas | Dreamy Flashback | o tema volta e se completa |
  | "Segunda, seis da manhã" a "Naquele dia" | Run Amok | a fuga |
  | a volta para casa | Merry Go (baixa) | para antes do "Normal" (silêncio) |
  | depois do "Normal" | Pixel Peeker Polka | o tema da abertura fecha o vídeo |
- **81 efeitos do Mixkit** (licença grátis, aprovada), a cada ~1,9 s: impacto de cinema na abertura, pum, boing, martelo, placar de fliperama, trombone,
  pulo, balões, tique-taque, disco arranhado no "Calma:", piano de falha, chave e cadeado no "Clec", interruptor, alarme, drone, **um sino de relógio
  em todo "Hora..."** (assinatura sonora do contador), bola de basquete, batidas na porta, coração acelerado, robô, risada, harpa, coral nos desenhos,
  riser até as "dobradiças" e impacto épico, fase completa, forno, deslizada de meia, despertador, fritura no "frito", balões, fantasma, ronco, "empate"
  de videogame e vinheta no fim. **Eco** na voz em "a gente gritou socorro" (o eco gritou junto).
- **Mixagem:** música −5 dB em relação à voz, abaixando 4 dB enquanto a voz fala e voltando nas brechas; efeitos pelo pico; −11 LUFS e teto −1 dBTP.
  Medido: música −7,2 dB e efeitos −7,9 dB em relação à voz (média).
- **Conferência:** a transcrição da trilha mixada ficou **99% igual** à da voz sozinha: a música e os efeitos não encobrem palavras [medido].
  Não ouvi (não consigo): o ouvido do usuário decide.

## Versão 3 (16/12/2026): efeito do começo e músicas conhecidas
- O usuário: "Bem no começo tem um efeito sonoro. quero que substitua ele por um mais curto e mais fino tipo o som do minecraft xp. Quero que troque a
  música de fundo por uma mais conhecida" [usuário].
- Começo: no lugar do impacto de cinema (2,5 s), o "Space coin win notification" do Mixkit (271): **0,16 s, nota limpa em 1.567 Hz** [medido], o mais
  parecido com o XP do Minecraft entre 16 testados. O som do próprio Minecraft não pode (tem dono) [minha escolha].
- Músicas trocadas pelas **mais conhecidas do Kevin MacLeod** (as de vídeo engraçado do YouTube; CC BY 4.0, sem risco de direitos):
  abertura **Monkeys Spinning Monkeys**; trancados **Investigations**; 3 da manhã **Sneaky Snitch**; Turbinho **Fluffing a Duck**; Kromo e Ana **Carefree**;
  livres **Run Amok**; a fuga **Hall of the Mountain King** (Na gruta do rei da montanha); o fim volta para a Monkeys Spinning Monkeys.
- Música −3 dB no mapa (medida: −7,0 dB em relação à voz, igual à versão anterior); −11,5 LUFS; transcrição 99% igual à voz sozinha [medido].
- Não usei música famosa com dono (pop, funk, trilha de jogo): o YouTube bloquearia ou tiraria o dinheiro do vídeo [minha escolha]. Opção a testar se ele quiser
  algo mais "gamer": músicas da NCS (NoCopyrightSounds), livres para YouTube com crédito.

## Versão 4 (16/12/2026): de volta à 1ª, plim mais alto, "Numbers" no começo
- O usuário: "O primeiro modelo de som que você me mandou está muito bom, só queria trocar a primeira música que aparece nele por outra. E o efeito sonoro
  que eu comentei do começo ficou bom o que você trocou, mas quero ele mais alto. Na música do começo coloque a mesma música que o cutski e o Ryex usam",
  "A música é Numbers" e "tire o áudio da pessoa falando, quero só a música de fundo da música" [usuário].
- Feito: as músicas da versão 2 de volta; o plim 271 ficou **6 dB mais alto** (de −4 para +2 no mapa). O `s04-som-completo.mp3` é esta versão, ainda com a
  Pixel Peeker Polka no começo, **guardando a vaga**.
- A música: o Shazam reconheceu nos Shorts r1 e r7 do Ryex **"Numbers", do TEMPOREX** (no r3, "Fallen Down (Slowed/Reverb)", AmazedPSN) [medido].
  É uma música lançada nas plataformas (álbum "Numbers", 2:07), **com dono**: não achei licença livre. Usar no vídeo pode dar reivindicação de direitos
  autorais no YouTube (o dinheiro do vídeo vai para o dono, ou o vídeo fica bloqueado em alguns lugares). Não tirei a música do vídeo do Ryex (seria copiar o
  áudio do vídeo dele, com os efeitos dele junto) [minha escolha].
- Para pôr: o usuário manda o arquivo da música; o Demucs tira a voz de quem canta (fica só a batida); entra no mapa como `"numbers": {"arquivo": ...}` no
  lugar da `polka` do 1º trecho (o `mixar_som.py` já aceita arquivo local, fora do git).

## Versão 5, a final (16/12/2026): Numbers no começo
- O usuário: "Eu aceito o risco"; "Está no Drive. Crie uma pasta para eu mandar músicas também. Está no canal histórias roblox" [usuário].
- A música veio do Drive (`Canais/Histórias Roblox`, "TEMPOREX - Numbers (Lyrics)...mp4"). O Demucs tirou a voz (na original, canto até uns 55 s; depois só
  batida); o classificador não acha canto na batida que ficou [medido]. Entra do segundo **10,26** da música, o mesmo ponto em que o Ryex começa (achado pela
  comparação de acordes, semelhança 0,88), e vai até o "Clec". O resto é a versão 4 (plim alto; o fim continua com a Pixel Peeker Polka).
- Resultado: 153,3 s, −11,5 LUFS, música −8,3 dB em relação à voz; transcrição 98,7% igual à voz sozinha [medido].
- **Fora do git** (o repositório é público e a música tem dono): o arquivo final está no Drive, `Kromo entregas/2026-12-16-s04-3d-som-final-numbers.mp3`
  (ID `13SZjIUtUftFJAHHZCTW2RrE6ZbcPdbll`). A batida fica só em `producao/som-cache/musica/numbers-sem-voz.wav` (fora do git); para mixar de novo,
  baixar o vídeo do Drive e passar no Demucs (`python3 -m demucs -n htdemucs --two-stems=vocals`). O `s04-som-completo.mp3` do git é a versão 4.
- Pasta nova para o usuário mandar músicas: Drive `Canais/Histórias Roblox/Músicas` (ID `1y9U3R01ZGM2UIM_g3ID0xWcc0gBAesVj`).

## Versão 6 (16/12/2026): Numbers mais alta e músicas livres no mesmo estilo
- O usuário: "Procure músicas livres no mesmo estilo também. Deixe a música Numbers mais alta no começo. Uns 40% mais alta" [usuário].
- Numbers **+3 dB** (40% a mais de volume) no 1º trecho. Com isso o "Às cinco" sumiu debaixo dela (a transcrição ouvia "Assim que"; já acontecia de leve na v5):
  o tique-taque saiu de cima da palavra e a música abaixa 8 dB só em volta dela (`"baixas"` no mapa; o `mixar_som.py` aceita isso agora).
  Transcrição: **99,3% igual à voz sozinha** [medido]. Arquivo no Drive: `Kromo entregas/2026-12-16-s04-3d-som-final-numbers-v6.mp3` (ID `1Urx1Gi8a7A0jo7goEVSbJqCFTKIuToxj`).
- O estilo da Numbers [medido]: batida de 94 BPM, órgão eletrônico, sintetizador e teclado, grave forte (43% da energia abaixo de 150 Hz), quase sem agudo.
- Músicas livres parecidas (49 do Mixkit de hip-hop e trap + 44 do Kevin MacLeod, comparadas pelo classificador AST, pelo andamento e pelo grave):
  1 **Hip Hop 03** (Lily J, 94 BPM; https://assets.mixkit.co/music/739/739.mp3), 2 **Smooth Grooves** (Ahjay Stelino, 99 BPM; .../101/101.mp3),
  3 **Remember Me** (Arulo, 75 BPM; .../375/375.mp3), 4 **Pop 07** (Grigoriy Nuzhny, 89 BPM; .../699/699.mp3), 5 **Lean and Pills** (Arulo, 75 BPM; .../408/408.mp3).
  Licença do Mixkit: grátis no YouTube, sem crédito obrigatório. Audição (Numbers primeiro, depois as 5) enviada ao usuário: `musicas-livres-estilo-numbers.mp4`.
