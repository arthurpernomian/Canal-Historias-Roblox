# Biblioteca: movimento

Como a câmera e os personagens se mexem nos nossos vídeos, com os números
medidos nos vídeos de referência. **Confira esta página antes de montar
qualquer cena** (regra da skill `recriar-animacao`).

Marcas: **[medido]** saiu das ferramentas; **[deduzido]** é conclusão minha
a partir das medidas; **[proposta]** espera o usuário validar; **[validado]**
o usuário aprovou vendo um vídeo.

Não copiar: daqui só saem números e jeitos de mexer. Nada de história, fala,
personagem, arte, música ou voz dos canais de referência.

## 1. As referências medidas

Medidas quadro a quadro com `ferramentas/medir_movimento.py` (cortes, câmera
e o "resto", o que muda além da câmera) e `ferramentas/medir_cores.py`. Os
números de cada vídeo estão em `analises/<pasta>/movimento/`.

| | Custki "Cidade" | Custki "Casar" | MSA "Real face" | MSA "Secret star" | Tenkai "Tigre" |
|---|---|---|---|---|---|
| Pasta em `analises/` | 01 | 03 | 02 | 04 | 05 |
| Estilo | Roblox 3D, posado | Roblox 3D, posado | desenho 2D animado | desenho 2D animado | anime pintado, legenda amarela |
| Visualizações, data | 1,2 mi, 12/11/2026 | 421 mil, 01/12/2026 | 75 mi, 2022 | 14 mi, 03/11/2026 | 1,2 mi, 03/04/2026 |
| Cortes por minuto | 25,7 | 34,4 | 27,5 | 28,7 | 59,0 (*) |
| Plano mediano | 2,1 s | 1,7 s | 1,9 s | 1,5 s | 0,2 s (*) |
| Tempo com a câmera andando mais de 2% no plano | 98% | 40% | 94% | 88% | 79% |
| "Soco" no corte (planos com mais de 1%) | 96% | 4% | 13% | 12% | 12% |
| Deriva do zoom (mediana por segundo) | +0,69% | +0,48% | −0,13% | 0,0% | +0,07% |
| Deriva do pan (mediana, da largura por segundo) | 1,4% | 0,6% | 4,5% | 5,5% | 3,0% |
| Personagens parados (só a câmera anda) | 50% | 58% | 10% | 9% | 20% |
| Troca seca de pose ou expressão | 12% | 8% | 8% | 4% | 11% |
| Personagens se mexendo boa parte do plano | 17% | 17% | 39% | 55% | 12% |
| Pequenos movimentos | 21% | 17% | 43% | 32% | 57% |
| Saturação média (0 a 1) | 0,43 | 0,50 | 0,31 | 0,41 | 0,73 |
| Brilho médio (0 a 1) | 0,64 | 0,52 | 0,56 | 0,48 | 0,51 |

[medido em 03/12/2026] O "plano mediano" é o da medição de movimento; o C do
Custki, com outro detector de cortes, deu 2,3 s.

(*) No Tenkai, o fogo piscando, os clarões e o tremor de câmera enganam o
detector de cortes, que vê um corte a cada 2 ou 3 quadros nas cenas de ação
[observado nos quadros]. Nas partes calmas, dá de 29 a 48 cortes por minuto
[medido, por trecho]. Os números dos planos dele valem pouco até o detector
aprender a ignorar clarões.

Como ler as classes dos personagens: cada plano de 0,5 s ou mais vai para uma
delas pelo "resto" de cada quadro. Nos vídeos da MSA (desenho 2D), parte do
"se mexendo" é o fundo animado (linhas de velocidade, brilhos), não só o
personagem [deduzido, vendo os quadros].

Nossas imagens do teste do gancho, para comparar: saturação 0,27 e brilho
0,54 [medido].

## 2. O que se repete e o que muda

O que se repete nos vídeos medidos (a fórmula) [deduzido das medidas; o Tenkai
entra só onde a medida dele é confiável]:

- **Corte rápido:** de 25 a 34 cortes por minuto; plano mediano de 1,5 a 2,1 s.
- **A câmera quase nunca fica parada:** mesmo nos planos "parados", ela
  desliza devagar.
