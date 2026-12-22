# S11 em 3D: "A ILHA DO ROLO GIGANTE" (vídeo completo)

> **Estado em 21/12/2026:** vídeo completo montado (48 planos, 121,6 s) e entregue no Drive (`Kromo entregas/s11-completo.mp4`), aprovado pelo usuário em 720x1280; **versão em 1080x1920 público no YouTube desde 21/12 às 18h** (https://youtu.be/NgdyyP7ZI3E). O texto
> abaixo descreve o primeiro teste, de 21 s; o que mudou depois:
> - **Mundo:** um braço do rolo em vez de três, ponta maciça de pedra e chão novo (`solo_e_ponta.py`), 17 mil bonecos do elenco na janela da câmera, sem névoa.
> - **Render:** `leve.py` simplifica a cena salva; `fatia.sh` reparte os quadros entre dois `lote.py`; `subida.py` faz a escalada (quadros 1926 a 2009).
> - **Planos refeitos por cima:** `refaz.py` (quadros 1118–1243, 1667–1700, 3431–3496) e `refaz2.py` (944–1060, 1062–1117, 2716–2812, 3247–3358). Quem renderizar tudo de novo
>   precisa rodar os dois depois do `lote.py`, porque as câmeras do `historia.py` continuam as antigas nesses trechos.
> - **Som:** voz `kile-v4-rapida` e molina instrumental (`roteiros/s11-ilha-do-rolo/som-3d/mapa-som-molina.json`).
> - **Depois de postar (22/12, feito):** no Drive ficou só `s11-final-1080p30.mp4`; a cena e os quadros do PC foram apagados [usuário]. Refazer exige salvar a cena de novo com `historia.py`.

## Versão em 1080 (feita em 21/12/2026: `fatia-1080.sh` em dois Blenders, 3 h; `montar.py` com `--ate 121.6`)

"Não será postado em 720p, vai esperar chegar no 1080 para postar, depois apaga" [usuário]. Mesma imagem aprovada, só com mais resolução: não mudar cena, câmera, luz nem som.

1. **Pasta nova:** `render-s11/quadros-1080/` e `render-s11/trava-1080/`. Os scripts pulam quadro que já existe; em `quadros/` estão os de 720, que servem para comparar.
2. **Resolução:** a cena salva está em 720x1280. `refaz.py` e `refaz2.py` aceitam a escala em % (150 = 1080x1920); `lote.py`, `subida.py` e `fatia.sh` ainda não: acrescentar.
3. **Ordem:** `fatia.sh` (`subida.py` nos quadros 1926 a 2009 e `lote.py` no resto) e depois `refaz.py` e `refaz2.py` por cima dos 608 quadros refeitos, senão voltam as câmeras com defeito.
   Melhor ainda: pular esses 608 no `lote.py`, para não renderizar duas vezes.
4. **Provar antes:** uns 6 quadros em 1080 lado a lado com os de 720 e a memória da placa medida. Um Blender reserva uns 21 GB; dois só sem outro projeto pesado aberto.
5. **Montar** com `montar.py` (legenda e grafismos seguem o tamanho do quadro) e o som `render-s11/som-s11-molina.wav`; conferir 3648 quadros, duração 121,6 s e volume.
6. **Entregar** no Drive (`Kromo entregas`), conferir o tamanho pelo conector, apagar a cópia do PC e avisar a NUVEM com nome, tamanho e sha256.
7. Depois de público: a limpeza que está em `coordenacao/estado-pc.md`.

Pedidos de 18/12/2026:
- "quero que faça com a voz jovem roblox huss huss. A imagem faça realista como os vídeos de referencia" [usuário];
- "Mande um teste dos 20 primeiros segundos para eu ver" [usuário].

O teste segue o motor de `../s04-armario/motor.py`, com os bonecos de blocos aprovados e o elenco do S09 (`../s09-ilha/gente.py`).

| Arquivo | O que é |
|---|---|
| `historia.py` | O mundo, a multidão, as ações e os 6 planos dos 21 primeiros segundos |
| `montar.py` | Legenda, grafismos (PLOFT!, ZZZ, FUUU!) e som. É cópia do `montar.py` do S09 |

## O mundo realista (identidade Mundo Grande)

**Céu e texturas do Poly Haven** (CC0). Ficam fora do git, em `%LOCALAPPDATA%\kromo3d-cache\polyhaven`:
- `kloofendal_48d_partly_cloudy_puresky` (céu);
- `grass_path_2` (chão);
- `rock_wall_08` (rolo e beira).

**A ilha:** um disco de raio 1.200, com 1 unidade ≈ 0,28 m (uns 340 m de raio). A beira é de rocha, com espuma em volta. O mar é um material com ondas
que se mexem.

**O rolo:** 30 gomos de pedra presos à torre do centro. Cada gomo rola na velocidade do seu próprio raio. O rolo é do mesmo tipo do filme, mas com
desenho nosso, sem a cabeça esculpida.

**A multidão:** 50 mil bonecos de blocos sem rosto, feitos em Geometry Nodes:
- 12 combinações de cor (nenhuma com camiseta verde) e 4 poses de passo;
- giram junto com o rolo, todos na mesma velocidade de giro, por isso ninguém se aproxima dele. Isso é o segredo da história;
- cada ator principal tem um espaço livre na multidão.

**A cidade:** 70 prédios de vidro do outro lado do mar.

**As trocas no motor:** o céu do motor (degradê de estúdio) dá lugar ao céu do Poly Haven, e a câmera passa a ver até 40.000 unidades.

## Os planos

| Tempo | Plano | Quem aparece |
|---|---|---|
| 0–8,9 s | Plano único pedido pelo usuário (`abertura()`): a câmera vai na frente do Kromo com o rolo atrás, sobe mostrando o rolo inteiro e dá um zoom para trás até a ilha toda, o mar e a cidade | O Tito tropeça e vira panqueca |
| 8,9–11,45 s | O bebê de tênis | O Juca em escala 0,45, de fralda e chupeta |
| 11,45–13,8 s | O Kromo almoça e escova os dentes correndo | O sanduíche e a escova aparecem na palavra |
| 13,8–16 s | O tio dorme correndo | O Marcão, com a cara `dorme` |
| 16–19,3 s | O aniversário de um segundo | A Dona Cida passa com o bolo; a vela apaga no "sopra" |
| 19,3–21,1 s | "Só um homem não corre: o prefeito" | O prefeito na poltrona, no alto da torre, filmado de baixo |

## Como rodar

```
blender -b --python historia.py -- SAIDA --lugar rolo [--tempos 0.5,8.8] [--res 720x1280] [--amostras 24]
python montar.py QUADROS SAIDA.mp4 --som SOM.mp3 --ate 21.1
```

Rode o `montar.py` com o Python do `kromo3d-venv`. O som sai do `ferramentas/mixar_som.py roteiros/s11-ilha-do-rolo/som-3d/mapa-som.json`, com o
`PYTHONPATH` apontando para `render-s04-final/pylibs`.

## Erros que aconteceram aqui

| Erro | O que foi feito |
|---|---|
| O chão saiu com a textura de rocha | Ao virar as faces, o material ia para o lado errado. O material agora é escolhido pela altura da face |
| Um lugar chamado `ilha`, como o do S09 | Os dois dividiam a pasta de rostos. O lugar daqui se chama `rolo` |
