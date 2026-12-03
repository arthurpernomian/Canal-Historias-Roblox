# Plano: a narração do vídeo 01

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Objetivo:** escrever a narração completa do vídeo 01 em `roteiro.md`, com o
que aparece na tela e o som de cada frase, pronta para gerar a voz e montar o
vídeo.

**Como:** a narração segue a história aprovada, bloco por bloco, em 5 partes.
Cada linha da tabela é um plano (um corte): a frase que a voz lê, a imagem e o
som. Um script mede o roteiro (tempo estimado, falas, efeitos) e confere as
regras do C. A parte 1 vai para o usuário antes das outras.

**Ferramentas:** Markdown; Python 3 (só a biblioteca padrão) e pytest.

**Base:** `roteiros/01-zero-vira-zumbi/historia.md`, aprovada em 02/12/2026.
As regras de narração, edição e som vêm do C do Custki
(`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`, itens 4, 5, 7 e 8) e
de `producao/som.md`.

**Quem escreve:** eu, todas as partes, para a voz do Kromo ficar igual do
começo ao fim; no fim, um revisor lê tudo com olhos novos (tarefa 7).
[minha escolha]

## Regras que valem para todas as partes

- **Narrador:** o Kromo, em primeira pessoa, conversando com o espectador. Uma
  voz só faz todos os personagens. [aprovado; do C]
- **Não copiar:** nenhuma frase, piada ou fala do Custki ou da MSA; do C vêm só
  as funções do esqueleto. [usuário]
- **Público:** crianças, a maioria meninos. Sem palavrão. Maldade de personagem
  sempre tem consequência na história.
- **Frases curtas:** de 8 a 13 palavras por frase, em média (Custki: 11).
  [do C] Frases de até 4 palavras: no máximo 1 a cada 8 (Custki: 1 a cada 10).
  A graça da piada vem do corte da imagem, não de um ponto final: a frase pode
  continuar na linha seguinte, e reticências de suspense não terminam a frase.
  [medido na parte 1]
- **Falas entre aspas (“ ”):** na parte 1, que apresenta o mundo, de 5% a 30%
  das palavras (Custki nos primeiros 4:30: 6%); da parte 2 em diante, de 45% a
  60% (Custki depois de 4:30: 55%). [medido no C]
- **Piada:** uma a cada 10 a 20 s, também nas cenas sérias. [do C]
- **Ritmo para estimar o tempo:** 230 palavras por minuto (Custki: 237). Desde
  03/12/2026, a voz vai a 7 sílabas por segundo, a velocidade medida no Custki
  [proposta]; na parte 1, isso dá quase o mesmo tempo de fala (4:33, contra
  4:35 a 230 palavras por minuto), porque as palavras do texto têm, em média,
  1,81 sílaba. O gancho tem palavras mais longas (1,98) e ficou com 38 s de
  fala. A voz
  de verdade será medida no B'; se ela for mais lenta, o vídeo fica mais longo,
  e o texto não muda. Total: 25 min, com 1 min de folga para mais ou para
  menos, cerca de 5.750 palavras.
- **Cortes:** cerca de 25 linhas por minuto nos 2 primeiros minutos, de 14 a 21
  no meio, e de 24 a 30 depois da virada do meio (12:55). [do C]
- **Blocos no tempo:** cada bloco começa perto do tempo da tabela "A sequência
  em uma tabela" da história: até 20 s de diferença nos blocos curtos e 30 s
  nos longos (aproximação e clímax). A volta ao gancho fica perto de 16:40, a
  67% do vídeo.
- **Efeitos sonoros:** de 2 a 3 por minuto no vídeo; até 6 por minuto nos
  trechos de piada. Cada efeito é o som do que a frase acabou de dizer. [do C]
- **Música:** a tabela "Música e efeitos" da história: uma música por trecho,
  trocando nas viradas; paradas de 2 a 6 s; a de 6 s antes da nota no telão.