- **Expressão trocada de uma vez:** a troca de pose ou de expressão no meio
  do plano é seca, sem transição (4% a 12% dos planos).

O que muda de um vídeo para o outro (liberdade):

- **O soco no corte:** quase todo corte no "Cidade" (96%), quase nenhum no
  "Casar" (4%), do mesmo canal, com 3 semanas de diferença.
- **Quanto os personagens se mexem:** depende do jeito de produzir. No Custki,
  os personagens ficam posados (metade dos planos só tem a câmera andando); na
  MSA, que é desenho animado, mais da metade dos planos tem movimento.
- **A cor:** de 0,31 (MSA "Real face") a 0,73 (Tenkai) de saturação. Os dois
  vídeos mais recentes e mais vistos de cada canal ficam em 0,41 ou mais.

O que vale para nós [deduzido]: o Custki é o modelo, porque é o mesmo estilo
(Roblox) e o mesmo jeito de produzir que o nosso (imagens posadas, com
personagens que se mexem pouco). A MSA mostra o teto: mais movimento segura
mais, mas pede animação de verdade. O nosso caminho para subir o movimento é o
personagem recortado por cima do cenário vazio (`cerebro/biblioteca/estilo.md`).

## 3. A receita do canal [proposta]

Montada com os números do Custki. Vira **[validado]** quando o usuário aprovar
o teste de movimento (versão 2, `producao/testes/2026-12-03-movimento/`).

**Câmera** (a parte `"camera"` do `montagem.json`, que vale para todos os
planos):

```json
"camera": {"zoom_base": 1.06, "deriva_zoom": 0.006, "deriva_pan": 0.01, "soco": 0.0}
```

- Todo plano sem `"zoom"` próprio desliza: aproxima 0,6% por segundo e anda
  1% da largura por segundo para o lado, trocando de lado a cada plano
  (medianas do Custki: 0,5% a 0,7% e 0,6% a 1,4%).
- `zoom_base` 1,06: a imagem começa 6% mais perto, para sobrar imagem para o
  pan andar.
- **Soco** de 2,2% em 0,2 s (`"soco": 0.022` no plano) como acento, nas batidas
  fortes: a revelação, o número da contagem, o susto, o carimbo. Ligado em
  todos os planos (`"soco": 0.022` em `"camera"`) fica como no "Cidade".
- Aproximação dramática só em momento de tensão, com `"zoom": [1.06, 1.3]` e
  `"curva_zoom": "ease in"`.

**Personagens:** a proporção do Custki, por plano:

| Quanto | O que fazer | No `montagem.json` |
|---|---|---|
| Metade | Pose parada, só a câmera anda | peça sem movimento, ou só `"respira": true` |
| 1 em cada 10 | Troca seca de expressão na palavra-chave | `"trocas": [{"quando": "palavra", "peca": "expressao-surpreso"}]` |
| 1 em cada 6 | Ação: entrar, andar, pular, levar susto, sair | `"entra"`, `"acoes"` |
| 1 em cada 5 | Pequenos movimentos: respirar, pulinhos na fala, balançar de zumbi | `"respira"`, `"fala"`, `"balanca"` |

- Expressão nova a cada corte (cada plano começa com a peça da emoção da
  frase) [medido no Custki: "uma pose com expressão, trocada a cada frase"].
- **Desfoque de movimento** sempre ligado (obturador 0,32, o valor do
  tutorial): só aparece quando a peça anda rápido.
- **Curva em tudo o que se mexe**: nenhum movimento linear em personagem.

**Cores:** saturação média de 0,40 ou mais. Enquanto as imagens forem as do
teste (0,27), use `"cor": {"saturacao": 1.6}`; nos prompts novos, peça "cores
vivas e saturadas".

**Cortes:** um plano por frase ou meia frase, de 25 a 34 por minuto.

## 4. As curvas: qual usar em quê

