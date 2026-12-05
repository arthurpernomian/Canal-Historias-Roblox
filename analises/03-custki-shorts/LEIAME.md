# Os Shorts de história do Custki: os 3 Cs e o modelo de Short

Pedido do usuário (04/12/2026): "Use todo o nosso passo a passo desenvolvido
nesse projeto para fazer a desconstrução completa e análise de todos os
elementos dos shorts" e "Estude shorts como shorts e vídeo longo como vídeo
longo".

Fonte: a coletânea de 63 Shorts de história do Custki em português, na pasta
"Short Cutski" do Drive do usuário (7.619 s, 720p, deitada com o Short no
meio; recortado em pé para 404 x 720).

Legenda: **[observado]**, **[deduzido]**, **[chute]**, **[proposta]**.

## O que tem aqui

| Arquivo | O quê |
|---|---|
| `historias.csv` | Os 63 Shorts: título, início e fim na coletânea, duração, link e visualizações |
| `medidas-63.csv` | As medidas de cada um dos 63: cortes por minuto, plano mediano, câmera, personagens parados, volume, se começa com "Nesta cidade" e as primeiras e últimas palavras |
| `53-corrida-natacao-mais-lenta/C.md` | C do #53, "A CORRIDA MAIS LENTA 😭" (14 milhões). Formato aprovado pelo usuário |
| `62-pior-goleiro-do-mundo/C.md` | C do #62, "NÃO PARE O GOL 😭" (10,4 milhões) |
| `23-quanto-mais-velho-mais-rapido/C.md` | C do #23, "NÃO FAÇA 100 ANOS! 😭🎂" (10,8 milhões) |
| `retencao-shorts.md` | 12 Shorts olhados quadro a quadro (1º segundo, composição em pé, cor, legenda, contador, fim e loop) e a retenção (1ª frase, viradas, virada principal, final). Base da identidade dos Shorts (`cerebro/shorts/identidade.md`) |

Como refazer: `medir_movimento.py VIDEO PASTA --vertical` (a câmera, os
cortes e os personagens), Demucs + `som_niveis.py` + `som_trocas.py` (o som),
faster-whisper (o texto; sem gastar créditos da ElevenLabs) e `yt-dlp
--js-runtimes node` (título, curtidas, comentários e a curva de partes mais
vistas de cada Short).

## Os números dos 63 Shorts [observado]

| Medida | 10% | Mediana | 90% |
|---|---|---|---|
| Duração | 92 s | 120 s | 156 s |
| Cortes por minuto | 31 | 40 | 52 |
| Plano mediano | 1,07 s | 1,4 s | 1,8 s |
| Planos com a câmera andando | 69% | 90% | 96% |
| Planos com os personagens quase parados | 32% | 52% | 70% |
| Volume (LUFS) | −14,1 | −14,0 | −13,9 |

- **Os 63 juntos:** 5.068 planos, 40 cortes por minuto. A câmera anda em 85%
  dos planos, quase sempre aproximando (3.497 aproximam, 388 afastam). Soco
  no corte de 2,7% (mediana), em 73% dos planos. Deriva do pan de 1,6% da
  largura por segundo.
- **Dois jeitos de editar:** em 52 dos 63 Shorts, de 40% a 76% dos planos
  começam com soco ou estalo, como o #23. Em 11 (do #50 ao #53 e do #57 ao
  #63, entre eles o #53 e o #62), quase nenhum começa assim: a câmera só
  desliza. Os dois jeitos têm Shorts com mais de 10 milhões.
- **O que dá visualização:** a duração (os mais longos têm mais; correlação de
  0,61). Os cortes por minuto, o tamanho do plano e a câmera quase não fazem
  diferença (correlações entre −0,12 e 0,08). [observado; pode ser que as
  melhores histórias sejam as mais longas]
- **Visualizações por duração:** abaixo de 100 s, 2,1 milhões (mediana); de
  100 a 130 s, 3,0 milhões; de 130 s para cima, 6,6 milhões.
- **"Nesta cidade…"** abre 38 dos 63 Shorts. Mediana de 3,8 milhões, contra 3,2
  milhões dos outros.
- **Publicação:** os 52 com data saíram entre 30/10 e 16/11/2026, uns 3 por
  dia. [observado] São versões em português de Shorts do canal em inglês.
  [chute]

## O que os 3 Cs mostram juntos [observado]

| | #53 (natação) | #62 (goleiro) | #23 (100 anos) |
|---|---|---|---|
| Fórmula | competição ao contrário | competição ao contrário | "Nesta cidade…" |
| Duração | 2:44 | 2:25 | 2:31 |
| Cortes por minuto | 43 | 31 | 57 |
| Plano mediano | 1,27 s | 1,7 s | 1,1 s |
| Palavras por minuto | 210 | 222 | 232 |
| Pausas acima de 0,3 s | 0 | 1 | 3 |
| Câmera andando | 64% | 75% | 79% |
| Soco no corte | não | não | sim (2,7%) |
| Personagens mexendo boa parte do plano | 59% | 49% | 49% |
| Rosto de perto | 32% | 0% | 18% |
| Música abaixo da voz | 25 dB | 26 dB | 33 dB |
| Curtidas por mil | 23 | 19 | 27 |
| Fim | piada que vira a regra | volta à primeira fala | volta a uma lembrança, com piada |

