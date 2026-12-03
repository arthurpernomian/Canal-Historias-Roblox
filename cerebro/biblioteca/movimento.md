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
| Cortes por minuto | 25,5 | 34,0 | 27,5 | 28,7 | 59,0 (*) |
| Plano mediano | 2,1 s | 1,7 s | 1,9 s | 1,5 s | 0,2 s (*) |
| Tempo com a câmera andando mais de 2% no plano | 100% | 72% | 96% | 89% | 82% |
| "Soco" no corte (planos com mais de 1%) | 98% | 11% | 7% | 4% | 10% |
| Soco (mediana, zoom nos primeiros 0,2 s) | 3,0% | 0,3% | 0,0% | 0,0% | 0,0% |
| Deriva do zoom (mediana por segundo) | +2,2% | +1,6% | 0,0% | 0,0% | 0,0% |
| Deriva do pan (mediana, da largura por segundo) | 0,6% | 0,6% | 2,7% | 2,1% | 2,1% |
| Personagens parados (só a câmera anda) | 51% | 58% | 11% | 9% | 24% |
| Troca seca de pose ou expressão | 11% | 8% | 6% | 5% | 9% |
| Personagens se mexendo boa parte do plano | 17% | 18% | 38% | 54% | 12% |
| Pequenos movimentos | 21% | 16% | 44% | 31% | 56% |
| Saturação média (0 a 1) | 0,43 | 0,50 | 0,31 | 0,41 | 0,73 |
| Brilho médio (0 a 1) | 0,64 | 0,52 | 0,56 | 0,48 | 0,51 |

[medido em 03/12/2026, com a ferramenta corrigida] O "plano mediano" é o da
medição de movimento; o C do Custki, com outro detector de cortes, deu 2,3 s.

**A medição foi corrigida em 03/12/2026.** A primeira versão da ferramenta
media a câmera lenta com cerca de um quarto do valor certo: a deriva anda
menos de 1 pixel por quadro, e esse passo pequeno se perdia. Ela também media
o pan no canto da imagem, e por isso o zoom aparecia como pan. Agora a
ferramenta segue os pontos da imagem com fração de pixel, compara cada quadro
com o primeiro do plano e mede o pan no centro da tela. Num vídeo com a câmera
de tamanho conhecido, ela erra cerca de 1% (`ferramentas/test_medir_movimento.py`).
Antes, o "Cidade" tinha dado 0,69% de zoom e 1,4% de pan por segundo, e o
"Casar", só 40% do tempo com a câmera andando. A receita da parte 3 foi refeita
com os números novos. As classes dos personagens quase não mudaram.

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
- **A câmera quase nunca fica parada:** de 72% a 100% do tempo ela está
  andando, mesmo nos planos em que os personagens estão parados.
- **Expressão trocada de uma vez:** a troca de pose ou de expressão no meio
  do plano é seca, sem transição (5% a 11% dos planos).

O que muda de um vídeo para o outro (liberdade):

- **Como a câmera anda:** no Custki, ela aproxima (de 1,6% a 2,2% por
  segundo) e quase não anda para o lado (0,6%); na MSA e no Tenkai, ela não
  aproxima e anda para o lado (de 2,1% a 2,7% por segundo).
- **O soco no corte:** quase todo corte no "Cidade" (98%), pouco no "Casar"
  (11%), do mesmo canal, com 3 semanas de diferença. Na MSA e no Tenkai, quase
  nenhum.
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

## 3. A receita do canal (a câmera [validado]; o resto, [proposta])

Montada com os números do Custki "Cidade", refeita em 03/12/2026 depois da
correção da medição. A versão 2 do teste de movimento ainda usava a receita
antiga, tirada das medidas erradas.

**Câmera** [validado]: o usuário viu a versão 3 do teste
(`producao/testes/2026-12-03-movimento/`) e disse que o soco em todo corte
"Dá ritmo" (03/12/2026). É a parte `"camera"` do `montagem.json`, que vale
para todos os planos:

```json
"camera": {"zoom_base": 1.06, "deriva_zoom": 0.02, "deriva_pan": 0.006, "soco": 0.025, "soco_duracao": 0.2}
```

- Todo plano sem `"zoom"` próprio desliza: aproxima 2% por segundo e anda
  0,6% da largura por segundo para o lado, trocando de lado a cada plano
  (medianas do Custki: de 1,6% a 2,2% e 0,6%).
- **O pan é medido na tela**, como nas referências: num corte de perto, a
  câmera anda menos na imagem (o `deriva_pan` dividido pelo zoom do meio do
  corte), para andar o mesmo 0,6% da largura da tela. Antes de 03/12/2026, ela
  andava o mesmo tanto na imagem, e um corte com zoom 1,5 parecia deslizar 1,5
  vez mais rápido: o primeiro minuto do vídeo 01, com vários cortes de perto,
  mediu 0,84% por segundo. [medido; consertado quando o usuário escolheu a
  versão com mais cortes]
- `zoom_base` 1,06: a imagem começa 6% mais perto, para sobrar imagem para o
  pan andar.
- **Soco em todo corte:** o plano começa 2,5% mais aberto e fecha em 0,2 s,
  como em 98% dos cortes do "Cidade". Na medição, ele dá 3%, porque a deriva
  soma uns 0,4% nos mesmos 0,2 s: o teste v3 mediu 2,9%, e o "Cidade", 3,0%
  [medido]. Um plano pode ter o seu: `"soco": 0.04` no susto, `"soco": 0` para
  tirar.
- Aproximação dramática só em momento de tensão, com `"zoom": [1.06, 1.3]` e
  `"curva_zoom": "ease in"`.
- **Profundidade** (`"profundidade": 1.5`): nos planos com personagem
  recortado, o personagem anda 1,5 vez o que o cenário anda (zoom e pan), e o
  soco é igual nos dois; no começo do plano, os dois estão no mesmo lugar.
  Imita a câmera 3D do Custki, em que o que está perto passa mais rápido que o
  fundo. Não vale nos planos com `"frente_abaixo_de"` nem nos que têm uma
  inserção depois do personagem (o motor deixa esses como antes). [proposta,
  03/12/2026, a pedido do usuário; o número é minha escolha]
- Toda esta receita, com a legenda e o tratamento da voz, está em
  `cerebro/modelo/montagem-base.json`, a base de todo vídeo (`cerebro/regras.md`,
  parte 0).

**Personagens** [proposta, até um vídeo inteiro ser aprovado]: a proporção
do Custki, por plano:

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

**Cortes:** um plano por frase ou meia frase, de 25 a 34 por minuto. Uma
linha do roteiro que passa de 4 s numa imagem só vira dois cortes, numa
palavra do meio da frase (o `"divide"`, parte 5), com outro enquadramento da
mesma imagem ou outra expressão do Kromo. No primeiro minuto do vídeo 01, com
a voz E, isso levou de 20 para 26 cortes por minuto, e o plano mediano, de 3,1
para 2,4 s (o Custki tem 2,3). O usuário escolheu essa versão ("Fica a versão
com mais cortes", 03/12/2026). [usuário escolheu a versão; as 4 s são a minha
leitura da regra]

## 4. As curvas: qual usar em quê

