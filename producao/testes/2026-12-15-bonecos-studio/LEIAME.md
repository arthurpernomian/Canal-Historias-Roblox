# Os 4 bonecos no Roblox Studio (15/12/2026): mais finos e com pernas compridas

Corpo R15 "Blocky com Mãos", cabeça com expressão (`FaceControls`) e roupas 3D do catálogo, só vestidas em NPC: nada foi comprado.

- `bonecos-s04.rbxlx`: o lugar com os 4 bonecos (cópia; o que fica aberto no Studio é `Projetos/Kromo3D/bonecos-s04.rbxlx`).
- `montar_bonecos.luau`: refaz os bonecos (`execute_luau`, modo Edit). Os ajustes depois da 3ª versão (cabelo e boné da Nina, saia, pernas) foram feitos direto no Studio e copiados para o script; o script inteiro ainda não foi rodado com eles.
- `v5-*.jpg`: fotos de agora. `v4-*`, `v3-*`, `v2-*` e `prova-*`: as anteriores.

Abrir o Studio direto no arquivo (`RobloxStudioBeta.exe "caminho.rbxlx"`) faz o `save_place` funcionar sozinho.

## Pernas mais compridas (15/12/2026)

"as pernas deles estâo muito curtas. a da menina está ok, os outros estão cutos" [usuário]. Coxa e canela esticadas 1,35 vez
no Kromo, no Seu Gervásio e na professora; Nina igual. Os encaixes do esqueleto seguem sem desvio [medido].

| Boneco | Perna ÷ altura | Largura ÷ altura | Altura |
|---|---|---|---|
| Kromo (tamanho geral 0,85) | 0,43 → 0,50 | 0,47 | 5,07 |
| Nina | 0,43 | 0,53 | 4,69 |
| Seu Gervásio | 0,43 → 0,50 | 0,53 | 5,99 |
| Professora | 0,43 → 0,50 | 0,47 | 5,97 |

Esta tabela vale no lugar da seguinte.

## 3ª versão: proporção mais fina (15/12/2026)

"Quero bonecos mais 'finos' com uma proporção adequada" [usuário]. Medida usada: largura (tronco + 2 braços) ÷ altura. A
referência do Kromo (`cerebro/biblia/referencias-r6/kromo-novo-ref.jpg`) dá uns 0,50 [estimado na imagem].

| Boneco | Largura ÷ altura [medido] | Escalas (largura, profundidade, altura, cabeça, tamanho geral) |
|---|---|---|
| Kromo | 0,50 | 0,7 / 0,8 / 1,05 / 0,95 / 0,9 |
| Nina | 0,49 | 0,7 / 0,8 / 1,05 / 0,95 / 0,88 |
| Seu Gervásio (mais cheinho) | 0,60 | 0,8 / 0,95 / 1,05 / 0,97 / 1 |
| Professora | 0,53 | 0,7 / 0,8 / 1,05 / 0,95 / 1 |

Foram comparados 12 corpos e escalas. Os corpos "R15 Magro" afinam mais, mas não têm mãos com dedos. As alças da
mochila apareceram e a Nina ganhou cabelo com franja.

## O que mudou da 1ª para a 2ª versão

- **Kromo:** boné preto de lado, cabelo castanho, moletom verde com capuz, cordões e bolso, mochila.
- **Nina:** sardas, meias roxo e amarelo e joelheiras azuis (peças simples feitas por código).
- **Seu Gervásio:** macacão de verdade e bigode maior. **Professora:** casaco roxo aberto com blusa branca.
- **Todos:** sorriso.

## Ainda diferente do pedido [observado]

- As mangas ainda têm o ombro quadrado, mas estão mais finas; corpo R15, não R6.
- Kromo: a sola branca do tênis não aparece.
- Nina: as joelheiras são blocos lisos.
- Seu Gervásio: macacão azul-petróleo, não azul-royal; botina quase preta.

## Exportar para o Blender: ainda não feito

"Export Selection" (botão direito no boneco ou menu Arquivo) só aceita o mouse de verdade. Em 15/12 a sessão pediu o
controle da tela, mas o botão do mouse estava pressionado no PC e o Studio não recebeu os cliques. Tentar de novo com o PC livre.