- **A voz lê o que está escrito:** números, horas e sinais por extenso ("cento
  e doze", "um e meio", "sete da manhã", "cem por cento", "sexto ano"). Na
  imagem e na legenda podem aparecer em algarismos.
- **Quem fala:** cada fala deixa claro quem está falando, pelo texto ("a Duda
  disse") ou pela imagem da mesma linha, porque uma voz só faz todo mundo.
- **Zumbis falam devagar:** fala de zumbi leva "uuuh" e reticências e é curta,
  no máximo 6 palavras por linha.
- **Plantar e pagar:** os 22 itens da tabela "Plantar e pagar" da história
  aparecem perto dos tempos dela.

## Formato do `roteiro.md`

Cada parte começa com `## Parte N · início–fim`; cada bloco, com
`### tempo · nome do bloco`, igual à tabela da história. Dentro do bloco, uma
tabela:

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
| 0:00 | Nesta cidade, quem tira zero vira zumbi. | A quadra da escola; o meteoro em forma de zero brilhando | música: tensa |

- **Tempo:** o começo estimado da linha. Quem preenche é o script
  (`--preencher`); não se digita.
- **Narração:** exatamente o que a voz lê, e nada mais. Falas entre “ ”.
- **Imagem:** o lugar, quem aparece e, entre parênteses, a expressão ou a pose
  do Kromo com o nome da peça do avatar (expressões: feliz, rindo, assustado,
  envergonhado, bravo, triste, chorando, surpreso, apaixonado, piscando,
  pensativo, confiante; poses: andando, correndo, sentado, apontando, braços
  cruzados, pulando, skate, pensando, caído, acenando). Texto que aparece na
  tela vai em MAIÚSCULAS entre aspas. Zoom ou pan só quando importa.
- **Som:** itens separados por `;`:
  - `música: NOME` começa uma música (nomes da tabela da história: tensa,
    cidade, escola, zumbi, Duda, mistério, tensão, mentor, esperança, festa);
  - `música para N s`: a música para e a voz continua;
  - `efeito: o que se ouve`;
  - `pausa N s`: a voz fica em silêncio N s no começo da linha (raro; a imagem
    já aparece).
- Depois de cada bloco, uma linha `Legenda em vermelho: ...` com as
  palavras-chave do bloco.

## O que pode dar errado (e como conferir)

1. **A voz lê errado números e sinais** ("1,5", "7h", "100%"). O script avisa
   quando a narração tem algarismo ou sinal (teste na tarefa 1; conferência em
   toda parte).
2. **No áudio, não dá para saber quem fala.** Regra "quem fala"; o revisor
   procura falas sem dono (tarefa 7).
3. **Uma frase igual à do Custki.** O script procura sequências de 6 palavras
   iguais às da transcrição dele (teste na tarefa 1; conferência em toda
   parte). A transcrição da MSA está em inglês: com ela, a conferência é da
   história, já feita na tabela "Diferente do Custki e da MSA".
4. **O tempo escorrega e a volta ao gancho cai tarde.** O script dá o começo de
   cada bloco; toda parte confere com a tabela da história.
5. **Um trecho longo sem piada.** Ao fim de cada parte, conto as piadas bloco a
   bloco; o revisor lista todo trecho de mais de 20 s sem piada (tarefa 7).

---

### Tarefa 1: o script que mede o roteiro

**Arquivos:**
- Criar: `ferramentas/roteiro_medir.py`
- Criar: `ferramentas/test_roteiro_medir.py`
- Mudar: `ferramentas/LEIAME.md` (seção nova, "7. Medir um roteiro nosso")

**Interfaces que as outras tarefas usam:**
- `ler_linhas(texto: str) -> list[dict]`: uma entrada por linha das tabelas de
  cabeçalho `| Tempo | Narração | Imagem | Som |` (as outras tabelas ficam de
  fora), com as chaves `parte` (último `##`), `bloco` (último `###`),
  `narracao`, `imagem`, `som` e `indice` (número da linha no arquivo).
- `palavras(texto: str) -> int`: divide nos espaços e ignora pedaços sem letra
  nem algarismo.
- `palavras_entre_aspas(texto: str) -> int`: palavras dentro de “…” ou "…".
- `frases(texto: str) -> int`: conta os finais `.`, `!`, `?` e `…` (no mínimo 1
  quando há palavras).
- `efeitos(som: str) -> int`: itens do Som que começam com `efeito`.
- `pausa(som: str) -> float`: os segundos do item `pausa N s` (vírgula ou
  ponto); 0 se não houver.
- `tempos(linhas: list[dict], ppm: float) -> list[float]`: o começo de cada
  linha, em segundos. Cada linha dura a pausa dela mais palavras × 60 / ppm.
- `preencher(texto: str, ppm: float) -> str`: o mesmo texto, só com a coluna
  Tempo de cada linha trocada pelo tempo em `m:ss`.
- `avisos(narracao: str) -> list[str]`: um aviso por palavra com algarismo ou
  sinal (`% + = º ª ° / & $ @ #`) e um aviso "aspas sem par" quando uma fala
  abre numa linha e fecha em outra (cada linha abre e fecha as suas aspas).
- `trechos_iguais(nosso: str, deles: str, n: int = 6) -> list[str]`: as
  sequências de n palavras (minúsculas, sem pontuação) que estão nos dois
  textos.
- `onde(linhas: list[dict], termo: str, ppm: float) -> list[float]`: o começo
  de cada linha em que o termo aparece na narração ou na imagem (sem diferenciar
  maiúsculas).
- Linha de comando:
  `python3 -I ferramentas/roteiro_medir.py ROTEIRO.md [--ppm 230] [--preencher] [--onde TERMO ...] [--comparar TRANSCRICAO ...]`.
  Sem opções, mostra por bloco: começo, duração, palavras, % entre aspas,
  palavras por frase, linhas por minuto e efeitos por minuto; depois o total e
  os avisos. As transcrições do `--comparar` perdem as marcas `[mm:ss]` antes da
  comparação.

- [x] **Passo 1: escrever os testes, que falham**

```python
EXEMPLO = """## Parte 1 · 0:00–4:30

### 0:00 · Gancho

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
|  | Nesta cidade, quem tira zero vira zumbi. | O meteoro | música: tensa |
|  | A diretora gritou: “Dez.” | A diretora | efeito: tique-taque; efeito: tambor |
|  | “Nove.” | “9” no telão | pausa 1,5 s |
|  | E eu pensei: "fui eu." | Close | música para 2 s |

| Parte | Tempo |
|---|---|
| 1 | 0:00 |
"""
# palavras("Nesta cidade, quem tira zero vira zumbi.") == 7; palavras("— ... uuuh") == 1
# palavras_entre_aspas('A diretora gritou: “Dez. Nove.” E "fui eu".') == 4
# frases("Dez. Nove! Oito? E…") == 4
# efeitos("efeito: tique-taque; efeito: tambor; música para 2 s") == 2
# pausa("pausa 1,5 s; efeito: x") == 1.5; pausa("música para 2 s") == 0
# ler_linhas(EXEMPLO): 4 linhas; [0]["bloco"] == "0:00 · Gancho"; [0]["parte"] == "Parte 1 · 0:00–4:30"
# tempos(ler_linhas(EXEMPLO), 60) == [0, 7, 11, 13.5]
# preencher(EXEMPLO, 60): tem "| 0:00 | Nesta cidade", "| 0:11 | “Nove.”" e "| 0:13 | E eu pensei";
#   a tabela "| 1 | 0:00 |" continua igual; preencher(preencher(EXEMPLO, 60), 60) == preencher(EXEMPLO, 60)
# avisos("Minha média era 1,5.") != []; avisos("Seis da manhã, sexto ano, cem por cento.") == []
# trechos_iguais("Eu fui ao mercado comprar pão, sim.", "Ontem eu fui ao mercado comprar pão e leite.")
#   == ["eu fui ao mercado comprar pão"]; com "Eu fui ao mercado comprar." == []
# onde(ler_linhas(EXEMPLO), "DIRETORA", 60) == [7]
```

- [x] **Passo 2: rodar e ver falhar**

`python3 -I -m pytest -q ferramentas/test_roteiro_medir.py` → falha ao
importar `roteiro_medir`.

- [x] **Passo 3: escrever `ferramentas/roteiro_medir.py`** com as funções e a
linha de comando acima. A troca da coluna Tempo mexe só na primeira célula da
linha (expressão regular `^\|[^|]*\|`), para nada mais mudar.

- [x] **Passo 4: rodar e ver passar**

`python3 -I -m pytest -q ferramentas/test_roteiro_medir.py` → todos passam.

- [x] **Passo 5: seção 7 no `ferramentas/LEIAME.md`, commit e push**

### Tarefa 2: Parte 1 (0:00–4:30): gancho, o mundo, o Kromo, o gatilho e o erro

**Arquivos:** criar `roteiros/01-zero-vira-zumbi/roteiro.md` (cabeçalho curto
que aponta para a história e para este plano, e a parte 1).

**Usa:** `roteiro_medir.py` (tarefa 1).

| Bloco | Começa | Palavras (230 por minuto) |
|---|---|---|
| Gancho do futuro | 0:00 | cerca de 135 |
| O mundo em piadas | 0:35 | cerca de 305 |
| O narrador com defeito | 1:55 | cerca de 290 |
| Gatilho de fora | 3:10 | cerca de 95 |
| O erro | 3:35 | cerca de 210 |

A parte termina perto de 4:30, com cerca de 1.035 palavras. Plantados aqui
(`--onde`), com o tempo da tabela "Plantar e pagar": a contagem (0:00), o
recorde (0:50), o meteoro (1:25), o outdoor e o "CONCERTEZA" (1:35), o Seu
Rimaldo (1:45), o alto-falante (2:10), o Funk do Recreio (2:20), o bigode
(2:30), o moletom (2:40), a Duda que nunca ri (2:50), a festa (3:10), o terno
dourado (3:15), a pomba (3:25), o jornal furado (3:45) e o Fornecedor (4:00).

- [x] **Passo 1: escrever a parte 1.** O gancho parte da amostra no fim da
  história, agora com o Kromo.
- [x] **Passo 2: preencher os tempos e medir**
  `python3 -I ferramentas/roteiro_medir.py roteiros/01-zero-vira-zumbi/roteiro.md --preencher`
  e depois o mesmo comando sem `--preencher`, com `--onde` para os plantados e
  `--comparar analises/01-custki-cidade-proibido-cobrir-o-rosto/transcricao.txt`.
  Passa quando: cada bloco começa a até 20 s do alvo; de 8 a 13 palavras por
  frase; de 5% a 30% entre aspas; efeitos de 2 a 6 por minuto em cada bloco;
  nenhum aviso; nenhum trecho igual ao do Custki; cada plantado a até 20 s do
  tempo da tabela.
- [x] **Passo 3: conferir lendo.** Uma piada a cada 20 s, no máximo; toda fala
  com dono.
- [x] **Passo 4: commit e push** (branch da sessão e principal).
- [ ] **Passo 5: mostrar ao usuário** e perguntar se o tom e o formato estão
  bons. **Parar aqui até ele responder.** Os ajustes que ele pedir viram regras
  no topo deste plano antes da parte 2.

### Tarefa 3: Parte 2 (4:30–7:20): encontro e vilão; a prova e o zumbiamento

| Bloco | Começa | Palavras |
|---|---|---|
| Encontro e vilão | 4:30 | cerca de 480 |
| A prova e o zumbiamento | 6:35 | cerca de 175 |

Plantados e pagos: o aviso da Duda (4:35), "lacradas da gráfica" (4:40), o
Vitório de terno dourado (5:00), "o moleque do bigode" (6:00), 112 zumbis
(7:00), "Eu avisei" (7:05). Música: escola; zumbi; 2 s de parada antes do
primeiro "ZERO".

- [ ] Escrever; medir com os mesmos critérios da tarefa 2, mas de 45% a 60%
  entre aspas; `--comparar`; commit e push.

### Tarefa 4: Parte 3 (7:20–12:55): aproximação, oito cenas

Oito cenas de cerca de 160 palavras (1.285 no total). Plantados: a mãe e o
brócolis (7:30), o cursinho de 999 reais (7:50), a piada sem graça da Duda
(8:50), "Oi, zumbi." "Oi, caneta." (9:00), o quase-riso (10:40), a zumbizinha
(12:00). Músicas: zumbi nas cenas de piada; Duda nas cenas dela. É o trecho
mais calmo: de 14 a 21 linhas por minuto.

- [ ] Escrever; medir (45% a 60% entre aspas); `--comparar`; commit e push.

### Tarefa 5: Parte 4 (12:55–18:00): virada do meio, tudo piora, três tentativas, volta ao gancho

| Bloco | Começa | Palavras |
|---|---|---|
| Virada do meio | 12:55 | cerca de 230 |
| Tudo piora | 13:55 | cerca de 230 |
| Três tentativas | 14:55 | cerca de 405 |
| Volta ao gancho | 16:40 | cerca de 305 |

Pagos: o jornal furado vira a papelaria (14:05), o Kauã esquecido no cursinho
(15:30), "duas pessoas riram" (16:20), "FUI EU" antes do zero (17:00). A edição
acelera: de 24 a 30 linhas por minuto. Paradas: 2 s depois de "mochila"; 3 s em
"FUI EU!"; 3 s depois de "Dudumbi".

- [ ] Escrever; medir (volta ao gancho a até 30 s de 16:40); `--comparar`;
  commit e push.

### Tarefa 6: Parte 5 (18:00–25:00): mentor, a prova, clímax, resolução, pergunta, epílogo e fim

| Bloco | Começa | Palavras |
|---|---|---|
| Mentor com segredo | 18:00 | cerca de 345 |
| A prova | 19:30 | cerca de 210 |
| Clímax público | 20:25 | cerca de 595 |
| Resolução | 23:00 | cerca de 190 |
| Pergunta ao público | 23:50 | cerca de 20 |
| Epílogo de recompensas | 23:55 | cerca de 230 |
| Fim | 24:55 | cerca de 10 |

Pagos: todo o resto da tabela "Plantar e pagar". Parada de 6 s antes da nota
no telão (a mais longa do vídeo).

- [ ] Escrever; medir (total de 24 a 26 min); `--comparar`; commit e push.

### Tarefa 7: conferência final

- [ ] Medir o roteiro inteiro: de 24 a 26 min; de 40% a 55% entre aspas no
  total; de 8 a 13 palavras por frase; de 2 a 3 efeitos por minuto; cada item
  de "Plantar e pagar" achado com `--onde` perto do seu tempo; nenhum aviso;
  nenhum trecho igual ao do Custki.
- [ ] Um revisor novo lê a história e o roteiro e lista: trechos de mais de
  20 s sem piada; falas sem dono; erros de continuidade (dias da semana, quem
  sabe o quê e quando); o que não combina com um público de crianças; o que
  foge da história aprovada.
- [ ] Corrigir, medir de novo, commit e push. Atualizar o `DECISOES.md`
  (narração pronta, esperando aprovação) e mostrar ao usuário.
