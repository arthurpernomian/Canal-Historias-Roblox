# Kromo · Revisão dos métodos de análise de conteúdo e identidade visual

**Parecer final · 25 de dezembro de 2026**  
Pacote de 25/12/2026 · Bíblia de produção audiovisual 2.4 · 2 achados críticos, 11 graves e 3 moderados

## O que os dois programas originais medem

**Os dois procuram cortes secos ao longo do mesmo vídeo.** A diferença está no sinal usado para reconhecer a troca de plano. O 05 compara as cores do quadro todo. O 10 mede a mudança de brilho em posições correspondentes. A separação em planos serve à análise geral no 05 e ao estudo do movimento no 10. Nenhum deles recebeu uma parte diferente do vídeo neste teste.

Executei os programas de `metodos-de-analise.zip` sem alterações. No vídeo `primeiro-minuto.mp4`, de 24,833 s, as 7 marcações do 05 coincidiram quadro a quadro com 7 das 10 marcações do 10. **Há 10 instantes distintos.** As 3 marcações exclusivas do 10 incluem duas trocas claras de plano e um reenquadramento com desfoque. A análise visual dos 745 quadros identificou 8 cortes claros e 2 casos que dependem do projeto de edição.

O relatório de **30,5 cortes/min** no controle sem cortes veio da conta do resumo do 05. **O detector registrou zero.** A seção A04 mostra como o erro de cálculo pode tanto inflar a taxa quanto esconder um corte perdido. Este parecer documenta os defeitos e as correções propostas. Os programas entregues para revisão permanecem intactos.

| Onde conferir | Conteúdo |
|---|---|
| `01-Resultado-dos-cortes.pdf` | Linha do tempo comparada, pares de quadros antes e depois das 10 mudanças, taxas e testes. |
| `02-Revisao-completa.md` | Este parecer, com os 16 achados, decisões de uso e critérios de validação. |
| `03-Video-Kromo` | Tabelas das 10 mudanças e dos 745 quadros, resultados de cada programa e instruções de conferência. |
| `04-Controles` | Cinco vídeos sintéticos com 50 cortes definidos na montagem e as respostas dos dois programas. |
| `05-Prova-de-2s` | Testes originais do módulo 05 com zero e um corte, separados da série de 50 cortes. |

## Decisão de uso

**Use o pacote para planejar histórias, dirigir cenas e formular testes. Suspenda a aprovação automática de vídeos por essas métricas até corrigir e recalibrar as ferramentas.** A primeira medida é isolar o processamento de áudio. Em um teste controlado, a rotina reutilizou áudio de outra duração e apagou um arquivo que não tinha criado.

A falha mais importante para a identidade do canal apareceu em dois vídeos de controle. Em um, só um objeto se movia. No outro, a imagem inteira se deslocava. A ferramenta indicou a mesma velocidade de câmera, 10,91% da largura por segundo, e movimento residual mediano zero nos dois. Usar essa saída para orientar o animador pode levá-lo a mover a câmera quando o gesto do personagem é que precisa mudar.

| Decisão | O que fazer agora |
|---|---|
| Preservar | A Bíblia 2.4 intacta, a separação entre Shorts e longos, a volta à referência original, a análise da função de cada cena, as provas de cenário e o padrão B de áudio registrado como aprovado. |
| Corrigir primeiro | Proteger arquivos preexistentes, impedir avisos falsos de conclusão, identificar a versão real de cada vídeo e conferir os tempos antes de agregar as medições. |
| Recalcular | Cortes, níveis simultâneos de voz e fundo, movimento da imagem, cor, ocupação de legendas e entonação por janela. Manter os números antigos identificados como históricos. |
| Testar como hipótese | Oito passos do Kromo Lore, estética Mundo Grande, ritmo do Kromo Ligeiro, R6 de Cinema e capas de Emoção Dirigida. Evitar misturar essas alternativas no primeiro ensaio. |
| Não concluir com o pacote | Que uma diferença de câmera, velocidade de fala ou mixagem causou o desempenho de S09 e S10. Faltam resultados comparáveis do canal e um teste que separe as mudanças. |

**Por onde começar.** Para produzir o próximo vídeo, use a sequência da seção 3. Para corrigir os programas, siga a ordem de retomada no final. Os achados A01 a A16 têm localização, impacto, correção e teste de aceite.

| Seção | Para quem | O que resolve |
|---|---|---|
| 1 · A01 a A09 | Programação e edição | Segurança dos arquivos, tempo, cortes, câmera, cor, voz e som |
| 2 · A10 a A16 | Direção, roteiro e publicação | Identidade visual, narrativa, retenção, capa, versões e dados públicos |
| 3 · Próxima análise | Equipe de produção | Passo a passo, ficha de análise, exemplo original de 36 s e provas do S11 |
| 4 · Testes | Responsáveis pela conferência | Controles já executados e como validar os programas em vídeos reais |
| 5 · Continuidade | Coordenação do projeto | Situação dos 14 módulos e ordem das correções |

**Como ler as siglas do projeto.** B é o vídeo de referência publicado. C é a ficha que reúne as decisões necessárias para produzir algo equivalente em função e qualidade. B′ é o trecho original de teste, reservado à equipe. A identidade do Kromo precisa sobreviver a mudanças de história, cenário e câmera. Uma semelhança de números, sozinha, não demonstra essa capacidade.

**Cobertura real.** O ZIP contém 31 arquivos, sendo 16 Markdown, 12 Python e três Bash. O índice externo é idêntico, byte a byte, ao interno. Examinei as 14 pastas, confrontei as instruções com as implementações e fiz testes locais. Na Bíblia, conferi a estrutura e os trechos que regem estes métodos. O parecer trata do uso da Bíblia pelo Kromo. Não revalidei cada exemplo histórico ou artístico da obra. Os números de linha incluem linhas em branco e referem-se aos arquivos originais. A notação `05/quadro_a_quadro.py` indica a pasta iniciada por 05 e o arquivo de mesmo nome. **Índice** indica o arquivo *LEIA PRIMEIRO*.

**Limite da revisão.** O pacote original de métodos não inclui os vídeos, as tabelas individuais de medição, os projetos 3D, as faixas originais ou o Analytics. Na verificação adicional, localizei na Biblioteca um vídeo do Kromo chamado `primeiro-minuto.mp4`. Usei esse arquivo, separado do ZIP, para o teste de A04. Sem o projeto de edição, não é possível confirmar se é a versão aprovada ou se corresponde exatamente ao arquivo citado no manual. O teste não reconstitui os resultados históricos de Ryex, Custki, S09 ou S10.

---

## 1. Correções nas medições e nos programas

### A01 · Uma execução pode misturar áudios e apagar material anterior

**Crítico · Risco de perda de dados e contaminação das medições · Confiança alta, reproduzido**  
`05/audio_faixas.py`, linhas 30–38, 64–74 e 133–139. `05/audio_todos.sh`, linhas 9–15.

O programa reutiliza `mix.wav` se o arquivo existir. A presença de `vocals.wav` basta para pular a separação. Ao terminar sem a opção de manter os arquivos, remove toda a pasta `faixas` e o arquivo de mixagem. Não verifica a origem dos itens removidos. A lógica de pular uma saída de áudio pelo simples fato de haver um resumo anterior amplia esse risco.

**Prova executada.** Em uma pasta temporária própria, coloquei quatro faixas artificiais e uma mistura de 3 s, mais uma nota de teste sem relação com o áudio. Informei como entrada um vídeo de 2 s sem áudio. O programa terminou com código zero, declarou 3 s e 90 linhas de áudio para 60 quadros de vídeo. A nota e o WAV preexistentes desapareceram. Nenhum arquivo do usuário participou do teste.

**Correção para a próxima cópia do programa**