Todas estão em `ferramentas/movimento.py`, com os números do Editor de Curvas
(https://claude.ai/artifact/H2ECMZMyxy2qruahwcCGYR). Veja o desenho de cada
uma no catálogo (`cerebro/biblioteca/biblioteca-visual.html`).

| Curva | Como é | Use em |
|---|---|---|
| linear | velocidade igual do começo ao fim | a deriva lenta da câmera (no Custki, é o caminho mais comum depois do soco) |
| easy ease | começa e termina devagar | andar, objetos que vão de um lugar a outro |
| suave | arranca e freia mais macio que o easy ease | câmera que muda de lugar no meio do plano |
| ease in | começa devagar e acelera | sair de cena, aproximação dramática |
| ease out | começa rápido e freia | chegar, a caneta escrevendo |
| estalo | quase instantâneo e assenta | pulos, carimbo, número que aparece |
| passa e volta | passa do ponto e volta (overshoot) | entrada de personagem, balão, placa |
| elástico | passa e balança até parar | coisas de mola, susto cômico |
| pico / pico suave | parado, dispara no meio, para | chicote de câmera, virada rápida |
| arranque tardio | demora a sair e chega rápido | tensão que explode |
| freio longo | sai rápido e freia por muito tempo | personagem chegando correndo |
| geo all day | um easy ease mais firme | movimentos de interface, textos |
| soco | rápido no começo, freando (medida no Custki) | o soco de zoom no corte |
| avança e respira, dois picos, três picos, segura no meio, freia e deriva | curvas de várias chaves | câmera em planos longos, que anda, para e anda de novo |

Medido no Custki [medido]: o caminho da câmera nos planos que andam mais de 2%
parece mais com ease out, linear e estalo (o soco seguido da deriva).

## 5. O que o motor sabe fazer (e o nome no `montagem.json`)

Todos aparecem no vídeo `cerebro/biblioteca/catalogo/movimentos.mp4`.

- Peça: `"entra"` (de baixo, da esquerda, da direita, ou pulando), `"acoes"`
  (`pulo`, `pulinho`, `susto`, `treme`, `anda` com `"ate"`, `vira`, `sai`),
  `"respira"`, `"balanca"`, `"fala"`, `"chaves"` (x, base, altura e ângulo em
  qualquer momento, com curva), `"trocas"` (seca, ou com `"funde": 0.2` para
  uma transformação), `"obturador"` (desfoque de movimento; 0 desliga),
  `"zumbi"`, `"espelhar"`, `"sombra"`.
- Câmera: `"camera"` (soco, deriva, zoom_base), `"zoom"`, `"curva_zoom"`,
  `"centro"`, `"centro_fim"`, `"tremor"`.
- Inserções: `tela` (telão com número ou gabarito), `carimbo`, `xis`, `nota`
  (zero vermelho escrito à mão), `relogio`, `titulo`, `ranking`, efeito
  `lembranca`, `rebobinar`.

## 6. O que ainda não dá para fazer

- **Mexer braços e pernas:** cada pose é uma imagem inteira. Saída: pedir ao
  usuário as poses que a cena precisa, ou uma folha do Kromo em partes
  (cabeça, tronco, braços, pernas) para montar um esqueleto. Ainda não pedida.
- **Boca falando:** os pulinhos na fala fazem o papel. Saída futura: duas
  peças de boca (aberta e fechada) trocadas nas sílabas.
- **Câmera em 3D (girar em volta, profundidade):** os cenários são imagens
  paradas. Dá para imitar com o personagem recortado na frente e o cenário
  atrás andando em velocidades diferentes. Ainda não feito.
- **Personagens que já estão desenhados no cenário** não se mexem. Por isso,
  as cenas novas pedem o cenário vazio e o personagem separado.

## 7. Como conferir uma montagem nossa

1. Monte o B' com `ferramentas/montar_teste.py`.
2. Meça o B' com `ferramentas/medir_movimento.py` (o mesmo jeito de medir das
   referências) e compare com a tabela da parte 1: cortes por minuto, plano
   mediano, soco, deriva e as classes dos personagens.
3. Diferença grande: corrija a receita ou a montagem, e anote aqui.
4. Mostre ao usuário. Só o que ele aprovar vira [validado].
