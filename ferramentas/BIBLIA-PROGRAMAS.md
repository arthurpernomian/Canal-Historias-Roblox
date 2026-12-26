# Os programas da bíblia padrão (26/12/2026)

[usuário, 26/12/2026]: "essa biblia precisa ser usada junto com programas. faça uma lista e ajuste de acordo com a necessidade da biblia".

A bíblia padrão é a revisão das identidades (`cerebro/biblia/BIBLIA-PADRAO.md`; inteira em
`docs/recebidos/revisao-identidades-2026-12-26/`). Esta é a lista de **todos os programas que ela usa**, para que serve cada um, quais
achados da revisão ele resolve e o estado depois dos ajustes. Os códigos F1 a F14 são os da revisão; R01 a R46 são os achados
(`01-Achados.csv`).

Rode sempre com `python3 -I`. Antes de medir numa máquina nova: `python3 -I ferramentas/verificar_dependencias.py`.

## 1. A base comum (novo)

| Programa | Para que serve na bíblia | Achados |
|---|---|---|
| `biblia_comum.py` | O endereço único das definições: lista de cortes com estado (bruto, retido, validado), janelas [ini, fim), taxa = 60 × fronteiras ÷ segundos, formato único de fala e de tabela de planos, ocupação pela união, razão segura, matiz circular, sílabas em português, hash e versão de cada medida | R01, R08, R12, R18, R19, R22, R23, R30, R35, R45, R46 |

## 2. Medir uma referência (análise frame a frame)

| # | Programa | Para que serve | Achados resolvidos | Estado |
|---|---|---|---|---|
| F1 | `quadro_a_quadro.py` | Lê todos os frames: corte candidato, câmera, luz, cor; `--planos` agrupa em planos e grava a lista única de cortes (`-eventos.csv`) | R01, R12, R15, R16 (parte do F1), R17, R35 | ajustado |
| F2 | `medir_movimento.py` | Câmera, sujeito e erro por plano; impulso e percurso | R15, R16, R25 (importação), R37 | ajustado |
| F3 | `medir_cores.py` | Paleta por plano, com recorte opcional | R18, R34, R35 | ajustado |
| F4 | `audio_faixas.py` | Separa voz e resto (Demucs), mede níveis, eventos e batida | R13, R21, R44 | ajustado |
| F5 | `transcrever_local.py` | Fala com o tempo de cada palavra (faster-whisper, na CPU) | R19 | ajustado |
| F6 | `folhas_planos.py` | Folhas de frames para triagem e sequência completa de um trecho | R18, R27 | ajustado |
| F7 | `analises/10-formatos/scripts/` (`_comum.py`, `comeco_3s.py`, `resumir_referencias.py`, `metricas_por_formato.py`, `medir_lote.sh`) | Lote do Drive, consolidação, começo de 3 s e métricas por formato | R01, R14, R22, R23, R25, R30, R40, R41 | ajustado |
| F8 | `medir_voz.py` | Velocidade, pausas, tom e interpretação da voz | R19, R20, R22, R23 | ajustado |
| — | `resumo_referencias.py` | Tabela de uma pasta de medições | R01, R13, R14, R17, R35 | ajustado |
| F12 | `avaliacao_humana.py` (novo) | A ficha da avaliação humana (2 avaliadores às cegas), comparação, kappa, precisão e sensibilidade do detector | R02, avaliação humana repetível | ajustado |
| F14 | ffmpeg e ffprobe | Decodificar, medir volume (ebur128) e pico verdadeiro | — | ferramenta externa |

## 3. Produzir e conferir um episódio

| # | Programa | Para que serve | Achados | Estado |
|---|---|---|---|---|
| — | `manifesto.py` (novo) | Grava e confere as versões das 3 identidades, da Bíblia do formato e dos ativos; acha o arquivo que mudou entre sessões | R45, R05, R06, R28 | ajustado |
| — | `medir_ritmo.py` (novo) | O ritmo da montagem na ficha, no esboço ou no vídeo pronto: cortes por minuto contra a regra do formato, cortes no fim de frase contra o acaso, variação, planos curtos e longos, cortes no meio da frase fora de rajada (coluna Função) | decisão do usuário de 26/12 (17 a 26) | novo |
| — | `linha_do_tempo.py` (novo) | Uma linha do tempo única com cortes, palavras, planos e eventos de som | 2ª mudança da revisão, R19 | ajustado |
| F10 | `conferir_acoes.py` | Conferência das ações: 6 frames por momento, lê os dois formatos de fala | R03 | ajustado (versão 2) |
| — | `mixar_som.py` | Mixagem por mapa; mede o pico verdadeiro no arquivo final; mostra a configuração e para se faltar campo | R04, R24 | ajustado |
| F9 | `roteiro_medir.py` | Mede o roteiro (palavras, tempo previsto) | — (não veio no pacote da revisão) | sem mudança |
| — | `conferir_padrao.py` | O padrão do canal no vídeo pronto | — | sem mudança |

## 4. Depois de postar

| # | Programa | Para que serve | Achados | Estado |
|---|---|---|---|---|
| F11 | `desempenho_youtube.py` | Desempenho: separa percentual visto, duração vista e escolha no feed; registra a hipótese antes de postar | R10, R11 | ajustado |

## 5. Instalação

| Programa | Para que serve | Achados |
|---|---|---|
| `verificar_dependencias.py` (novo) | Confere módulos, ffmpeg e a importação de cada programa da lista, rodando de outra pasta | R25 |

