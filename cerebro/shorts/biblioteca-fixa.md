# A biblioteca fixa dos Shorts

Criada em 10/12/2026, aprovada pelo usuário ("sim"), para dar conta de **2 Shorts por dia**.
Antes, cada Short tinha só imagens próprias (o S01 levou 30 e o S04, 52) [medido]. Agora os
cenários comuns ficam aqui e **não se geram de novo**: cada Short pede só o que é dele (os
personagens novos, os lugares que só ele tem, os objetos e as cenas completas). A meta é
**umas 12 a 15 imagens novas por Short** [proposta].

Vale só para a identidade **Blocos Vivos em pé** (`cerebro/identidades.md`). O Kromo continua
vindo das imagens oficiais (`producao/avatar/oficial/`).

## Os cenários (em pé, 9:16, vazios)

| Nome | Arquivo | O que é |
|---|---|---|
| sala de aula | `roteiros/s04-preso-no-armario/imagens/c-sala-aula.png` | carteiras verdes, lousa verde, janelas de dia |
| sala de aula 2 | `roteiros/s01-diretora-apaixonada/imagens/c-sala.png` | outra sala, de outro ângulo |
| corredor, dia | `roteiros/s01-diretora-apaixonada/imagens/c-corredor.png` | armários azuis e laranja, chão xadrez |
| corredor, dia 2 | `roteiros/s04-preso-no-armario/imagens/c-corredor-dia.png` | outro corredor, portas azuis |
| corredor, noite | `roteiros/s04-preso-no-armario/imagens/c-corredor-noite.png` | o mesmo, apagado, luar |
| fim do corredor | `roteiros/s01-diretora-apaixonada/imagens/c-fim-corredor.png` | parede de tijolos, fim de tarde |
| cantina, dia | `roteiros/s01-diretora-apaixonada/imagens/c-cantina.png` | mesas e bancos verdes |
| cantina, noite | `roteiros/s04-preso-no-armario/imagens/c-cantina-noite.png` | a cantina apagada |
| pátio | `roteiros/s01-diretora-apaixonada/imagens/c-patio.png` | quadra pintada, **alto-falante no poste**, bancos |
| sala da diretora | `roteiros/s01-diretora-apaixonada/imagens/c-sala-diretora.png` | mesa grande, troféus |
| sala dos professores | `roteiros/s04-preso-no-armario/imagens/c-sala-prof.png` | **cheia de balões** (só serve com balões) |
| portão da escola | `roteiros/s04-preso-no-armario/imagens/c-portao-manha.png` | portão azul aberto, de manhã |
| quarto do Kromo | `roteiros/s04-preso-no-armario/imagens/c-quarto-porta.png` | cama verde, porta branca, estante de brinquedos |
| rua das casas | `roteiros/s04-preso-no-armario/imagens/c-portoes.png` | duas casas (verde e lilás), portões |
| rua com o muro | `roteiros/s04-preso-no-armario/imagens/c-rua-muro.png` | as duas casas com o muro e a calçada |
| quintais | `roteiros/s04-preso-no-armario/imagens/c-quintais.png` | dois quintais separados por um muro |
| quadra, noite | `roteiros/s04-preso-no-armario/imagens/c-quadra-noite.png` | quadra de basquete com estrelas |
| armário do material | `roteiros/s04-preso-no-armario/imagens/c-armario-luz.png`, `-sol`, `-lanterna` | o armário grande de educação física |
| beco da feira | `roteiros/s01-diretora-apaixonada/imagens/c-beco.png` | lanternas, barraca de poções, anoitecer |

**Entram quando o S02 for gerado:** a quadra de dia (`roteiros/s02-troquei-com-o-cachorro/imagens/c-quadra.png`)
e a sala de casa (`roteiros/s02-troquei-com-o-cachorro/imagens/c-sala-casa.png`).

## Como usar

- **No `imagens.md`** do Short: no lugar do prompt, a nota "Não gerar: usa o cenário da
  biblioteca fixa CAMINHO".
- **Na cena** (`producao/shorts/<nome>/cenas/*.jsonl`): `"fundo"` com o caminho relativo à
  pasta das imagens do Short, sem o `.png`, por exemplo
  `"fundo": "../../s04-preso-no-armario/imagens-ampliadas/c-portao-manha"` (amplie antes, como
  toda imagem de Short).
- **Personagens de outro Short** (figurantes): `"mais_imagens": ["PASTA"]` no `short.json`
  põe a pasta na busca das peças.
- Todo cenário novo e genérico de um Short entra nesta tabela no mesmo dia.