**O que não muda nunca:**

- uma voz de menino, em primeira pessoa e no passado, uns 210 a 230 palavras
  por minuto, sem pausas;
- a legenda: uma palavra por vez, no meio da tela, palavras-chave em
  vermelho;
- uma regra absurda que se entende numa frase, nos primeiros 5 segundos;
- listas: regras, rivais, exemplos, tentativas, sinais;
- um placar, telão ou calendário com texto, que volta várias vezes;
- tudo o que aparece no começo volta no fim;
- a música bem baixa (25 a 33 dB abaixo da voz), com trechos só de voz e
  efeitos;
- o título é uma ordem com "NÃO" ou a regra, em maiúsculas, com 😭.

**O que muda de um para outro:** o número de cortes (de 31 a 57 por minuto),
o soco, a quantidade de rostos de perto e o tom (só comédia ou comédia com
coração).

**Os primeiros 3 segundos:** nos 3 Shorts, a curva de partes mais vistas cai
para um terço ou menos até os 3 s. É ali que se ganha ou se perde o
espectador. [observado; o que significa é deduzido]

## As duas fórmulas de história

**A. Competição ao contrário** (#53, #62), uns 2:30:

1. Gancho: "Fiz X normal e o outro gritou: você me fez perder" (0–5 s).
2. A regra ao contrário e o prêmio de 1 milhão (até uns 20 s).
3. O motivo (opcional; no #62, salvar o campinho).
4. As regras no placar.
5. Os 4 rivais, cada um com uma piada; o campeão tem um apelido.
6. A largada: "isso está facílimo".
7. O erro e a escada de tentativas (ou de boas ações).
8. A descoberta, ou virar vilão.
9. Os rivais saem, cada um com a sua piada.
10. O duelo e a virada por um desejo bobo ou por bondade.
11. O fim: piada que vira a regra, ou a primeira fala de novo.

**B. "Nesta cidade…"** (#23 e mais 37), uns 2:00 a 2:30:

1. "Nesta cidade, [regra]." (0–4 s)
2. 5 ou 6 exemplos engraçados da regra, um por imagem.
3. A regra escondida, com perigo, e "e amanhã…" com alguém querido.
4. Quem é a pessoa: 3 lembranças.
5. O plano, em lista, e a contagem.
6. O clímax e a perda (ou a vitória).
7. Os sinais ou as consequências, em lista.
8. A descoberta, que muda a regra.
9. O fim volta a uma lembrança do começo, com uma piada.

## O modelo dos nossos Shorts [proposta, para o usuário aprovar]

Para os Shorts de 2 a 3 min (pedido do usuário, 04/12/2026). Os números do
vídeo longo continuam como estão; isto vale só para os Shorts.

| Item | Alvo proposto | Por quê |
|---|---|---|
| Duração | 2:00 a 2:45 | A faixa que o usuário pediu, onde ficam os Shorts mais vistos |
| Cortes por minuto | 35 a 45 | Mediana do Custki: 40 |
| Plano mais longo | 3 s | Nos 3 Cs, 90% dos planos têm até 3 s |
| Narração | uns 210 a 220 palavras por minuto, sem a pausa de 0,35 s entre os períodos | Os 3 Cs: 210 a 232, sem pausas |
| Câmera | anda em todo plano; soco de 2,5% em todo corte (o do vídeo modelo); aproxima 2% e anda 1,5% da tela por segundo | Custki: soco em 73% dos planos, pan de 1,6% por segundo |
| Personagens | se mexendo em 30% dos planos ou mais (entrar, sair, trocar de pose na palavra-chave) | Custki: uns 50%; nós, com imagens, 7% no vídeo modelo |
| Rosto de perto | 20% a 30% dos planos | #53: 32%; #23: 18% |
| Placa ou placar | um painel que volta pelo menos 4 vezes, com o texto posto na edição | Os 3 Cs |
| Legenda | uma palavra por vez, no meio da tela (de 62% a 72% da altura), palavras-chave em vermelho | Os 3 Cs |
| Música | uns 25 dB abaixo da voz, com trechos só de voz e efeitos; volume final de −14 LUFS | Os 3 Cs: de 25 a 33 dB |
| Começo | a regra ou a contradição na primeira frase, sem apresentação | Os 3 Cs e 38 dos 63 com "Nesta cidade" |
| Fim | volta a algo do começo, com uma piada; nada depois | Os 3 Cs |
| Título | uma ordem com "NÃO" ou a regra, em maiúsculas, mais 😭 | Os 3 Cs |

Se o usuário aprovar, os números vão para `cerebro/modelo/alvos-short.json`
e para a receita de montagem dos Shorts, e o `conferir_padrao.py` passa a
conferir os Shorts com eles.

## Lacunas

- Não ouvi os Shorts: não sei como a música soa nem se os personagens têm
  vozes diferentes.
- O vídeo é um recorte de baixa qualidade de uma coletânea.
- A retenção de verdade só o dono do canal vê; a curva do YouTube mostra as
  partes mais vistas, e o recomeço do Short pode contar duas vezes.
- O Custki anima em 3D; nós montamos com imagens. Os números de movimento são
  um teto, não um alvo.