Todas estão em `ferramentas/movimento.py`, com os números do Editor de Curvas
(https://claude.ai/artifact/H2ECMZMyxy2qruahwcCGYR). Veja o desenho de cada
uma no catálogo (`cerebro/biblioteca/biblioteca-visual.html`).

| Curva | Como é | Use em |
|---|---|---|
| linear | velocidade igual do começo ao fim | a deriva lenta da câmera |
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

Medido no Custki "Cidade" [medido]: o caminho da câmera nos planos que andam
mais de 2% parece mais com soco (212 planos), ease out (179), easy ease (101)
e linear (65): o soco seguido da deriva.

## 5. O que o motor sabe fazer (e o nome no `montagem.json`)

Todos aparecem no vídeo `cerebro/biblioteca/catalogo/movimentos.mp4`.

- Peça: `"entra"` (de baixo, da esquerda, da direita, ou pulando), `"acoes"`
  (`pulo`, `pulinho`, `susto`, `treme`, `anda` com `"ate"`, `vira`, `sai`),
  `"respira"`, `"balanca"`, `"fala"`, `"chaves"` (x, base, altura e ângulo em
  qualquer momento, com curva), `"trocas"` (seca, ou com `"funde": 0.2` para
  uma transformação), `"obturador"` (desfoque de movimento; 0 desliga),
  `"zumbi"`, `"espelhar"`, `"sombra"`.
- Câmera: `"camera"` (soco, deriva, zoom_base, profundidade), `"zoom"`,
  `"curva_zoom"`, `"centro"`, `"centro_fim"`, `"tremor"`; `"profundidade"` no
  plano troca a da câmera só nele (1 desliga).
- Legenda: `"legenda"` (`"fonte"`, `"caixa"`: `"baixa"` para minúsculas,
  `"tamanho"`, `"borda"`, `"linha_de_base"` e as `"chaves"` em vermelho).
- Receita: `"base": "cerebro/modelo/montagem-base.json"` traz a receita do
  canal; o json do vídeo só escreve o que é dele.
- Cortes: `"divide": {"em": "palavra", "antes": {...}, "depois": {...}}` corta
  uma linha em dois cortes, na palavra, sem mexer no som; cada metade pode ter
  outro fundo, zoom, centro e outras camadas (o rebobinar e o tremor ficam só
  no primeiro corte). Usado no primeiro minuto do vídeo 01.
- Inserções: `tela` (telão com número ou gabarito), `carimbo`, `xis`, `nota`
  (zero vermelho escrito à mão), `relogio`, `titulo`, `ranking`, efeito
  `lembranca`, `rebobinar`, `clarao` (o clarão do relâmpago).
- Quando entra: as inserções, as ações e as trocas entram numa palavra da
  narração (`"quando": "perigoso"`, com `"atraso"` em segundos) ou quando ela
  termina (`"no_fim": true`); os efeitos sonoros da coluna Som, com
  `"efeitos_em"` no plano. Um estalo, como o do trovão, vai na pausa depois da
  frase (`"no_fim"`): em cima da fala, ele cobre as palavras (medido no
  primeiro minuto do vídeo 01).

## 6. O que ainda não dá para fazer

- **Mexer braços e pernas:** cada pose é uma imagem inteira. Saída: pedir ao
  usuário as poses que a cena precisa, ou uma folha do Kromo em partes
  (cabeça, tronco, braços, pernas) para montar um esqueleto. Ainda não pedida.
- **Boca falando:** os pulinhos na fala fazem o papel. Saída futura: duas
  peças de boca (aberta e fechada) trocadas nas sílabas.
- **Câmera em 3D (girar em volta):** os cenários são imagens paradas. A
  profundidade já é imitada (o personagem recortado anda mais que o cenário,
  `"profundidade"`); girar em volta, não.
- **Personagens que já estão desenhados no cenário** não se mexem. Por isso,
  as cenas novas pedem o cenário vazio e o personagem separado.

## 7. Como conferir uma montagem nossa

1. Monte o B' com `ferramentas/montar_teste.py`.
2. Confira com `python3 -I ferramentas/conferir_padrao.py VIDEO.mp4`: ele mede
   o vídeo como as referências foram medidas (`medir_movimento.py` e
   `medir_cores.py`) e compara com os alvos do canal
   (`cerebro/modelo/alvos.json`): cortes por minuto, plano mediano, soco,
   deriva, cores, volume, música e o ritmo da voz.
   Os cortes por minuto do B' saem do `montagem.json`: nas nossas montagens,
   o detector vê corte onde uma inserção aparece de uma vez (o telão, o
   clarão), e conta a mais (no teste v3, 22 planos onde há 17).
3. Diferença grande: corrija a receita ou a montagem, e anote aqui.
4. Mostre ao usuário. Só o que ele aprovar vira [validado].