1. Receber uma pasta de saída para relatórios e criar, dentro de uma área de trabalho, uma pasta temporária exclusiva por execução. Usar [TemporaryDirectory do Python 3.12](https://docs.python.org/3.12/library/tempfile.html#tempfile.TemporaryDirectory).
2. Antes de separar, conferir se a entrada contém áudio. Se estiver ausente, registrar “sem faixa na origem”. A análise visual pode prosseguir.
3. Extrair e separar apenas na pasta recém-criada. Exigir todas as faixas previstas, conferir frequência de amostragem, canais, duração e início temporal. Não usar o menor comprimento para esconder uma discrepância.
4. Publicar as tabelas em uma pasta nova, identificada pelo vídeo e pela execução, somente depois de validar a saída. Se for preciso guardar WAVs, copiar os que esta execução criou para um destino novo. Limpar apenas os temporários próprios.
5. Permitir reaproveitamento somente com identidade da entrada, versão do modelo, parâmetros e conjunto completo de arquivos iguais aos do registro anterior. Uma troca de ordem na pasta nunca deve mudar qual áudio pertence à imagem.

**Teste de aceite.** Repetir a prova acima. A nota e os WAVs antigos devem permanecer intactos. Para o vídeo mudo, espera-se “áudio indisponível”. Para dois vídeos com áudio e durações distintas, os resultados devem fazer referência às respectivas entradas. Usar `--manter-wav` isoladamente preserva os arquivos, mas ainda permite a mistura indevida.

### A02 · O lote pode anunciar “pronto” após uma falha

**Crítico · Falha de execução e rastreabilidade · Confiança alta, reproduzido**  
`05/medir_todos.sh`, linhas 3–20. `05/audio_todos.sh`, linhas 3–16. `05/resumo_referencias.py`, linhas 62–76. `06/medir.sh`, linhas 4–16. `06/LEIAME.md`, linhas 7–16. `03/kromo-lore.md`, linhas 11–15.

Em cópias de teste, substituí os caminhos locais por diretórios inexistentes e rodei cada lote em pasta vazia. Os três terminaram com código **0**. O primeiro imprimiu “r1 pronto” e “c1 pronto”. O de comparação anunciou conclusão dos quatro vídeos. A última mensagem bem-sucedida pode ocultar o erro dos comandos anteriores.

**O resumo também pode omitir resultados.** Simulei duas entradas, com áudio disponível só na segunda. O JSON preservou o andamento dessa entrada. A tabela Markdown omitiu a linha inteira porque usa as chaves do primeiro vídeo. Obter a união dos campos de todas as entradas, preservar a identificação do vídeo e distinguir “ausente”, “falhou” e “não se aplica”. Inverter a ordem da lista precisa manter as mesmas informações.

**O caso Whirlpool exige uma correção própria.** A documentação relata uma primeira versão parcial, de 42 s, e uma posterior, de 141 s, com áudio. O comando entregue para `g1` mantém `sem-audio` e escolhe por nome com curinga. O arquivo `medir-g1.sh` citado como correção não está no ZIP. O histórico permite que a segunda medição tenha sido feita. O pacote não permite reproduzi-la por esse comando.

**Correção.** Usar uma tabela de entradas com identificador estável, arquivo exato, papel, canal, formato, idioma e versão. Criar diretórios antes dos redirecionamentos. No Bash, ativar `set -euo pipefail`, habilitar `nullglob`, exigir ao menos uma entrada válida e tratar os erros de cada etapa explicitamente. Não usar a posição do arquivo no diretório como identificador permanente. Em Python, conferir a saída de cada subprocesso e rejeitar um quadro incompleto. Salvar o resultado final somente depois de conferir o número de quadros e os arquivos esperados.

**Teste de aceite.** Pasta vazia, dois candidatos para o mesmo ID, arquivo parcial, falha do decodificador e CSV ausente devem gerar motivo explícito e impedir o estado “concluído”. Publicar separadamente a situação da imagem e do som. Para `g1`, validar a versão integral antes de incorporar qualquer número de áudio à comparação.

### A03 · Ler todos os quadros exige preservar o tempo de cada um

**Grave · Falha de sincronização · Confiança alta, reproduzido**  
`05/quadro_a_quadro.py`, linhas 30–60, 106–120 e 125–128. `05/audio_faixas.py`, linhas 23–27, 46–53, 80–100 e 109–115. `10/medir_movimento.py`, linhas 31–51, 149–150 e 368–370. Bíblia, linhas 86 e 125–129.

Em um vídeo com cadência variável, o FFprobe decodificou **40 quadros**. Os dois leitores entregaram **59**. As ferramentas fazem a conta pelo índice dividido pela taxa informada. O próprio [FFmpeg descreve r_frame_rate como uma estimativa](https://ffmpeg.org/doxygen/trunk/structAVStream.html). Um arquivo pode indicar 30 quadros por segundo e conter intervalos de 33 e 100 milissegundos.

**Correção testada em parte.** No controle, usar a saída `-fps_mode passthrough` devolveu exatamente 40 quadros. O fluxo bruto de pixels não leva consigo os tempos de apresentação. É necessário associar cada quadro ao seu instante original, chamado PTS, obtido pelo decodificador ou por uma leitura paralela com [FFprobe, opção show_frames](https://ffmpeg.org/ffprobe.html#Main-options). A [documentação do FFmpeg sobre sincronização](https://ffmpeg.org/ffmpeg.html#Advanced-options) explica a diferença entre preservar e regularizar a cadência.

```bash
ffprobe -v error -select_streams v:0 -show_frames \
  -show_entries frame=best_effort_timestamp_time,duration_time -of json "$video"
ffmpeg -v error -i "$video" -map 0:v:0 -vf scale=270:152:flags=area \
  -fps_mode passthrough -f rawvideo -pix_fmt bgr24 -
```

O segundo comando é o exemplo do controle horizontal. Sua saída deve alimentar o leitor de pixels. Calcular a altura pela proporção real em cada projeto. Na análise da fala, preservar a diferença de início entre áudio e vídeo. Para cada quadro, medir do seu PTS até o próximo, excluindo a fronteira final. Para o último, usar a duração confirmada do quadro ou o fim verificado do fluxo. Se houver lacuna, registrá-la.

**Teste de aceite.** Exigir correspondência de tempos e contagem, além de um marcador sonoro conhecido no começo, meio e fim. O controle de 40 quadros precisa manter o último início em 1,900 s. Não aprovar só porque o número de linhas fechou.

### A04 · A taxa de cortes está calculada como taxa de planos

**Grave · Erro de fórmula e de classificação · Confiança alta, reproduzido**  
`05/resumo_referencias.py`, linhas 15–30. `05/quadro_a_quadro.py`, linhas 25–27, 65, 106 e 123–135. `10/medir_movimento.py`, linhas 149–162 e 321–330. `07/LEIAME.md`, linhas 31–45. `09/LEIAME.md`, linhas 28–47.

Em um vídeo contínuo dividido apenas por cortes secos, dois planos adjacentes têm uma fronteira. O módulo 05 ainda divide pelo instante inicial do último quadro, deixando sua duração de fora. No teste de 60 quadros a 30 qps, usou 1,9667 s. O campo arredondado de duração aparece como 2,0 s e esconde a diferença.

| Vídeo de controle de 2 s | Taxa correta | Módulo 05 | Módulo 10 |
|---|---:|---:|---:|
| Imagem parada e texturizada | 0 | 30,5 | 30,0 |
| Um corte de vermelho para verde em 1 s | 30 | 61,0 | 60,0 |
| Um corte entre imagens com as metades vermelha e azul invertidas | 30 | 30,5 | 60,0 |

A terceira linha quase acerta por coincidência. O detector 05 perdeu a mudança espacial, pois as duas imagens têm o mesmo histograma de matiz e saturação. Também perdeu o corte de preto para branco. Em outro controle, um flash verde de um quadro entre quadros vermelhos gerou dois planos no 05 e três no 10. A regra de três quadros do 05 eliminou só uma borda do flash. No controle vertical imóvel de 2 s a 60 qps, as saídas ainda indicaram 30,3 e 30,0 cortes/min, respectivamente.

**Origem do valor 30,5.** O vídeo sem corte repete uma imagem por 60 quadros. Comparei os pixels dos quadros decodificados com a imagem de origem e entre vizinhos. Nas 59 comparações sucessivas, nenhum pixel mudou. O campo `corte` somou zero e a tabela de planos teve uma linha. O resumo do 05 fez `1 × 60 ÷ 1,9667 ≈ 30,5`. Com os cortes observados e os 2 s completos, a taxa é zero. Os arquivos de conferência estão em `05-Prova-de-2s`.

**Correção proposta para o cálculo dos dois resumos**

```python
duracao_s = fim_exclusivo_s - primeiro_pts_s
if duracao_s <= 0:
    raise ValueError("Duração inválida")
cortes_por_min = 60 * cortes_secos_confirmados / duracao_s
planos_por_min = 60 * numero_de_planos / duracao_s
```

Se o único tipo de fronteira for corte seco e não houver lacunas, pode-se usar `numero_de_planos - 1` por vídeo. Em uma coleção, descontar uma abertura por vídeo. Os 5.068 planos em 63 Shorts e 7.619 s dariam **5.005 fronteiras internas e 39,41 por minuto**, sob essa condição. A mediana individual dos 63 continua desconhecida sem as linhas de origem. Não substituir toda ocorrência de 40 por 39,41.

**Validação do detector.** Comparar também a mudança de brilho e a estrutura em regiões. Inspecionar a sequência anterior, o candidato e a recuperação posterior. Marcar corte seco, transição gradual, chicote, flash e dúvida em classes próprias. Conferir se a mudança persiste. Um plano curto pode ser intencional. A [documentação do PySceneDetect sobre AdaptiveDetector](https://www.scenedetect.com/docs/latest/api/detectors.html) oferece um comparador para movimentos rápidos. Ele também precisa ser testado nas imagens do canal.

#### A04 · Comparação no vídeo do Kromo

O índice que acompanha o pacote explica os dois usos. `05/quadro_a_quadro.py` mede luz, cor, câmera e ritmo de edição. `10/medir_movimento.py` divide o vídeo em planos para estudar os movimentos dentro de cada um. No 10, o rastreamento da câmera recomeça quando aparece um corte. A máscara da faixa de legenda pertence ao rastreamento. A detecção de cortes usa o quadro reduzido inteiro.

**Como conferi.** Numerei os quadros a partir de 1 e revisei a sequência em folhas de contato. Registrei oito mudanças claras e duas dúvidas antes de confrontar a lista com os dois resultados. Conferi os pares consecutivos em tamanho maior. Considerei corte claro a troca abrupta para outra composição ou ponto de vista, inclusive na mesma cena. A entrada de uma palavra, do carimbo “FALSO” ou do X sobre a festa, sozinha, não contou. Isolei duas mudanças de escala e desfoque que conservam o fundo reconhecível. A linha do tempo do editor permitiria verificar se houve mudança de plano nesses dois pontos. Esta classificação visual é uma referência de conferência, sujeita a revisão.

**Regras executadas.** O 05 compara histogramas de matiz e saturação por distância de Bhattacharyya. Marca `dif_hist > 0,45` e aplica uma regra de distância mínima de três quadros ao formar os planos. Nenhum dos sete pontos foi removido por essa regra. O 10 compara imagens reduzidas a 96 × 54 em cinza, suavizadas, pela média das diferenças absolutas entre pixels correspondentes. A média precisa superar 22 e também três vezes a mediana das últimas 15 diferenças, ou das disponíveis, mais 6. O maior dos dois limites foi 22 nas dez linhas abaixo. **Cada coluna de diferença tem escala própria.**

| Quadro | Tempo (s) | Mudança observada | Corte visual | Dif. 05 | Dif. 10 | Quem marcou |
|---:|---:|---|---|---:|---:|---|
| 51 | 1,6667 | Da prova em sala ao corredor | Claro | 0,6678 | 51,044 | 05 e 10 |
| 83 | 2,7333 | Do corredor ao refeitório | Claro | 0,5099 | 39,571 | 05 e 10 |
| 176 | 5,8333 | Do refeitório ao pátio com a multidão | Claro | 0,4299 | 49,688 | **Só o 10** |
| 291 | 9,6667 | O pátio muda de escala e fica desfocado antes de Kromo entrar | Em aberto | 0,2120 | 30,955 | **Só o 10** |
| 324 | 10,7667 | De Kromo em primeiro plano à diretora com megafone | Claro | 0,6247 | 51,762 | 05 e 10 |
| 373 | 12,4000 | Da diretora em close ao plano aberto com o gabarito | Claro | 0,5249 | 62,121 | 05 e 10 |
| 464 | 15,4333 | O telão fica vazio e o palco muda de escala e foco | Em aberto | 0,4622 | 43,763 | 05 e 10 |
| 535 | 17,8000 | De Kromo ao aviso da festa na quadra | Claro | 0,5776 | 42,240 | 05 e 10 |
| 585 | 19,4667 | Do aviso da festa aos alunos no pátio | Claro | 0,5242 | 39,173 | 05 e 10 |
| 691 | 23,0000 | Da multidão com o palco ao ângulo voltado para o relógio | Claro | 0,3178 | 48,299 | **Só o 10** |

Os cortes do refeitório para o pátio e da vista do palco para a do relógio ficaram abaixo de 0,45. O 05 perdeu os dois. O reenquadramento do quadro 291 também ficou abaixo do limite. No 464 a diferença foi 0,4622 e os dois o marcaram. A decisão de contar os dois reenquadramentos altera o resultado da conferência.

| Base de comparação | Eventos | Taxa por minuto | O 05 localizou | O 10 localizou |
|---|---:|---:|---:|---:|
| Só os cortes claros | 8 | 19,3 | 6 de 8 | 8 de 8 |
| Cortes claros mais os dois reenquadramentos | 10 | 24,2 | 7 de 10 | 10 de 10 |

A primeira linha deixa os dois casos duvidosos fora da avaliação. O 05 marcou um deles e o 10 marcou ambos. A segunda linha ilustra o que aconteceria se a montagem confirmasse os dois como cortes. A taxa usa a duração integral do vídeo, `745 ÷ 30` segundos.

| Etapa | Módulo 05 | Módulo 10 |
|---|---:|---:|
| Soma da coluna `corte` | 7 | 10 |
| Número de planos | 8 | 11 |
| Cálculo que aparece no resumo | 8 × 60 ÷ 24,8 | 11 × 60 ÷ (745 ÷ 30) |
| Taxa exibida pelos programas | 19,4 | 26,6 |
| Taxa por minuto usando apenas as marcações e a duração integral | 16,9 | 24,2 |

O valor de 19,4 do 05 ficou próximo dos 19,3 da leitura visual estrita por compensação entre erros. O programa deixou passar dois cortes claros, marcou uma das dúvidas e acrescentou o plano inicial na fórmula. A comparação por instante revela o que a taxa agregada esconde.

#### A04 · Teste com montagem conhecida

A série separada de cinco controles contém 3.300 quadros e 50 cortes inseridos antes da análise. A comparação exigiu acerto no primeiro quadro do novo plano. A taxa de referência é 30 cortes/min em cada controle. As duas últimas colunas mostram o que cada resumo informou em cortes/min.

| Controle | 05 localizou | 10 localizou | Resumo 05 | Resumo 10 |
|---|---:|---:|---:|---:|
| Cartões, 60 s a 30 qps | 30 de 30 | 30 de 30 | 31,0 | 31,0 |
| Cartões, 10 s a 30 qps | 5 de 5 | 5 de 5 | 36,1 | 36,0 |
| Movimento, 10 s a 60 qps | 5 de 5 | 5 de 5 | 36,1 | 36,0 |
| Imagem espelhada, 10 s a 30 qps | 0 de 5 | 5 de 5 | 6,0 | 36,0 |
| Mudança de cor com brilho semelhante, 10 s a 30 qps | 5 de 5 | 0 de 5 | 36,1 | 6,0 |

**Cada detector localizou 45 de 50 cortes, sem marcações extras nestes controles.** Os primeiros 40 cortes foram reconhecidos pelos dois. Nos últimos dez, o 05 falhou nas inversões de posição e o 10 nas mudanças de cor com tons de cinza semelhantes. Os 90% medem a proporção de cortes encontrados neste conjunto artificial. Não permitem estimar a taxa de acerto do canal.

**Decisão de uso.** Trate a saída de cada módulo como uma lista de candidatos. Para comparar, alinhe pelo primeiro quadro do novo plano, registre cada instante uma vez e confira as discordâncias. Revise também trechos sem marcações, pois ambos podem perder a mesma mudança. Para uma contagem editorial final, confira a montagem e classifique os casos em aberto. A correção aritmética e a validação do detector são tarefas separadas. Nenhum detector substituto foi aprovado neste parecer.

### A05 · O rastreio pode atribuir à câmera um gesto do personagem

**Grave · Falha de identificação e de comparação · Confiança alta, reproduzido**  
`05/quadro_a_quadro.py`, 66–88 e 125–149. `05/resumo_referencias.py`, 20–40. `10/medir_movimento.py`, 70–92, 111–131, 142–191, 206–287 e 329–346. Interpretações em `05/LEIAME.md`, 41–55, `06/LEIAME.md`, 24–35 e 62–68, `04/kromo-3d.md`, 47–52, e `09/LEIAME.md`, 52–68.

O módulo 05 estima uma transformação que explica o deslocamento dos pontos rastreados. O grupo dominante pode estar todo na camisa de um personagem. A rotina guarda o número de pontos antes de conferir quantos concordaram com o ajuste. Quando o cálculo falha, pode registrar deslocamento zero e escala 1. O filtro de 40 pontos do resumo só protege algumas medidas. O módulo 10 melhora o rastreio com verificações de ida e volta, mas também depende de haver informação independente no fundo.

| Controle de 2 s | Movimento conhecido | Resultado 05 | Resultado 10 |
|---|---|---|---|
| Retângulo texturizado sobre preto | Só o objeto se move 59 px | 10,91% da largura/s, indicador de movimento em cena 0 | Pan de 21,87% no plano, resto médio 0 |
| Textura cobrindo a cena | Toda a imagem se move 59 px | 10,91% da largura/s, indicador de movimento em cena 0 | Pan de 21,86% no plano, resto médio 0 |
| Campos uniformes com corte de cor | Sem textura para rastrear | Mediana de 0 pontos, 100% dos planos classificados como parados | Planos classificados como parados |

A conta de deslocamento global é coerente com 59/270 da largura. A autoria do movimento continua em aberto. Sem pontos fixos independentes, o primeiro controle tem de aceitar “origem indeterminada”. Outro teste, desta vez na função que resume trajetórias, somou **30° de giro** e classificou a câmera como “parada”. A decisão usa só escala e translação.

**Contraprova em Short vertical.** Repeti a experiência em 270 × 480, 120 quadros a 60 qps, com um deslocamento de 119 px. O 05 atribuiu 22,02% da largura/s tanto ao objeto isolado quanto à imagem inteira. O 10 estimou 44,07% e 44,08% no plano. Quando acrescentei um fundo fixo com textura, o 10 identificou a câmera parada e o 05 ainda indicou 1,98% da largura/s. O fundo fornece uma referência que antes faltava.

Ao deslocar o mesmo objeto para a região reservada à legenda, o movimento residual médio do 10 caiu de 0,0106 para zero. A máscara fixa, localizada em `10/medir_movimento.py`, linhas 54–60 e 376–382, pode esconder a mão que segura uma pista. Usar a área real do texto em cada quadro. Na ausência de legenda, liberar essa região para a análise da ação.

**Quatro termos que precisam de definição comum**

| Campo | O que o programa permite afirmar | Correção de uso |
|---|---|---|
| Pan | O 05 soma vetores e divide pela duração. O 10 soma comprimentos. Ambos incluem o eixo vertical. | Publicar Δx, Δy, distância percorrida e deslocamento líquido, com unidade e duração. Na ida e volta, o percurso é positivo e o saldo pode ser zero. |
| Movimento em cena | No 05, fração de pontos com erro maior que 2 px. No 10, fração de pixels alterados após compensação. | Separar corpo, rosto, fundo e sobreposição por máscaras. Luz, fumaça e legenda também alteram pixels. Um valor de 0,13 nunca autoriza dizer que 13% do corpo se moveu. |
| Tremor | O 05 calcula erro mediano de ajuste em milésimos da largura. | Medir oscilação temporal da trajetória do fundo após remover o movimento dirigido. Guardar a curva, a frequência e a amplitude aparente. O valor de 0,35° na receita é escolha de animação a testar. |
| Soco | No 05, variação de escala em oito intervalos, em módulo no resumo. No 10, soma logarítmica em 0,2 s, com sinal. A contagem só inclui aproximações acima de 1%. | Nomear o dado bruto “variação inicial de escala”. Para chamar de impulso, verificar o excesso sobre a velocidade posterior e separar aproximação de recuo. |

**Prova do impulso.** Uma curva contínua de 6% de ampliação por segundo, sem arranque, deu **1,57% a 30 qps** e **0,78% a 60 qps** no 05. Só a primeira passa pelo corte de 1%. O 10 registrou cerca de 0,01172 em escala logarítmica nas duas taxas. A contagem de impulsos do 10 também marcou a deriva contínua como impulso. Descontar a velocidade de fundo evita esse erro.

**Ajuste proposto.** Para um plano com dados válidos, integrar a soma dos logaritmos de escala nos primeiros 0,2 s, obtendo `L`. Estimar a velocidade logarítmica posterior `v` em segundos⁻¹. Usar `100 × (exp(L − 0,2 × v) − 1)`. Se faltar trecho posterior comparável, classificar como inconclusivo. Testar uma deriva constante, um salto com estabilização e um recuo. A deriva deve produzir zero nas duas cadências. Os outros controles devem conservar o sinal.

Em cada intervalo, guardar pontos válidos, pontos que apoiam o modelo, fração de apoio, cobertura espacial, erro e região usada. Marcar ausência de modelo como dado ausente. Incluir giro e reversões na classificação. Conferir a paralaxe em profundidades diferentes antes de propor deslocamento físico de câmera. A separação por camadas deve ser conferida por um artista em planos com oclusão ou fundo liso.

**Efeito nos resumos.** Para Ryex, “nunca parada” no 05 convive com 59% a 100% de planos em movimento no 09. Aproximadamente 36 cortes/min como mediana dos vídeos e 48/min no agregado também usam bases que precisam ser identificadas. Refazer ambos com os mesmos vídeos, filtros, relógio e forma de agregação. Separar ainda os longos de Custki dos Shorts de Ryex. Para avaliar diferença entre canais, comparar primeiro Shorts de duração e função equivalentes.

Referências técnicas consultadas na documentação OpenCV 4.x sobre [rastreamento óptico, calcOpticalFlowPyrLK](https://docs.opencv.org/4.x/dc/d6b/group__video__track.html) e [estimação geométrica, estimateAffinePartial2D](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html). A transformação estima translação, rotação e escala uniforme da imagem. Sua interpretação física exige informação adicional.

### A06 · Uma faixa branca sem texto virou “legenda” e dois vermelhos viraram ciano

**Grave · Indicadores visuais com nomes enganosos · Confiança alta, reproduzido**  
`05/quadro_a_quadro.py`, 89–115. `05/resumo_referencias.py`, 41–51. `06/LEIAME.md`, 26–31 e 62–65. `10/medir_cores.py`, 17–28 e 40–59. `07/retencao-shorts.md`, 17–25 e 97–127. `09/LEIAME.md`, 19–24, e `09/receita-3d.md`, 208–215 e 236–242.

| Medida em risco | O que aconteceu | Substituição e teste de aceite |
|---|---|---|
| Área de legenda | Uma faixa branca lisa entre 50% e 80% da altura, sobre preto, deu **0,9112**, sem nenhuma letra. A conta usa o branco da faixa e desconta uma parcela do branco da tela inteira. | Renomear o campo legado para “contraste de branco na faixa”. Para área real, marcar a caixa ou máscara de texto, dizer qual foi usada e dividir pela área da imagem. Parede branca deve dar zero. Incluir legenda amarela e texto fora da faixa. |
| Matiz | Metade da imagem perto de 2° e metade perto de 358° produziram mediana de **180°**. | Excluir tons sem saturação suficiente, usar histograma circular ou média de vetores ponderada pela saturação. Se as direções se anularem, publicar a distribuição. Os dois vermelhos devem ficar próximos de 0°. |
| Paleta | Quatro planos de 1 s, vermelho, preto, vermelho, preto. O 10 escolheu o primeiro e o terceiro. Resultado de saturação e brilho **1,0** para ambos, ante **0,5** ao considerar os quatro por igual. | Amostrar todos os planos ou estratificar por tempo e função. Ponderar pela duração quando a pergunta for “o que ocupa mais tempo?”. Informar cobertura. Manter a proporção vertical e eliminar cores duplicadas da paleta. |
| Brilho e luz | O 05 usa conversão para cinza. O 10 usa o maior canal de cor, o valor V de HSV. Cantos escuros podem ser cenário. | Fixar conversão, resolução, faixa, espaço de cor e região. Separar rosto, assunto e fundo. Descrever “cantos mais escuros” até confirmar vinheta intencional. |
| Nitidez | 1.156 e 511 são variâncias de Laplaciano em imagens reduzidas. Textura, letras, contraste e desfoque artístico alteram a medida. | Comparar a mesma região de interesse em resolução e compressão equivalentes. Validar olhos, contorno, letreiro e ação no celular. Substituir “dobro da nitidez” por “maior resposta de bordas nesta amostra”. |

O 10 força 160 × 90 e conserva as primeiras 70 linhas, ou **77,8% da altura**. Uma legenda a 62%–68% continua dentro da amostra. Aplicar máscara pela posição real. Medir uma versão limpa e outra com texto. Ao estudar a legenda, incluir duração, palavras por tela, contraste, área ocupada e colisão com a interface no dispositivo. Uma leitura a cada 8 s pode perder uma troca de palavra inteira. Documentar separadamente a inspeção de quadros, a amostragem da paleta e a leitura do texto.

Referência técnica consultada em [OpenCV 4.x, conversões para cinza e HSV](https://docs.opencv.org/4.x/de/d25/imgproc_color_conversions.html). A medida de brilho no arquivo entregue não determina a potência das luzes da cena.

### A07 · A diferença entre voz e fundo pode estar errada mesmo com as faixas corretas

**Grave · Erro de comparação e interpretação do áudio · Confiança alta na conta, efeito real nos vídeos pendente**  
`05/audio_faixas.py`, 41–53, 71–94 e 119–131. `05/LEIAME.md`, 54–57 e 72. `03/kromo-lore.md`, 104–122, 155–171, 245–246 e 301–312. `04/kromo-3d.md`, 63 e 91–94. `06/LEIAME.md`, 76–86 e 98. `09/receita-3d.md`, 226–227.

O resumo descarta valores abaixo de −60 dB em cada faixa separadamente. Depois subtrai as duas medianas. Assim, uma voz que existe apenas na abertura pode ser comparada ao fundo do encerramento. A soma de bateria, baixo e outros sons que sai do separador inclui efeitos, ambiente e vazamentos.

**Prova executada.** No primeiro segundo, a faixa de teste da voz tinha quatro vezes a amplitude típica do fundo. Nos dois segundos seguintes, a voz ficou em silêncio e o fundo subiu. O programa declarou **0,0 dB** de diferença. Nas janelas em que a voz estava presente, a mediana das diferenças foi **12,04 dB**, em acordo com `20 × log10(4)`. O mesmo ruído aleatório recebeu uma estimativa de **112,3 bpm**. Não havia música nem batida intencional.

**Outra prova.** Dois canais com amostras +0,25 e −0,25 deram −12,04 dBFS em cada canal. Ao tirar a média das formas de onda, o programa mediu o piso de −180 dB. Guardar a medição estéreo por energia e testar também a compatibilidade mono. O cancelamento em mono é um alerta útil por si só.

**Substituição para a ficha de som**

1. Priorizar as faixas originais do projeto. Na referência pronta, identificar a saída como “voz estimada” e “restante estimado”. Anotar modelo, versão, parâmetros de ganho e vazamentos percebidos. Conferir se a soma das partes ainda representa a mistura.
2. Medir nas mesmas janelas e com os mesmos tempos. Para cada faixa, calcular `10 × log10(média dos quadrados das amostras de todos os canais)`, com amostras normalizadas e silêncio tratado separadamente. Anotar como nível RMS em dBFS.
3. Marcar fala ativa por alinhamento revisado ou escuta. Onde ambas as faixas forem mensuráveis, calcular `Δ(t) = nível da voz(t) − nível do restante(t)`. Publicar mediana, percentis 10 e 90, tempo avaliado, fala sem fundo mensurável e tempo com fundo acima da voz. Preservar em separado a dinâmica dos intervalos sem narração.
4. Medir sonoridade integrada em LUFS e pico verdadeiro da mistura final, com ferramenta configurada para ambos. Usar os ataques detectados como candidatos a eventos. Confirmar por escuta quais são passos, impacto, música, ruído ou voz. Só informar andamento quando houver pulsação verificável.
5. Comparar versões no mesmo volume percebido, inclusive em celular e mono. Pedir que o ouvinte repita a frase que resolve o mistério. Se perder a pista no clímax, baixar ou abrir espaço no fundo nesse instante, mesmo que a mediana global pareça boa.

**Conferência aritmética do Lore.** Os quatro resultados antigos de voz menos restante, 6,6, 3,4, 18,4 e 17,8 dB, batem com a tabela. Para os próprios níveis absolutos do fundo, as quatro combinações entre referências e Kromo vão de **5,0 a 13,0 dB**. Para a diferença entre margens de voz, vão de **11,2 a 15,0 dB**. São perguntas diferentes. Nenhuma dessas faixas determina quanto aumentar a trilha no editor.

**Decisão.** Manter o padrão B, registrado como aprovado em 17/12. Seu valor aproximado de 14 dB é uma referência histórica. A faixa de 4–7 dB do Lore continua experimental. Medir de novo a mistura aprovada pelo procedimento pareado antes de estabelecer uma nova meta. Separar também os dois usos da letra B, escrevendo “vídeo B” e “mixagem padrão B”.

Fontes técnicas consultadas em [Demucs, Separating Tracks, observação sobre reescala das faixas](https://github.com/facebookresearch/demucs#separating-tracks), [librosa 0.11, detecção de ataques](https://librosa.org/doc/0.11.0/generated/librosa.onset.onset_detect.html) e [FFmpeg, filtro ebur128 e opção peak](https://ffmpeg.org/ffmpeg-filters.html#ebur128). O aviso de reescala é um motivo para conferir a reconstrução. O controle acima utilizou faixas conhecidas e isolou o erro de cálculo sem executar o separador.

### A08 · A curva de entonação reutiliza o áudio da primeira janela

**Grave · Erro de indexação e tratamento de ausências · Confiança alta, falha e ajuste reproduzidos**  
`14/medir_voz.py`, 45–76, 202–234, 281–294, 359–387 e 403–405.

O vetor de frequência fundamental, F0, começa em `a.de`. A rotina de janelas subtrai o começo de cada janela ao procurar as amostras. Quando chega à segunda, volta ao começo do vetor. Isso pode fazer a subida de tom de uma revelação parecer igual à abertura.

| Sinal de controle | Janela inicial | Segunda janela |
|---|---:|---:|
| Frequência gerada, 2 s por tom | 200 Hz | 400 Hz |
| Programa original, duas janelas | 200 Hz | 200 Hz |
| Original, só o intervalo de 2 a 4 s | — | 401 Hz |
| Cópia temporária com origem corrigida | 200 Hz | 401 Hz |

**Ajuste mínimo testado.** Substituir a assinatura na linha 202, acrescentar as duas linhas seguintes, alterar os índices nas linhas 228–229 e passar a origem na chamada da linha 384. Os blocos abaixo vão em seus respectivos pontos.

```python
def medidas(pal, f0, db, de, ate, *, origem=None):
    if origem is None:
        origem = de
    # Manter o restante da seleção por de e ate.
```

```python
# Dentro do laço de palavras selecionadas
i0 = max(int(round((p['ini'] - origem) * 100)), 0)
i1 = min(int(round((p['fim'] - origem) * 100)) + 1, len(f0))
```

```python
# Dentro do laço de janelas
m = medidas(pal, f0, db, t, min(t + a.janela, ate), origem=a.de)
```

**Ainda falta proteger as bordas.** Com quatro palavras, a rotina devolveu `None` e o programa tentou chamar `.items()`. Com entrada vazia, o acesso a `pal[-1]` também é inseguro. Recusar janela não positiva, tempo invertido e palavras fora de ordem. Marcar amostras curtas como insuficientes, sem apagar a posição da janela. Uma saída de teste continha 36 valores `NaN`. Converter valores não finitos para `null`, guardar o motivo e serializar com [allow_nan=False no Python 3.12](https://docs.python.org/3.12/library/json.html#json.dump). Aplicar a mesma proteção ao resumo do 05.

**Atribuição de falas.** O leitor descarta a identificação de locutor. Seis palavras com locutores alternados e sem aspas resultaram em zero palavras marcadas como diálogo. Conservar `speaker_id`, separar “quem emite a voz” de “quem fala na história” e revisar as falas interpretadas pelo narrador. A contagem de grupos de vogais deu 2 para “saúde” e 1 para “dia”. Usar esse índice só como aproximação e identificar idioma e critério de sílaba. Comparar tomadas do mesmo locutor antes de inferir emoção pela frequência.

**Aceite adicional.** A mediana de cada janela deve coincidir, dentro da resolução do estimador, com a análise do mesmo intervalo isolado. Repetir com origem diferente de zero, silêncio e troca de personagem. Conferir manualmente um exemplo por função narrativa.

### A09 · Os arquivos que ligam a imagem à fala não se encaixam

**Grave · Incompatibilidade entre ferramentas · Confiança alta, reproduzido**  
`05/quadro_a_quadro.py`, 125–149. `05/audio_faixas.py`, 109–115. `14/frases_planos.py`, 3–23. `14/medir_voz.py`, 55–63. `14/transcrever.py`, 3–15.

O mesmo JSON de palavras funcionou com o arquivo de planos do 10 e falhou com o do 05, com `KeyError: 'inicio'`. Além disso, a transcrição local do 05 sai em CSV, enquanto o 14 espera JSON. A alternativa de alinhamento importa um módulo chamado `montagem`, ausente do pacote. Os tempos na saída legível são truncados em segundos, o que apaga a separação entre vários cortes rápidos.

**Contrato de dados proposto**

| Registro | Campos que devem sobreviver à conversão |
|---|---|
| Vídeo | ID estável, versão, origem, duração, início de cada fluxo, orientação, idioma, taxa ou cadência variável e versão do método |
| Plano | ID do vídeo, plano, início e fim exclusivo em segundos, duração, quadros envolvidos, tipo de fronteira, validação e cobertura |
| Palavra | ID próprio, texto, início, fim, confiança, idioma, locutor quando disponível, personagem quando revisado, origem e versão da transcrição |
| Associação | Palavra, plano de início, demais planos sobrepostos, duração de sobreposição, distância até o corte e dúvida de alinhamento |

Para o CSV antigo do 05, mapear `inicio = t_ini`, `duracao = dur` e usar o início do plano seguinte como fim. No último, usar o término confirmado do vídeo. Conferir diferenças contra `t_ini + dur` e reextrair os tempos em caso de cadência variável. Para as palavras, converter `palavra, t_ini, t_fim, confianca` em `text, start, end, confidence`, com `type="word"`. Preservar a precisão original, inclusive na exportação. Exibir tempos como `mm:ss,mmm` em uma coluna separada.

**Teste de aceite.** Com dois planos contíguos divididos em 1,000 s, uma palavra de 0,950 a 1,100 s tem 50 ms no primeiro e 100 ms no segundo. Conta uma única vez no texto, com o início atribuído ao primeiro. Uma palavra iniciada em 1,000 s pertence ao segundo. O resultado precisa ser o mesmo pelos dois caminhos.

**Transcrição externa.** A chamada do 14 pressupõe uma credencial injetada, envia o tipo MPEG para qualquer entrada e pode terminar sem erro de processo após uma resposta HTTP malsucedida. Validar o tipo de arquivo, tratar respostas de erro, conferir o esquema recebido e documentar a configuração. Manter a opção local. Antes de enviar áudio externo, conferir autorização, privacidade e custo. A [referência oficial da ElevenLabs sobre conversão de fala em texto](https://elevenlabs.io/docs/api-reference/speech-to-text/convert) descreve os campos de identificação de locutor e tempo. A chamada externa não foi executada nesta revisão.

---

## 2. Correções na identidade de conteúdo e na direção visual

### A10 · A ficha descreve um estilo, mas ainda não permite reconstruir cada ação

**Grave · Cobertura inferior à exigida pela própria Bíblia · Confiança alta sobre os arquivos entregues**  
Índice, itens 01, 02, 04 e 05. `01/metodo-b-para-c.md`, 18–24 e 34–67. Bíblia, linhas 82–96, 125–156, 314–316 e 1064–1087. `05/LEIAME.md`, 19–37 e 61–75. `04/kromo-3d.md`, 38–52. `09/receita-3d.md`, 85–134 e 286–295.

O 05 combina estatísticas da imagem reduzida a 270 pixels de largura com folhas de 12 quadros por vídeo e recortes escolhidos. Isso ajuda a comparar estilos. Faltam registros por personagem, objeto e evento que permitam a outro animador refazer uma ação sem adivinhar. Mesmo uma leitura de todos os quadros pelo programa deixa essas lacunas.

**Conferência dos 11 itens obrigatórios da Bíblia.** Aplicar esta tabela à cópia de trabalho e preservar a edição 2.4 original.

| Item | O que se encontra | O que acrescentar antes da reprodução |
|---|---|---|
| 1. Esqueleto | Descrição de blocos e articulações | Posição 2D por quadro de cabeça, quadril, juntas, mãos e pés visíveis. Identificar apoio, lado e oclusão. No projeto próprio, registrar também os controles do esqueleto 3D. |
| 2. Rosto | Exemplos de expressões | Tempos de troca, piscadas, direção do olhar, boca e sílabas. Se a boca for estática por desenho, documentar a escolha. |
| 3. Modelo | Proporções típicas e acessórios | Separar medidas da folha oficial do Kromo, proporções aparentes da referência e dimensões adotadas no Blender. Medir cabeça e capuz separadamente. |
| 4. Luz | Brilho por região e leitura de sombras | Indicar direção provável, cor relativa, sombra, seu grau de suavidade e separação do rosto. Testar luz principal e preenchimento em passes isolados. |
| 5. Lente | Aparência, desfoque e números sugeridos | Abrir uma ficha de projeção com sensor, eixo, campo de visão, distância, foco e área ocupada. Registrar soluções alternativas e o erro visual obtido. |
| 6. Câmera | Transformação no plano da imagem | Rastrear pontos fixos em diferentes profundidades, marcar a escala conhecida e testar a projeção em quadros que ficaram fora do ajuste. |
| 7. Cenário | Inventário parcial de ambientes | Planta, profundidade relativa, superfícies de contato e objetos com ID. No projeto 3D, exportar profundidade e máscaras por objeto. |
| 8. Áudio | Ataques e faixas estimadas | Conferir pela escuta, identificar sons, início, fim, sobreposição, função e incerteza. Vincular ao mesmo relógio das ações. |
| 9. Tempo do gesto | Descrição de ações e curvas de movimento | Contar antecipação, contato, sustentação, retorno e recuperação por gesto. Separar o movimento da câmera do movimento da junta. |
| 10. Objetos | Exemplos de quedas, portas e veículos | Marcar ponta, contorno ou centro por quadro, vínculo com a mão, deformação, atraso e parada. Guardar o intervalo invisível sem inventar o percurso. |
| 11. Materiais | Aparência de plástico, roupa e cabelo | Recortes na resolução disponível, sob luz e sombra, com escala e ângulo. Testar rugosidade e reflexão em cena controlada. |

**Limite técnico verificado no Blender.** Projetei um segmento vertical de uma unidade, frontal e central, em um quadro de 1080 × 1920, pixels quadrados, ajuste vertical e altura do sensor de 36 mm. Usei a função de projeção da câmera, sem renderizar um episódio.

| Lente | Distância ao segmento | Campo de visão vertical | Altura na imagem |
|---|---:|---:|---:|
| 24 mm | 4 unidades | 73,74° | 320 px |
| 36 mm | 6 unidades | 53,13° | 320 px |
| 24 mm | 6 unidades | 73,74° | 213,33 px |
| 24 mm | 5 unidades | 73,74° | 256 px |

Duas câmeras diferentes produzem o mesmo tamanho do assunto. A perspectiva do fundo pode ajudar a distingui-las. Uma reta ou um astro isolado precisam de outras restrições geométricas para fixar a solução. A ressalva da própria Bíblia na linha 316 deve acompanhar a tabela D4. Ver também o [modelo de projeção em perspectiva da documentação OpenCV 4.x](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html).

No exemplo de aproximação, aumentar o tamanho aparente em 20% exigiu passar de 6 para 5 unidades, uma redução de **16,67%** da distância. Com lente fixa, objeto frontal e imóvel, usar `distância final = distância inicial / fator de ampliação`. Para uma órbita, mudança de pose ou câmera inclinada, validar diretamente no quadro.

**Trecho proposto para a receita 3D**

> Escolha o movimento dominante pela informação que deve chegar ao espectador. Registre as componentes simultâneas de deslocamento, escala e giro. Preserve a leitura do rosto e do objeto que explica a ação. Use as dimensões R6, AgX Punchy, abertura, intensidade das luzes e tremor como parâmetros iniciais do teste. Anote os ajustes que funcionaram para o Kromo no arquivo da cena.

O módulo 09 registra 774 de 897 planos com zoom e pan combinados. Um único movimento dirigido pode produzir os dois efeitos. A curva linear aparece em 313 de 897, **34,9%** do total. É a categoria mais frequente da tabela. A distribuição não exige animação linear na maioria dos planos.

**Validação.** Trazer para o início da receita as correções registradas no fim em 15/12. Elas incluem o capuz perto de 80% da largura em um close específico, o preenchimento frontal e a altura útil do corredor. Fazer provas de close, plano médio e aberto com o modelo aprovado, o plano de iluminação e uma legenda real. Medir largura do capuz, dos olhos e da cabeça separadamente. Reprovar o enquadramento se a pista ficar encoberta, o pé deslizar no apoio ou uma câmera atravessar o teto. O tempo informado de 0,9 s por quadro implicaria **2 h 15 min** para 150 s a 60 qps, sem montagem nem novas tentativas. É uma projeção daquele ensaio, sujeita à cena e à máquina.

### A11 · O roteiro do Lore contém duas instruções de montagem incompatíveis

**Grave · Contradição operacional · Confiança alta, conferida pelos números publicados**  
`03/kromo-lore.md`, 26–40, 68–82, 238–266 e 284–296. `06/LEIAME.md`, 24–35 e 39–53. `11/manual-de-producao.md`, 228–236. `10/SKILL.md`, 28–33.

A regra V-01 combina 15–25 cortes por minuto com um plano por frase. A própria contagem de frases das duas referências ultrapassa esse intervalo se houver corte seco entre planos.

| Referência | Duração | Frases | Cortes se houver um plano por frase | Taxa resultante | Planos compatíveis com 15–25 cortes/min |
|---|---:|---:|---:|---:|---:|
| Leviathan | 157 s | 75 | 74 | 28,28/min | 41 a 66 |
| Whirlpool | 141 s | 84 | 83 | 35,32/min | 37 a 59 |

As proporções de 77% e 71% dizem quantos **cortes** coincidem com um começo de frase. Para saber quantas **frases** recebem corte seria preciso inverter o denominador e refazer o pareamento. Registrar a tolerância em milissegundos, conferir a precisão da transcrição e associar cada corte a no máximo um começo. Conservar também os cortes antecipados e atrasados.

**Substituição de V-01**

> No teste Kromo Lore, começar com 15–25 cortes secos por minuto. Manter o plano enquanto a informação visual continuar legível. Cortar quando mudar o foco da atenção, quando uma ação precisar de outro ângulo ou quando uma revelação justificar o corte. Um mesmo plano pode conter várias frases. Marcar na decupagem o que o público precisa descobrir em cada mudança.

**Ajustes de roteiro que preservam a ideia original**

- Manter a regra do mundo na abertura, a pista anterior à solução, a escolha ativa do Kromo e o retorno com emoção. Tratar o avô, a quantidade de costumes e os oito passos como opções do modelo em teste. Há um vídeo de cada canal. Para identificar um padrão de cada criador, procurar repetições e exceções dentro do mesmo canal.
- Substituir “nos mesmos pontos” por “em ordem parecida, com tempos variáveis”. A crise começa em 96/157, ou 61,1%, e em 72/141, ou 51,1%. O passo 4 não tem marcação independente para cada degrau. Os intervalos se sobrepõem porque uma cena pode servir a duas funções. Marcar cada função no tempo sem somá-las como blocos exclusivos.
- O perfil pede 3–5 costumes e o passo a passo pede 4–6. Para o primeiro ensaio, usar quatro se cada um trouxer consequência diferente. Cortar o redundante. Uma pista deve permitir a descoberta sem entregar a resposta de imediato.
- A abertura de 20 palavras do manual demandaria 6,00 s a 200 palavras/min e 5,11 s a 235. Em 5 s cabem, sem pausa, 16 a 19 palavras inteiras nessas velocidades. Cronometrar a voz em português, incluindo nomes, números e respiração. A faixa de 6 a 20 palavras é uma sugestão de escrita.
- Trocar “a velocidade não é o problema” por “as velocidades em inglês ficam de ambos os lados das observadas em português”. Testar clareza da regra com uma fala em português gravada em duas velocidades e com as mesmas imagens. Separar palavras por minuto de vídeo e palavras por minuto de fala ativa.

**Teste de aceite.** Fazer uma leitura apenas com som. Pedir que alguém sem acesso ao roteiro explique a regra, o que o Kromo quer, a pista e por que a escolha resolve a crise. Em seguida mostrar a montagem sem som e verificar quem agiu, em qual objeto e com qual consequência. Registrar o primeiro instante de confusão de cada leitura, antes de acrescentar mais cortes.

### A12 · Os padrões de história são úteis, mas o efeito na retenção continua em aberto

**Grave · Generalização e uso da métrica inadequada · Confiança alta no limite da evidência, efeito criativo indeterminado**  
`01/metodo-b-para-c.md`, 36–38 e 54–67. `07/LEIAME.md`, 8–28, 31–60, 62–100 e 130–163. `07/retencao-shorts.md`, 17–33, 155–181 e 185–264. `08/retencao.md`, 8–21, 98–109, 122–149 e 163–180.

A separação entre Shorts e longos é uma das melhores decisões do conjunto. Falta manter explícita a quantidade de observações por conclusão. Os “3 Cs” são três fichas de análise preenchidas. O número de vídeos estudados varia conforme a pergunta.

| Base declarada | Conclusão que a base admite | Limite para a próxima decisão |
|---|---|---|
| 63 histórias de uma coletânea, recortadas para 404 × 720 | 38 de 63, ou 60,3%, usam uma abertura recorrente. A correlação informada entre duração e visualizações é 0,61. | A tabela individual não veio no ZIP. Faltam datas em 11 casos. Separar tema, idade da postagem, distribuição e versão do idioma antes de sugerir que alongar o vídeo ajudará. |
| 3 fichas detalhadas, #53, #62 e #23 | Há exemplos de competição invertida e de cidade com regra própria. | “Sem pausas” conflita com 0, 1 e 3 pausas acima de 0,3 s na própria tabela. “90% até 3 s” admite planos mais longos. Usar 3 s como alerta de revisão, se desejado. |
| 12 exemplos visuais, seis populares e seis medianos | Há uma emenda literal entre fim e início em 1/12. O registro informa retomada de algum elemento anterior em 9/12. | Distinguir repetição literal de recompensa narrativa. Em cinco, o primeiro quadro ainda pertencia à história anterior. Revisar também as palavras finais contaminadas pela coletânea. |
| 8 textos para determinados itens, 7 aberturas tabuladas, 6 contagens de viradas | Os seis vídeos com viradas detalhadas somam 857 s e 55 eventos. A posição mediana da virada principal é 60,5%, a da segunda revelação é 92,5%. | 857/55 = 15,58 s de vídeo por evento. Para conhecer os intervalos reais entre viradas, guardar os instantes de cada uma e calcular diferenças consecutivas dentro de cada vídeo. |
| 5 vídeos longos de três canais | Há opções de reabertura de perguntas, mudança de tom, contagem e desaceleração. | Duas obras com razão de curtidas por visualização 2,5 vezes diferente não isolam o efeito da história ou do zoom. Manter o recurso aprovado como escolha de direção. |

**Correção prática do estudo.** Fixar faixas de duração sem sobreposição, por exemplo, abaixo de 100 s, de 100 s inclusive até menos de 130 s e 130 s ou mais. Definir “virada” como uma mudança no objetivo, na informação ou no resultado que altera a próxima ação. Uma troca de plano sozinha não entra. Registrar se houve dois avaliadores, suas discordâncias e a decisão final. Incluir produções menos vistas e testar o padrão em vídeos que ficaram fora da descoberta.

**Trecho para substituir a afirmação causal**

> Nesta amostra, episódios mais longos acumularam mais visualizações. O início rápido, a pista que volta e a escolha do herói são hipóteses para o Kromo. As curvas públicas e os comentários ajudam a localizar cenas para estudo. A retenção dos nossos vídeos será avaliada no Analytics, considerando formato, duração, origem do tráfego e tempo desde a publicação.

Desde 31/03/2025, as visualizações públicas de Shorts incluem inícios e repetições sem duração mínima. Um pico pode refletir interesse, compartilhamento ou necessidade de rever uma passagem confusa. Uma queda na curva pública de partes mais vistas até um terço não significa que dois terços das pessoas saíram.

**Aceite.** Para Shorts, escolher previamente a métrica ligada à pergunta, como “Continuaram assistindo” para a abertura. Conferir visualizações intencionais, duração média, percentual médio assistido e os trechos de retenção disponíveis. Para longos, separar impressões e cliques da retenção inicial e das quedas posteriores. Comparar períodos equivalentes, registrar alcance e admitir resultado inconclusivo. Nunca usar números de uma conta de terceiros como se fossem o Analytics do Kromo.

Fontes oficiais consultadas na Ajuda do YouTube sobre [contagem das visualizações de Shorts](https://support.google.com/youtube/answer/10059070?hl=pt-BR), [métricas de alcance](https://support.google.com/youtube/answer/9314355?hl=pt-BR) e [interpretação dos picos e quedas de retenção](https://support.google.com/youtube/answer/9314415?hl=pt-BR).

### A13 · Parte da estratégia de publicação depende de recursos indisponíveis em certos vídeos

**Grave · Falta de condição de uso e conferência de direitos · Confiança alta nas regras, situação de cada vídeo pendente**  
`03/kromo-lore.md`, 233–246 e 298–306. `06/LEIAME.md`, 88–98. `08/retencao.md`, 129–134 e 175–177. `11/manual-de-producao.md`, 185 e 205. `13/metodo.md`, 1–23 e 64–87.

**Inserir antes de definir o encerramento e a capa**

1. **Público.** O projeto menciona crianças e jovens. Avaliar a obra concreta segundo os [critérios de público do YouTube](https://support.google.com/youtube/answer/9528076?hl=pt-BR), inclusive intenção, linguagem, personagens, história e público misto. Quando o vídeo é definido como conteúdo para crianças, [comentários, cards e telas finais ficam indisponíveis](https://support.google.com/youtube/answer/9527654?hl=pt-BR). Nesse caso, substituir o pedido de comentário por uma pergunta sobre a própria história, respondida no epílogo. Evitar pedir informações pessoais.
2. **Capa.** Preservar as oito escolhas do módulo 13. O teste em 168 × 94 é uma simulação pequena de imagem horizontal. Para Shorts, conferir a composição em pé na superfície de exibição pretendida. A [orientação para miniaturas](https://support.google.com/youtube/answer/72431?hl=pt-BR) distingue 16:9 e 9:16. Conferir as opções que a conta oferece. Na folha do exemplo, definir a nota “F” como elemento da cena ou reservá-la para a edição. A regra geral e a exceção precisam concordar.
3. **Teste.** A ferramenta de [testes A/B de títulos e miniaturas](https://support.google.com/youtube/answer/16391400?hl=pt-BR) exclui Shorts e vídeos classificados como conteúdo para crianças. Em um longo elegível, manter o título fixo se a pergunta for sobre a imagem e observar o resultado de tempo de exibição do teste. Nos demais casos, apresentar as capas sem rótulo e em ordem alternada. Registrar qual emoção e qual promessa foram percebidas. Isso mede leitura da capa. O efeito sobre cliques permanece em aberto.
4. **Direitos.** Para cada recurso usado, guardar identificação, autor, origem, licença na data da obtenção, permissão comercial, regras de alteração, crédito e comprovante. Conferir modelos, texturas, voz, música e efeitos. O nome de uma voz no texto não comprova autorização. A [licença do Poly Haven](https://polyhaven.com/license) identifica os recursos CC0 do próprio acervo. Em outras plataformas, verificar cada item, inclusive restrições [BY, NC, ND e SA das licenças Creative Commons](https://creativecommons.org/share-your-work/cclicenses/).
5. **Shorts de 2 a 3 minutos.** O YouTube informa que [Shorts com mais de um minuto e reivindicação ativa de Content ID são bloqueados mundialmente](https://support.google.com/youtube/answer/15424877?hl=pt-BR). Registrar a verificação de reivindicações e manter uma alternativa autorizada para o som. A ausência de reivindicação também não comprova licença.

**Aceite.** Simular uma ficha de Short infantil de 150 s e uma de longo elegível para público geral. A primeira deve funcionar sem comentários, sem telas finais e sem exigir teste A/B nativo. Ambas precisam de uma promessa cumprida no vídeo e de rastreabilidade de cada recurso. A classificação do canal e as licenças privadas ficaram fora do alcance da revisão. Nenhum material foi publicado.

### A14 · Instruções de fases diferentes aparecem no mesmo caminho de produção

**Moderado · Conflito de versão · Confiança alta, confronto entre documentos**  
Índice, itens 10 a 14. `12/SKILL.md`, 8 e 18–52. `10/SKILL.md`, 19–42. `11/manual-de-producao.md`, 1–15. `04/kromo-3d.md`, 8–13 e 36–64. `09/receita-3d.md`, 3–8 e 286–295.

A nota de 25/12 estabelece 3D para vídeos novos. O caminho abaixo dela ainda manda procurar documentos 2D apagados e uma montagem por recortes. A receita Blocos em Cena declara uma pausa, depois registra provas locais. A aprovação de um teste de câmera ou de processo não promove automaticamente uma identidade ao padrão do canal.

**Acrescentar uma página de entrada com estas prioridades**

| Situação | Aplicação |
|---|---|
| Regras preservadas | Projeto novo em 3D, Bíblia 2.4 intacta, modelo do personagem aprovado, narrativa original e separação de Shorts e longos. Usar o último padrão aprovado de cada categoria que esteja documentado. |
| Padrões citados nos arquivos | Manter a mixagem B e a capa Choque do Kromo como controles dos respectivos testes. Confirmar a versão do visual de produção pelo catálogo e pelo modelo aprovado, sem reativar o fluxo 2D. |
| Propostas em avaliação | Testar Kromo Lore e Kromo Ligeiro separadamente. Distinguir os testes visuais Mundo Grande, R6 de Cinema e Blocos em Cena. Emoção Dirigida permanece candidata para capas. |
| Histórico | Guardar os métodos 2D, as metas de comparação e os resultados antigos com a data. Reaproveitar conceitos de composição e movimento quando fizerem sentido em 3D. |

**Aceite.** Simular o início de um vídeo novo. A ficha deve indicar um único formato, uma versão por elemento, a experiência em curso e a localização dos materiais necessários. Nenhuma etapa vigente pode depender de arquivo marcado como excluído. Uma referência indisponível deve aparecer como pendência identificada.

### A15 · O medidor de roteiro confunde estimativa de leitura e tempo efetivo

**Moderado · Falha de entrada e contagem · Confiança alta, reproduzido**  
`14/roteiro_medir.py`, 1–35, 63–94, 158–204. Índice, item 14.

O programa calcula o tempo pelo número de palavras e pela velocidade fornecida. Ignora os tempos escritos na primeira coluna. O resumo mostra linhas por minuto. A equivalência entre linha e corte depende de uma escolha de montagem. Com o título de coluna “Fala” no lugar de “Narração”, o leitor devolveu uma lista vazia sem apontar a incompatibilidade.

**Controle.** Quatro palavras a 230 palavras/min com duas pausas sucessivas de 1 s e 2 s na mesma célula deram **2,043 s**. A soma correta, se ambas devem acontecer, é **4,043 s**. A função retorna na primeira pausa encontrada.

**Correção.** Validar o cabeçalho e recusar zero linhas com aviso. Exigir velocidade positiva. Somar as pausas sequenciais ou rejeitar a segunda se o formato permitir só uma. Manter campos separados para duração prevista, escrita e gravada. Criar um identificador de plano para contar as mudanças reais. Fazer `--preencher` produzir uma cópia, pois hoje reescreve o arquivo de entrada. O encontro de seis palavras idênticas serve como alerta editorial. Revisar também sequência de cenas, soluções, personagens e arte.

**Aceite.** O controle deve chegar a 4,043 s ou explicar a linha inválida. Duas frases sob o mesmo plano devem gerar zero cortes internos. O original deve continuar idêntico.

### A16 · Dados públicos ausentes viram zeros e distorcem a comparação

**Moderado · Erro de agregação · Confiança alta, reproduzido nos dois programas**  
`14/resumo.py`, 11–29. `14/detalhes.py`, 3–19.

No teste com duas entradas, uma sem visualizações informadas e outra com 100, o resumo mostrou mediana 50. Só há uma observação conhecida, de 100. Para durações de 20 e 60 s, o método de quartis extrapolou 10 e 70 s. Com uma única duração, houve erro de estatística. O campo “últimos 30 dias” usa como referência a postagem mais nova e a lista de recentes segue a ordem recebida. Nos detalhes, uma entrada com oito curtidas e visualizações desconhecidas gerou **8.000 curtidas por mil visualizações**. O cálculo trocou o denominador desconhecido por um. Com 100 visualizações e curtidas desconhecidas, o programa informou 0,0.

**Correção e aceite.** Guardar ausências como nulas, informar cobertura por métrica e calcular curtidas por mil apenas quando houver curtidas conhecidas e visualizações positivas. No caso de teste, publicar mediana de 100, cobertura 1/2 e as duas durações observadas. Para amostras pequenas, mostrar os valores e evitar inferir uma distribuição. Ordenar por publicação, passar a data de coleta com fuso e declarar se a janela é móvel ou relativa ao último envio. Identificar o formato antes de chamar todas as entradas de longos. Registrar os arquivos rejeitados e o motivo.

---

## 3. Como fazer a próxima análise, na ordem

A ordem dos arquivos serve para consulta. Para pesquisar uma referência e transformá-la em identidade, a equipe precisa entregar uma cadeia verificável de decisões. Cada decisão deve ligar **o instante do vídeo, o que se percebe, a função na história, a técnica proposta e o teste que pode rejeitá-la**.

### 3.1 Da referência ao primeiro teste

| Ordem | Trabalho | Entrega que permite avançar |
|---|---|---|
| 1. Definir a pergunta | Fixar público, formato, duração, decisão em aberto e elementos intocáveis. No S11, o cenário explica a regra da história antes de o narrador repetir a explicação? | Uma pergunta principal, um critério de aprovação e uma alternativa que explicaria o mesmo problema. |
| 2. Escolher a amostra | Separar formato, canal, idioma, tema, duração, data de publicação, qualidade da cópia e desempenho. Incluir casos típicos, sucessos e exceções. Reservar episódios inteiros para a prova final. | Lista de referências, motivo de entrada e exclusão, versão, origem e conjunto reservado. Evitar usar trechos do mesmo vídeo nos dois conjuntos. |
| 3. Conferir a fonte | Verificar integridade, duração de cada fluxo, proporção, taxa, PTS, faixas e cobertura. Em coletâneas, corrigir início e fim de cada história antes de atribuir o primeiro e o último quadro. | Registro de entrada, material indisponível e impacto. Ler em fluxo quando possível. Estimar o espaço temporário do áudio antes de iniciar o lote. |
| 4. Fazer três leituras | Assistir sem som, ouvir sem imagem e ver o conjunto. Anotar, em cada passagem, o que ficou claro, o que mudou a interpretação e onde foi preciso voltar. | Três listas curtas com tempos. Cada leitura deve identificar a dúvida principal sem depender do texto de análise anterior. |
| 5. Medir e marcar | Extrair quadros e áudio no mesmo eixo de tempo. Revisar cortes, palavras, ações, objetos, luz, efeitos e o que se ouve de fato. Marcar a qualidade do dado e as exceções. | Tabela por quadro e evento, depois por plano e trecho narrativo. Indicar a cobertura automática e a cobertura humana separadamente. |
| 6. Preencher a primeira ficha C | Completar os 11 campos do método 01, vinculando a ficha técnica de 11 itens da Bíblia a cada plano relevante. Conferir o formato da primeira ficha antes de expandir a análise. | Uma ficha reproduzível por outra pessoa, com trechos localizáveis e parâmetros identificados como medidos ou propostos. |
| 7. Comparar as fichas | Verificar o que se repete no mesmo canal, o que muda com a emoção da cena e quais decisões têm exceções. Confrontar o modelo com os episódios reservados. | Para cada regra, anotar em quantos vídeos se aplica, condições de uso, contraexemplo e confiança. Três fichas iniciam uma hipótese de padrão. |
| 8. Produzir a prova B′ | Criar um trecho privado e original de 30–60 s que cumpra a mesma função da referência. Conferir as diferenças por camada. | Trecho, comparação lado a lado, instrução seguida pelo artista, resultado, causa provável de cada desvio e revisão da ficha. |
| 9. Testar a história completa | Fazer uma prévia simples do episódio inteiro com voz temporária e imagens de planejamento. Verificar a primeira pista, a escalada, a solução e a última reação. | História compreensível, filmável, autoral e adequada ao público. Só depois decidir quais cenas merecem acabamento de produção. |
| 10. Avaliar a produção própria | Comparar o episódio novo com o padrão aprovado, registrar alterações e acompanhar as métricas realmente disponíveis após publicação autorizada. | Decisão por elemento, com versão, responsável, evidência e data. Conservar o controle para poder voltar atrás. |

**Correção central no método 01, linhas 21–24.** Se B′ divergir da referência, investigar primeiro a qualidade do arquivo e a medição. Em seguida conferir se a ficha foi executada como escrita. Se o desvio persistir, testar a instrução de produção, os limites do recurso e a hipótese de estilo. Corrigir a etapa que produziu o desvio. Um ótimo trecho valida aquela situação. A generalização depende de outro trecho e de uma nova história.

### 3.2 Ficha comum para a equipe

**Cabeçalho da ficha C.** Identificar vídeo, versão, origem, datas, período analisado, formato, idioma, público, pergunta, promessa, restrições, material disponível, método e cobertura. Registrar separadamente o que o usuário aprovou, o que a equipe escolheu e o que está sendo testado.

| Camada | O que registrar no instante ou intervalo |
|---|---|
| Conteúdo | O que o público já sabe, o que quer descobrir, objetivo, obstáculo, decisão, consequência, pista e ponto de retorno. Marcar a primeira vez em que é possível entender a solução. |
| Visual | Personagem e objeto que conduzem o olhar, posição normalizada, escala em tela, gesto, contato, fundo, luz, cor, ponto de foco, direção do movimento e texto. Associar o quadro e a máscara quando houver. |
| Som | Palavra, locutor, papel narrativo, silêncio, intensidade, destaque, ação sonora, efeito e fundo. Marcar se o som antecipa, acompanha ou responde à imagem. |
| Montagem | Plano, tempo de entrada e saída, tipo de transição, motivo de cortar ou manter, ação que atravessa a fronteira e duração disponível para perceber a pista. |
| Evidência | Fonte e tempo, instrumento e unidade, observação humana, incerteza, hipótese alternativa e condição que tornaria a leitura inconclusiva. |
| Transferência | Função que vale preservar, solução original para o Kromo, opções do artista, parâmetros do software, conferência por código e decisão de aceite. |

**Classificação recomendada.** Usar uma coluna para a origem do conhecimento, com “medido”, “observado”, “inferido” ou “indeterminado”, e outra para o estado da decisão, com “proposto”, “em teste”, “aprovado”, “rejeitado” ou “histórico”. Uma escolha pode estar aprovada mesmo sem ser uma lei do estilo. Uma medição pode ser precisa e continuar sem utilidade para aquela cena.

### 3.3 Exemplo preenchido de uma prova de 36 segundos

**Exemplo autoral proposto, sem produção ou publicação.** A pergunta é se o público entende que a ponte precisa ser construída pelas duas margens. A prova verifica a leitura de uma pista. As frases abaixo são guias para o animador. A velocidade da narração ainda não está definida.

| Trecho e planos | O que muda na história | Imagem a conferir | Som e decisão de montagem |
|---|---|---|---|
| 0–6 s · P01–02 | “Na minha cidade, as pontes cresciam com palmas.” Kromo quer buscar a irmã. | Plano aberto com os dois em margens opostas. Uma tábua avança do lado de Kromo. | Uma palma seguida do encaixe da madeira. Deixar o encaixe visível e audível. |
| 6–13,5 s · P03–04 | A ponte para exatamente no meio. Bater mais forte falha. | Manter as duas margens orientadas da mesma forma. Mostrar o vão e a mão do Kromo no mesmo eixo. | Duas palmas com intensidades diferentes. O segundo encaixe esperado não vem. |
| 13,5–19 s · P05–06 | A irmã aplaude o esforço dele. Uma tábua nasce aos pés dela. | A mão, a tábua e o olhar do Kromo formam a pista. A legenda fica fora do contato entre madeira e margem. | A palma e o encaixe voltam na mesma ordem. Não revelar a explicação antes do gesto. |
| 19–25 s · P07–08 | “Pedi pra ela continuar.” A segunda metade cresce na direção oposta. | Mostrar a iniciativa da irmã e o vão diminuindo. Conservar o lado de cada personagem. | Dar espaço à frase e depois às palmas. Cortar da decisão para a consequência. |
| 25–31 s · P09–10 | As pontas se encontram. Os dois correm para o meio. | A última peça fecha o vão. Pés, sombras e tábuas precisam manter contato durante a corrida. | Usar um encaixe mais grave e passos. Verificar se há apoio antes do primeiro passo. |
| 31–36 s · P11–12 | “Eu ia buscar minha irmã. Ela já vinha me buscar.” | Mostrar a reação dos dois e a ponte inteira no fim. | Sustentar a segunda frase até o abraço. Evitar que um efeito esconda “ela”. |

**Conferência numérica.** Inícios previstos em 0, 3, 6, 10, 13,5, 16, 19, 22, 25, 28, 31 e 33 s. Fim em 36 s. Com 12 planos contínuos e 11 cortes secos, a taxa é **18,33 cortes/min**. A 60 qps constantes são 2.160 quadros. Se o encaixe da pista ocorrer em 16,000 s, seu índice é 960 a partir de zero ou quadro 961 em uma planilha que começa em um. A posição da pista é 44,4% da prova.

**Como decidir.** Antes de mostrar o fim, pedir que o avaliador diga o que teria de acontecer para a ponte se completar. Depois do fim, perguntar quem ajudou quem. Se o problema aparecer sem som, conferir espaço, gesto e direção. Se aparecer com a narração, conferir o momento da explicação e a audibilidade da palavra decisiva. Se só ocorrer na versão com legenda, rever sua posição. Repetir com outros avaliadores que ainda não conheçam a solução e registrar respostas espontâneas por versão.

### 3.4 Qual teste fazer primeiro no projeto real

**Prioridade criativa para o S11.** A comparação registrada em `03/kromo-lore.md`, 204–227, identifica uma lacuna concreta de cenografia. A evidência disponível aqui é a descrição do teste e a avaliação registrada do usuário. O vídeo não acompanhou a análise. Antes de repetir a animação inteira, produzir as seguintes provas, uma mudança por vez.

| Prova | O que manter igual | O que variar | Como julgar |
|---|---|---|---|
| Quadro do cenário | Personagem, pose, lente, escala e luz | Presença de um objeto que explica o costume do lugar | Sem narração, o avaliador identifica o que o objeto permite fazer? |
| Profundidade | Mesmo objeto, ação e vista | Primeiro plano e indícios de distância no fundo | O mundo parece maior e a ação ainda é a primeira coisa que se percebe? |
| Movimento | Mesma cena e duração | Gesto do personagem com câmera fixa, depois a mesma ação com câmera dirigida | O movimento da câmera revela algo novo ou encobre o contato? |
| Som | Mesma imagem, fala, duração e sonoridade final comparável | Padrão B e uma alternativa de fundo | O ouvinte reconhece a pista e repete a fala-chave? Qual versão prefere e por quê? |
| História | Mesma premissa, visual simplificado, voz e duração aproximada | Ordem da pista e da explicação | O desfecho parece consequência da ação do Kromo? Em que instante o avaliador percebeu a solução? |

Usar a prova de cenário antes da produção 3D cara. O artista decide a hierarquia e a silhueta. O software permite testar composição, profundidade e iluminação. O código verifica presença, posição, tempos e continuidade das camadas que receberam identificação. **A aprovação exige leitura humana da ação.** Se dois critérios entrarem em conflito, documentar qual decisão preserva a intenção da cena e repetir a prova.

---

## 4. Testes executados e como validar a próxima versão

### 4.1 Alcance da execução

Executei controles em cópias, numa pasta isolada, com Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, OpenCV 5.1.0, SoundFile 0.14.0, librosa 0.11.0, FFmpeg e FFprobe 7.1.6 e Blender 4.3.2. Verifiquei a integridade do ZIP, a sintaxe dos 12 programas Python e dos três lotes Bash. Exercitei funções ou comandos locais de 11 programas Python. O leitor externo de fala foi inspecionado sem enviar dados.

Os controles sintéticos são úteis porque o resultado certo é conhecido antes de rodar o programa. Uma falha demonstra um caso em que o método erra. A frequência dessa falha no canal exige vídeos reais rotulados. O ambiente do teste é diferente do PC Windows, das versões de renderização e do acesso ao Drive citados no material.

| Controle executado | Como reproduzir em área descartável | O que conferir |
|---|---|---|
| Entrada e lote · A01–A02 | Usar pasta nova e só arquivos fictícios. Simular saídas antigas de 3 s e vídeo mudo de 2 s. Em outra pasta, substituir os diretórios dos lotes por entradas inexistentes. | Nenhuma remoção de arquivos anteriores. Ausência de áudio e falha de lote precisam ser identificadas. |
| Cadência · A03 | Criar 60 quadros a 30 qps. Conservar os índices 0 a 29 e, depois, 30, 33, 36 até 57 com os tempos originais. Gerar arquivo de cadência variável. | 40 instantes, último início em 1,900 s. A correção de saída do FFmpeg passou no teste de contagem. A associação integral dos tempos ainda requer implementação. |
| Edição · A04 | Em 270 × 152, usar FFV1 sem perdas, 60 quadros, 30 qps. Testar continuidade, corte no índice 30, inversão espacial, preto para branco e flash de um quadro. | Conferir a tabela de A04. O flash deve ser marcado para revisão, sem virar automaticamente dois cortes. |
| Edição · A04, verificação adicional | Conferir o vídeo do Kromo em `03-Video-Kromo` e os cinco controles de `04-Controles`. | A coluna `corte` deve reproduzir os tempos originais ao usar os programas sem alterações. Em uma versão corrigida, conferir também os casos desconhecidos e a taxa por minuto. |
| Movimento · A05 | Gerar textura com `default_rng(42)`. Deslocar um retângulo de 112 × 75 em 1 px por quadro sobre preto. Comparar com a textura inteira deslocada. Alimentar os resumos com rotação pura e com escala `1,06^(1/qps)` por passo a 30 e 60 qps. | Diferenciar visibilidade do movimento de capacidade de identificar sua origem. A contraprova vertical a 60 qps incluiu fundo fixo texturizado e o mesmo objeto dentro e fora da faixa de legenda. |
| Curvas · módulo 10 | Avaliar as 13 curvas simples, as cinco de várias chaves e a elástica em 101 posições entre 0 e 1. | **Passou.** Todas as 19 produziram valores finitos no controle, começaram em 0 e terminaram em 1. A linear diferiu da reta em menos de 0,000001. Isto valida a interpolação básica. O uso em cada gesto ainda precisa de prova visual. |
| Cor e texto · A06 | Dividir o quadro em matizes HSV 1 e 179 na escala de 8 bits do OpenCV. Gerar a faixa branca sobre preto e quatro planos alternando vermelho e preto. | Registrar os falsos positivos e a diferença entre medir todos os planos e pular os pares. |
| Níveis · A07 | Em 44,1 kHz, usar ruído gaussiano com semente 55. Desvios de 0,04 para a voz artificial e 0,01 para o fundo no primeiro segundo. Depois, voz nula e fundo em 0,04 por 2 s. Usar as faixas artificiais já preparadas e pular a transcrição. | Margem pareada próxima de 12,04 dB. Ouvir o controle para distinguir ruído de pulsação quando revisar o detector de andamento. |
| Tom · A08 | A 16 kHz, gerar dois sinais senoidais de 2 s, 200 e 400 Hz, amplitude 0,05. Marcar palavras de 0,16 s a partir de 0,10 s, de 0,40 em 0,40 s. Usar `--janela 2 --ate 4` e comparar com `--de 2 --ate 4`. | A cópia corrigida devolveu 200 e 401 Hz. Verificar também os casos de silêncio e menos de cinco palavras. |
| Integração · A09 | Usar o mesmo JSON de palavras e os dois CSVs de planos do mesmo vídeo. | Registrar erro de esquema no 05 e leitura concluída no 10. A próxima versão deve manter tempos e texto iguais pelos dois caminhos. |
| Projeção · A10 | Blender em modo de segundo plano, câmera na origem, olhando no eixo −Z. Projetar pontos com Y igual a ±0,5, X igual a zero e Z negativo nas distâncias da tabela, usando `world_to_camera_view`. | Multiplicar a diferença das coordenadas normalizadas Y por 1.920. Conferir os quatro resultados de A10. |
| Texto e canal · A15–A16 | Usar as entradas pequenas descritas nos achados, com campos ausentes, uma e duas durações e duas pausas. | Verificar erros explícitos, unidade, cobertura, ordenação e ausência de sobrescrita. |

**O que ficou fora.** Não executei separação Demucs em GPU, transcrição Whisper com CUDA, transcrição paga, renderização do projeto original, publicação, leitura de contas ou acesso às curvas privadas. Não reconstruí a base completa dos 63 Shorts. As faixas artificiais testaram a lógica posterior à separação. O teste geométrico do Blender verificou a projeção, sem medir desempenho de render.

### 4.2 Antes de reativar uma conferência automática

1. Montar um conjunto de cenas reais autorizadas com cortes, flashes, chicotes, câmera imóvel, objetos que atravessam a tela, fundo liso, giro, texto, fala e pausas. Incluir exemplos horizontais e verticais, com 30 e 60 qps quando existirem.
2. Anotar o resultado correto sem consultar o detector. Combinar antes do teste o que é corte, qual o intervalo aceitável e quando usar “indeterminado”. Para um corte seco em arquivo nativo, começar com tolerância de um quadro como proposta e guardar também o erro em milissegundos.
3. Ajustar os parâmetros em um grupo de vídeos e congelar a versão. Avaliar em outros vídeos inteiros, com identificação de canal e formato. Evitar quadros vizinhos do mesmo plano nos dois grupos.
4. Emparelhar previsões e marcações uma a uma. Publicar **precisão** como acertos divididos por detecções e **sensibilidade** como acertos divididos por eventos reais. Informar falsos alarmes, omissões e cobertura em tempo. Se o denominador for zero, registrar “não aplicável”. Para trajetórias e níveis, publicar erro com sinal, erro absoluto mediano e percentil 90 nas unidades originais.
5. Conferir o resultado por vídeo e por caso difícil. Calcular incerteza entre vídeos, pois milhares de quadros do mesmo trecho não equivalem a milhares de produções independentes. Com poucos casos, apresentar os resultados individuais e as exceções.
6. Fixar antes da avaliação final o erro aceitável para cada decisão. Um falso corte pode ser tolerável numa lista para inspeção e inaceitável numa rotina que rejeita a montagem. Em qualquer operação com risco de perda, exigir preservação de todos os arquivos preexistentes e falha explícita quando faltar entrada.

---

## 5. Cobertura, prioridades e continuidade

### Mapa dos 14 módulos

| Nº | O que o módulo oferece | Decisão desta revisão |
|---|---|---|
| 01 | Método B → C | Preservar as 11 entregas e a prova privada. Ampliar o diagnóstico das divergências conforme a seção 3. |
| 02 | Bíblia de produção audiovisual 2.4 | Manter intacta. Aplicar a ressalva de inferência aos 11 itens técnicos. As referências de outro projeto mencionadas na linha 100 não definem o Kromo. |
| 03 | Kromo Lore | Testar a escolha do herói e a recompensa narrativa. Corrigir V-01, as condições de áudio e os critérios de aprovação. |
| 04 | Adaptação 3D | Identificar separadamente os testes R6 de Cinema e Kromo Ligeiro. Conferir o modelo, o cenário e a clareza da voz. |
| 05 | Quadro a quadro e áudio | Suspender uso em diretórios com dados anteriores. Corrigir lotes, relógio, indicadores e relatórios antes de recalcular. |
| 06 | Comparação com S09 e S10 | Reprocessar as quatro entradas, incluindo Whirlpool integral. Tratar diferenças como hipóteses de intervenção. |
| 07 | Shorts de Custki | Distinguir 63 episódios, três fichas e subconjuntos de análise. Conferir bordas e recuperar as tabelas de origem. |
| 08 | Retenção de longos | Usar os recursos narrativos por função. Condicionar chamadas ao público e à disponibilidade do recurso. |
| 09 | Receita 3D de Ryex | Manter os aprendizados do teste local. Medir novamente a passagem da imagem para o espaço 3D. |
| 10 | Movimento e cor | Preservar a biblioteca de curvas. Validar classificações e paleta. Separar o fluxo histórico de composição 2D. |
| 11 | Manual de produção | Manter princípios de roteiro aplicáveis. Rever tempos de fala, chamadas e instruções de imagem antigas. |
| 12 | Cérebro do canal | Tornar a orientação 3D de 25/12 executável em todas as etapas e identificar dependências ausentes. |
| 13 | Emoção Dirigida | Manter as oito alavancas em teste contra a capa de controle, com validação apropriada a cada formato. |
| 14 | Apoio a fala, roteiro e dados | Corrigir janelas, integração, leitura de roteiro, estatísticas e tratamento de erros externos. |

### Registro de continuidade · 25/12/2026

**Projeto e objetivo.** Kromo / Kromoverso, animação 3D em português para crianças e jovens no Brasil. Revisão técnica e editorial independente dos métodos que extraem identidade de conteúdo e visual de vídeos de referência para orientar criações originais. Entrega em parecer separado. Os anexos foram interpretados como material para revisão, sem autorização para alterar o pacote ou mudar padrões do canal.

**Materiais de referência na Biblioteca.** `LEIA PRIMEIRO - objetivo de cada metodo.md` e `metodos-de-analise.zip`, edição de 25/12/2026. Para distinguir versões de mesmo nome, o SHA-256 do ZIP examinado é `245e2685d152145e372ea484af6d47a312ab18cec3b630dd790f3cbc2333a8b2`. As fontes externas vinculadas nos achados foram consultadas em 25/12/2026. As regras do YouTube devem ser reconferidas se a plataforma ou as opções da conta mudarem.

**Material adicional de A04.** A cópia examinada de `primeiro-minuto.mp4` tem SHA-256 `da1aa8de5c19534dce8c3e5289a084452bee4f163d21e61173d1d486591d2bfa`. Na próxima revisão, conferir os quadros 291 e 464 na linha do tempo da mesma montagem. Manter separados os resultados dos programas originais, a proposta de correção do cálculo e os resultados de qualquer detector futuro.

**Dependências que faltam para reproduzir os resultados históricos.** Começar por uma referência integral, um original do canal e os respectivos arquivos de quadros, planos, palavras, som e resumo. Para o 06, identificar a versão de 141 s de Whirlpool e o comando corrigido. Para o 07, recuperar `historias.csv`, `medidas-63.csv`, as fichas #53, #62 e #23 e os programas de análise sonora citados. Para o 09, recuperar os dados por vídeo e o cálculo de cor a um quadro por segundo. Para produção, conferir o catálogo de identidades, o modelo 3D aprovado, os testes locais e as versões de `montagem`, `mixar_som.py` e `conferir_padrao.py`. A ausência no ZIP limita a reprodução independente. Esses arquivos podem existir no repositório de origem.

| Ordem de retomada | Responsável sugerido | Situação e condição de fechamento |
|---|---|---|
| 1 · A01–A02 | Manutenção dos programas | Dois achados críticos abertos. Isolar o áudio em cópia e repetir a prova de preservação. Em seguida exigir erro visível em lote inválido. |
| 2 · A03–A04 e A09 | Engenharia de vídeo | A contagem de quadros foi recuperada no controle. A04 foi reproduzido nos testes e examinado no Kromo. A correção ainda exige validação dos tempos, dos cortes e da integração na versão de produção. |
| 3 · A05–A08 | Imagem e som | Ajuste da origem de F0 aprovado apenas na cópia sintética. Os demais indicadores dependem de correção e confronto com cenas reais. |
| 4 · A10–A11 | Direção 3D e roteiro | Correções propostas. Fazer primeiro a prova do cenário do S11 e a leitura em português. Confrontar o resultado com uma cena de referência da mesma função. |
| 5 · A12–A13 | Edição e publicação | Faltam dados comparáveis e verificação por obra de público, recursos disponíveis e licenças. Não há decisão de publicação neste parecer. |
| 6 · A14–A16 | Responsável pelo manual e pelas ferramentas | Separar versões, validar o roteiro e consertar o tratamento de dados ausentes. Conferir em um projeto novo. |

**Ponto exato de retomada.** Abrir uma cópia nova de `05/audio_faixas.py` e testar A01 com entradas descartáveis. Preservar os identificadores A01–A16. Na revisão seguinte, marcar cada item como resolvido, parcial, não resolvido ou não verificável, com versão e prova. Nenhuma alteração foi aplicada aos originais.