## 6. Situação de cada um dos 46 achados (26/12/2026)

**Teste de ponta a ponta com vídeo real:** o F1 corrigido, rodado no Stone Maker do Baseplate (N0mHaSxXqCI), deu **9.878 frames, 88
planos, 87 cortes, 164,63 s e 31,7 por minuto**, os mesmos números que a revisão reproduziu (R12). O mixador corrigido, no mapa do S18, deu
−1,2 dBTP e −11,8 LUFS. Os testes automáticos: **226 passam** (eram 154 antes deste trabalho). `verificar_dependencias.py`: tudo ok.

| Achado | Gravidade | Situação | Onde |
|---|---|---|---|
| R01 | crítico | **corrigido** nos programas: lista única de eventos com estado; todas as taxas saem dela | `biblia_comum`, F1, F7, `resumo_referencias` |
| R02 | crítico | **parcial**: corte é candidato, há estado validado e a avaliação humana mede o detector; falta fazer o teste cego com fronteiras conhecidas (precisa de pessoas) | F1, `avaliacao_humana` |
| R03 | crítico | **corrigido** | F10 v2 |
| R04 | crítico | **corrigido** | `mixar_som` |
| R05 | crítico | **corrigido no processo**: o manifesto registra direitos e bloqueia com reivindicação ativa | `manifesto`, skills |
| R06 | grave | **aberto (documento)**: `cerebro/identidades.md` ainda conta a capa como 3ª identidade | — |
| R07 | grave | **aberto (documento)**: falta um registro por vídeo com origem, grupo, mecanismo, borda e exclusão | — |
| R08 | grave | **corrigido** nas janelas [ini, fim) e na rotina das skills | `biblia_comum`, skills |
| R09 | grave | **pendente do usuário**: os conflitos estão escritos em cada skill | skills |
| R10 | grave | **corrigido no programa** (hipótese registrada antes de postar); textos antigos ainda falam em causa | F11 |
| R11 | grave | **corrigido no programa**: percentual visto, duração vista e escolha no feed separados | F11 |
| R12 | grave | **corrigido**: a medida guarda hash e versão; o número foi reproduzido | F1 |
| R13 | grave | **corrigido** (o áudio mudo continua com código 2, que os lotes antigos esperam) | F4 |
| R14 | grave | **corrigido** | F7, `resumo_referencias` |
| R15 | grave | **corrigido** | F1, F2 |
| R16 | grave | **corrigido** no F1; no F2 o estado faltante está em `camera_estado`, mas as colunas antigas mantêm valores neutros por causa do `conferir_padrao` | F1, F2 |
| R17 | grave | **corrigido** (coluna `branco_faixa`); legenda de verdade só por marcação humana | F1 |
| R18 | grave | **corrigido** | `biblia_comum`, F3, F6 |
| R19 | grave | **corrigido** | `biblia_comum`, F5, F8, F10, `mixar_som`, `linha_do_tempo` |
| R20 | grave | **corrigido** | F8 |
| R21 | grave | **parcial**: BPM sem pulso fica vazio e a diferença de nível é pareada; música e efeitos continuam juntos na faixa sem voz | F4 |
| R22 | grave | **parcial**: sílabas do português melhoradas e idioma registrado; falta calibrar contra transcrição feita à mão | `biblia_comum`, F8 |
| R23 | grave | **corrigido** | `biblia_comum`, F7, F8 |
| R24 | grave | **corrigido** | `mixar_som` |
| R25 | grave | **corrigido** | `verificar_dependencias`, F7, F2 |
| R26 | grave | **aberto (documento)**: a ficha de planos ainda não separa vista, hipótese e valor do projeto | — |
| R27 | grave | **corrigido** | F6 |
| R28 | grave | **parcial**: ordem de autoridade e manifesto feitos; o índice das identidades ainda mistura estados | `cerebro/formatos/LEIAME.md` |
| R29 | grave | **parcial**: as skills citam o recorte; as análises antigas ainda não | skills |
| R30 | grave | **corrigido** | `biblia_comum`, F7 |
| R31 | grave | **aberto**: classificação de público e recursos disponíveis por teste | — |
| R32 | moderado | **aberto**: tabela externa ligando cada item da Bíblia a campo, dono e teste | — |
| R33 | moderado | **aberto**: o catálogo revisado (`02-Catalogo.csv`) ainda não substituiu o atual | — |
| R34 | moderado | **corrigido** | F3 |
| R35 | moderado | **corrigido** | `biblia_comum`, F1, F3 |
| R36 | moderado | **corrigido** na identidade visual (faixa 0,44 a 0,69) | `cerebro/identidade-visual.md` |
| R37 | moderado | **corrigido** no F2 (definições em segundos, líquido e percorrido) | F2 |
| R38 a R42 | moderados | **abertos (documentos)**: contas e definições dentro das análises de formato | `analises/10-formatos/` |
| R43 | moderado | **aberto**: a ficha ainda não separa contagem prevista, visível e presente | — |
| R44 | moderado | **corrigido** no F4 (por canal, conjunto e mono) | F4 |
| R45 | moderado | **corrigido** | `manifesto` |
| R46 | leve | **corrigido** | `biblia_comum` |

**Resumo:** 28 corrigidos, 5 parciais, 1 pendente do usuário e 12 abertos, a maioria em documentos e não em programas.

**Atenção:** as medidas antigas (`analises/07` a `10`) foram feitas com os programas de antes. Os números novos não se comparam direto com
os antigos sem medir de novo.
