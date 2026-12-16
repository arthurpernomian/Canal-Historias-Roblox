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

## A cena viva (16/12/2026, fim do dia): EM ANDAMENTO, ainda sem vídeo

Pedido: "O que eu mais preciso são de expressões faciais extremamente expressivas, fluidez de movimento, movimentaçao da camera,
transições nos pontos corretos e angulos da camera. Se precisar vamos desenvolver motions graphics" [usuário].

- `elenco.py`: cabelo mecha por mecha da Nina (liso e comprido, sem chapéu), da professora (coque) e do zelador; roupa por cima em
  peças de verdade (jardineira com peitilho, bolso, alças e botões; macacão; casaco; mangas e calçados).
- `rosto_vivo.py`: 17 expressões feitas de números, redesenhadas quadro a quadro (passam de uma para a outra, piscam, choram, falam com a voz).
- `cena_viva.py`: corpo com mola, 19 planos com ângulo próprio e transição em chicote (substitui o plano único sem cortes).
- `cena_armario.py`: caminhos, porta e ventilação corrigidos; `--colisao` confere quadro a quadro e `--porta-antiga` prova que ele
  acusa a Nina atravessando a porta.
- Imagens: `elenco-novo.jpg`, `expressoes-novas.jpg`, `cena-viva-quadros.jpg`.

O que falta, em ordem:
1. Rodar `cena_viva.py -- SAIDA --previa --colisao` sozinho (duas rodadas juntas brigam pelo mesmo arquivo temporário). Na última
   conferência, antes dos ajustes finais de pose e câmera, sobrou 1 colisão: `kromo_braco_e` x `nina_braco_d`, entre 3,13 e 28,53 s, até 0,58.
   As poses mudaram depois disso, então é preciso conferir de novo.
2. Quadros ainda fracos: 9,1 s (a Nina de costas), 17,8 s (o braço do Kromo tapa a boca da Nina), 20,4 s (o zelador de costas),
   28,7 s (o rosto da Nina cortado à direita e os dois braços encostados).
3. Conferir se a trama na imagem sumiu em 16,8 s (a correção das luzes `rosto*` entrou no código, mas não foi renderizada).
4. Grafismos (`grafismos.py`, ainda não existe): linhas de impacto no "cancelada", no "Clec" e no grito; seta e círculo na ventilação.
   `cena_viva.py -- SAIDA --previa --tela tela.json` foi escrito para dar a posição de cada rosto na tela, mas nunca foi rodado.
5. Render completo da prévia (870 quadros), montar com `../2026-12-15-bonecos-blender/montar.py PASTA SAIDA.mp4 --qps 30` e enviar.

**Atualização (16/12/2026, depois): vídeo pronto e enviado, falta o usuário avaliar.** Prévia de 29 s, 720x1280, 30 qps. As pendências
1 a 5 acima foram feitas. Colisão: sobraram 3 encostões do braço do Kromo no da Nina: 3,13 s (0,07), 10,73 s (0,06) e 20,60 a 20,73 s (0,39,
com a porta fechando na frente). `grafismos.py` desenha o círculo e a seta da ventilação e as linhas de impacto, e monta com um sopro em cada
troca de plano. Passos: `cena_viva.py -- QUADROS --previa --res 720x1280 --amostras 24`; `cena_viva.py -- X --previa --tela tela.json`;
depois, com o Python do Blender, `grafismos.py QUADROS tela.json SAIDA.mp4`. Nunca rodar dois Blender desta cena juntos.

### Menina nova, modelos de rosto, texturas, acabamento e wolfcut (16/12/2026)

Pedidos [usuário]: "Quero testar outros modelos de boca e olhos. Adicione textura nas bolas do armário e em todos os outros objetos. Quero
outra menina. Faça dois testes da nova menina..." (fotos em `cerebro/biblia/referencias-blocos/18.jpg` e `19.jpg`); "O que uma animação
profissional tem de parte visual... adicione essas caracteristicas no nosso projeto"; "Faça um corte de cabelo que seja fluido. O estilo do
cabelo é tipo um wolfcut" (Kromo).

- `menina.py` (teste1, teste2) e `conferir_menina.py`; na cena: `cena_viva.py ... --menina 1` ou `2`. [minha escolha] ombros e coxas cobertos,
  diferente das fotos: personagem criança.
- `rosto_vivo.modelo(olhos, boca)`: 1 classico/classica, 2 boneca/delicada, 3 anime/anime, 4 botao/borracha, 5 gibi/gibi; dá para misturar. Folha: `rosto_vivo.py --modelos ARQ.png`.
- `texturas.py` e `acabamento.py`, ligados na `cena_viva.py` (`--simples` desliga). A lista do que é profissional: `ACABAMENTO.md`.
- `wolfcut.py`: o cabelo oficial do Kromo agora; o anterior continua em `estilos.oficial`.
- Colisão conferida com a menina 1: os mesmos 3 encostões de braço de antes. O cabelo comprido não entra na conta.
- **Falta:** o usuário escolher a menina e o modelo de rosto (dela e do Kromo); depois, render completo com isso e montagem.

**Correção da menina (16/12/2026)** [usuário]: "A menina tá muito estranha. A cabeça enorme os olhos rosto e boca não estão combinando com ela. Ela é
mulher está muito grande horizontalmente. tem que ser mais fina". Feito em `menina.afina()`: tronco com cintura, ombros, braços e pernas mais
finos e cabeça menor (medidas nas constantes do arquivo); rosto novo, o modelo 6 (`suave`/`suave`). Vale só para ela; os outros seguem no bloco clássico.

**Escolhas do usuário (16/12/2026):** "Menina de cabelo marrom... substitua a nina" (ela ainda não tem nome; no código continua `nina`); o wolfcut "ficou muito
volumoso" e, depois, o usuário pediu "Eu quero o kromo 1, do cabelo para cima. Mas arrume a parte de cima", entendido como o primeiro cabelo
(topete) com o alto refeito: `estilos.topete`. "Eu não quero boca assim nunca": a boca de anime (vermelha, em V, com um dentinho) foi apagada do
código e fica proibida. O rosto do Kromo continua o modelo 1.

**Versão 2 do vídeo do armário enviada em 16/12/2026** (29 s, 720x1280, 30 qps, menina de cabelo marrom, topete refeito, texturas e acabamento). Colisão: 1 encostão de braço (20,67 s, 0,12), com a porta fechando. Falta: avaliação do usuário, o nome da menina e, aprovada, a versão final em 1080x1920 a 60 qps.

**16/12/2026, vídeo do armário aprovado:** "Está ótimo o vídeo criado" [usuário], sobre a versão 2. Ela é a referência fixa do 3D em blocos. A skill
`kromo-blocos-3d` (`.claude/skills/`) foi criada com o padrão, as regras, a ordem de trabalho e os erros que já aconteceram.
Em aberto: o nome da menina e a versão final em 1080x1920 a 60 qps.

**16/12/2026, Ana, biblioteca e versão final:** [usuário] "Faça uma biblioteca visual também. A menina se chama Ana"; a versão final em 1080x1920 a 60 quadros foi
autorizada ("pode fazer"), com os planos de 11 s e 28 s corrigidos; "Depois de terminar sua tarefa, refaça o shorts do preso no armário com minha crush nesse estilo
3D". Biblioteca: `cerebro/biblioteca/kromo-3d/`, página https://claude.ai/artifact/HfGLUW5KK79wc3vFNJgFES. Para o Short: a narração do S04 (224 s) diz "Nina" em duas frases (aos 5,0 s e aos 217,5 s);
com a Ana, elas precisam ser regravadas.
