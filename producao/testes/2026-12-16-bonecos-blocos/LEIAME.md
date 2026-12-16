# Bonecos de blocos (16/12/2026)

Pedido do usuário, com 10 imagens (`cerebro/biblia/referencias-blocos/`): "O que eu gosto: Expressão faciais muito
expressivas, o formato dos olhos, boca. O personagem principal tem um contorno mais forte de preto, que deixa ele
destacado. Quero que você use o mesmo modelo de corpo para os nossos avatares. Faça o kromo igual esse personagem de
vermelho, mas com a camisa e tenis verdes. Sem cabelo e um pintinho amarelo na cabeça."

| Arquivo | O quê |
|---|---|
| `rostos.py` | 10 olhos e 11 bocas desenhados por código (nossos, não copiados); `python -I rostos.py folha.png` gera uma folha |
| `blocos.py` | `kromo()`, `nina()`, `gervasio()`, `professora()`, `contorno()`, `pintinho()`, `lagrimas()` |
| `cabelos.py` | as opções de cabeça do Kromo: `solto`, `espetado`, `panela`, `faixa-espetado`, `faixa-solto`, `touca`, `touca-solto` (`kromo(topo=cabelos.TOPOS[nome])`) |
| `fios.py` | o cabelo natural e verde do Kromo, com fios de verdade: `natural-solto` e `natural-espetado` (fotos: `opcao-natural-*.jpg`). Os cabelos de `cabelos.py` foram recusados ("aspecto falso") |
| `cortes.py` | mais 6 cortes com a mesma técnica: `n-meio`, `n-lado`, `n-tigela`, `n-topete`, `n-moicano`, `n-chama`. Os 8 juntos e numerados: `cabelos-todos.jpg` |
| `cortes.py` (curtos) | 6 cabelos curtos: `c-raspadinho`, `c-franjinha`, `c-baguncado`, `c-arrepiado`, `c-ladinho`, `c-topetinho`. Folha numerada de 9 a 14: `cabelos-curtos.jpg` |
| `estilos.py` | **os 2 cabelos das referências 16 e 17**, mecha por mecha: `ref-a-castanho`, `ref-b-castanho`, `ref-a-verde`, `ref-b-verde`. Análise: `ANALISE-CABELOS.md`; comparação: `ref-comparacao.jpg` |
| `estilos.py`, `ref-a2-verde` | **o cabelo em ajuste com o usuário**: o A com menos volume e as costas em camadas (antes e depois: `ref-a2-antes-depois.jpg`) |
| `estilos.py`, `ref-a2-limao` | o mesmo cabelo **na cor que o usuário mandou** (verde-limão vivo); é a versão atual |
| `estilos.py`, `ref-a2-branco` | o mesmo cabelo em branco (lado a lado com o limão: `ref-a2-branco-e-limao.jpg`) |
| `estilos.py`, `oficial` | **O CABELO OFICIAL do Kromo no 3D**: metade verde-limão, metade branco (`kromo-cabelo-oficial.jpg`). É o padrão do `blocos.kromo()` |
| `tecidos.py` | **a textura das roupas**: malha, jeans, brim, tricô e couro, com relevo, dobras e sombra (`tecidos-de-perto.jpg`, `tecidos-antes-depois.jpg`) |
| `conferir.py` | fotos: `blender -b --python conferir.py -- SAIDA [kromo rostos grupo cabelos]` |
| `kromo-corpo.png`, `kromo-rostos.png`, `grupo.png` | as fotos desta versão |

- Corpo: tronco 2 x 2 x 1, braços e pernas 1 x 2 x 1, quina quase viva, sem mãos nem dobra de cotovelo e joelho.
- Só o Kromo tem borda preta forte (pintada) e contorno preto (casca). Os outros têm só uma sombra leve nas bordas.
- Olho azul só no Kromo; os outros, castanho [minha escolha].
- Não usa malhas do Roblox Studio.

## Falta
1. O usuário escolher a cabeça do Kromo: pintinho, `opcao-solto.jpg`, `opcao-espetado.jpg`, `opcao-panela.jpg`, ou as verdes: `opcao-faixa-*.jpg` e `opcao-touca*.jpg`.
2. Pôr estes bonecos na cena do S04 (`../2026-12-15-bonecos-blender/cena.py`). Eles não têm dedos nem cotovelo: tirar
   `bs.dedos` e `bs.dobra`, e rever cadeado, chaveiro, pizza e câmera.
3. Erros da cena que o usuário apontou em 16/12: **a menina atravessa a porta** e **a ventilação está bugada**.
   Ele pediu colisão nos objetos, só nos que têm interação (os armários do corredor não precisam).
   - Porta (`cs.PORTA`, 1,85 a 3,35 s): a Nina passa enquanto a folha ainda abre para o corredor.
   - Ventilação (`furo_ventilacao` em `cena_plano_unico.py`): sobra um pedaço de parede dentro do furo e aparece o amarelo do corredor.
