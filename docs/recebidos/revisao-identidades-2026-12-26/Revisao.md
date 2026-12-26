# Kromoverso · Revisão das identidades

26 de dezembro de 2026 · Parecer técnico e proposta de revisão

## Resumo em 10 linhas

1. **Parecer** · O material serve para testar um piloto de terror com virada. Ainda exige revisão humana antes de aprovar um episódio ou fixar o método.
2. **Cortes** · Nos 43 vídeos, os dois detectores marcaram juntos o mesmo quadro em 2.692 ocasiões. Em outras 2.322, só um sinalizou mudança.
3. **Abertura** · Em 13 dos 43 vídeos há mais picos por minuto nos primeiros 3 s. Após o filtro de planos, esse total cai para 10. A reação simultânea foi descrita em 7 dos 16 vídeos de terror.
4. **Ação** · A ferramenta não leu o arquivo do transcritor. Após a conversão, gerou só uma imagem para conferir duas ações e várias quantidades.
5. **Som** · O mixador aceitou pico de +0,9 dBTP para teto de −1. A autorização de uso das faixas também precisa ser conferida por entrega.
6. **Preservação** · O índice ainda lista a capa no lugar do som. O conjunto de 43 referências tem 41 IDs formalmente agrupados e dois vídeos prováveis.
7. **Primeira mudança** · Registrar em um único arquivo as fontes, versões e decisões. Separar regra escolhida, referência medida e hipótese.
8. **Segunda mudança** · Usar uma linha do tempo única para cortes, ações, palavras e eventos sonoros, com revisão independente nos casos duvidosos.
9. **Terceira mudança** · Testar um esboço animado curto e sua exportação final antes de produzir o episódio inteiro.
10. **Base confirmada** · As 44 medidas visuais de grupo foram reproduzidas. Oito resultados de fala, dois por grupo, dependem das transcrições originais ausentes.

## Evidência dos vídeos

**O que foi conferido.** Usei os quatro anexos substitutos de 26/12/2026. O prompt, o catálogo e a identidade sonora avulsos coincidem byte a byte com os correspondentes do ZIP de 35 arquivos. A revisão anterior considerada foi a que veio dentro dele. Os originais ficaram intactos. A análise automatizada frame a frame percorreu **315.838 quadros** de 43 vídeos, com duração de imagem somada de 1 h 40 min 45,75 s. A inspeção visual de trechos foi amostral e está especificada abaixo. Não houve avaliação independente por duas pessoas.

**Como ler.** O indica observação nos documentos ou no código. M indica contagem, execução, amostra visual ou cálculo desta revisão. P indica parecer e proposta, inclusive as colunas de correção e teste. A confiança é alta nos cálculos reproduzidos nestes arquivos e média na identificação histórica dos dois extras e nas leituras visuais pontuais. O efeito das escolhas sobre retenção permanece indeterminado. Os resultados originais de audiência, anotações humanas, licenças e projetos de edição não foram auditados diretamente.

### Quais vídeos entraram

- **M · Quatro grupos.** Os nomes de arquivo dentro de [Canais](https://drive.google.com/drive/folders/1HAkQn66oNYn0V0wp55C4mOTNzLGwqS9d?usp=drive_link) → Histórias Roblox → [Referências](https://drive.google.com/drive/folders/1bkBhU2lMPJQwIOcbz3LDUVN1JT_KCq8u) permitiram recuperar os 41 IDs de grupos.json. Para o TikTok, o prefixo tt foi usado como no catálogo. O vídeo de Yoshi foi localizado em Dancinhas e música. Há 43 hashes distintos no conjunto analisado.
- **O + M · Dois adicionais.** O ESTUDO menciona dois relatos de [Seven Story](https://drive.google.com/drive/folders/1ou5YdCCUU0PS6WZzv27b3J6BHtKp_0m2) fora do molde. Localizei NKMqn4BSqj4 e i4VaT2wH7sM nessa pasta. Têm 47,93 e 53,92 s, 20 e 34 marcações retidas. Só os usei para testar a reconstrução geral. Somá-los aos 41 dá 155,1 s, 27,8 candidatos/min e 1,53 s de plano mediano. Arredondando como o estudo, os resultados são 155 s, 27,8 e 1,5 s. O total com mais movimento no início passa de 28 para 29. A hipótese é compatível com os dados, mas as medianas não identificam uma lista de forma única.
- **Limite.** O ZIP não traz dados/videos.txt, dados/medidas-frame-a-frame.csv nem hashes históricos. Coincidência de ID e números sustenta a reprodução. A origem exata dos 43 arquivos históricos permanece em aberto. Nenhum vídeo novo foi usado para aumentar a amostra dos quatro formatos.

### Os detectores medem os mesmos cortes?

**Em parte.** Os dois procuram mudanças entre quadros adjacentes. Cada um usa um sinal diferente. Em **2.692 posições** marcaram exatamente a mesma fronteira. Com tolerância de um quadro e sem reutilizar uma marca, há 2.715 pares. Uma concordância pode ser um efeito visual que enganou os dois. Uma discordância pode ser um corte real encontrado por só um deles.

| Leitura em todos os 43 arquivos | Quantidade | Como interpretar |
|---|---:|---|
| F1 antes do filtro | 3.250 | Mudanças acima do limiar de cor |
| F1 depois do filtro | 2.943 | Fronteiras da tabela de planos do estudo |
| F2 no modo vertical | 4.763 | Saltos de diferença da imagem em cinza |
| Só F1 no quadro exato | 251 | Revisar posição, efeito ou corte exclusivo |
| Só F2 no quadro exato | 2.071 | Mesma verificação, com outro detector |

**M · F1, ferramenta do estudo.** Executei a medição e o filtro de planos recebidos. O programa mantém largura de 270 pixels e respeita a proporção. Compara histogramas de matiz e saturação por distância de Bhattacharyya. Acima de 0,45 há um pico. O filtro exige distância de pelo menos três quadros em relação ao pico bruto anterior, contando também o início. Se o pico anterior saiu da lista, ainda influencia o próximo. O filtro elimina 307 posições.

**M · F2, ferramenta de movimento.** Faltou `movimento.py`, importado para ajustes de curva. Isolei a leitura e a regra original de detecção sem executar o programa completo. No modo vertical, o vídeo é redimensionado para 270 × 480, o que estica os oito arquivos 3:4. A imagem em cinza é reduzida a 96 × 54 e suavizada em 3 × 3. Marca-se a diferença média absoluta acima de 22 e também acima de três vezes a mediana das últimas 15 diferenças disponíveis mais 6. O histórico começa em zero. Não há o filtro de três quadros de F1. Em Stone Maker, a função `medir` original isolada confirmou exatamente as 149 posições. Essa função também foi usada nos controles e nos cortes inseridos. A comparação não valida as curvas de câmera.

**M · Pareamento.** Primeiro uni apenas marcas no mesmo ID e quadro. Depois, para cada sobra de F1 em ordem, procurei o quadro anterior e depois o posterior em F2, sem repetir pares. Ganham-se 23 pares com essa tolerância. O resultado depende do critério. Use o mesmo critério ao comparar versões.

**M · Caso Stone Maker.** No vídeo N0mHaSxXqCI, o quadro 39 ainda mostra o personagem com roupa listrada. No 40, aos 0,650 s, a imagem muda para um grupo com uma criança à frente. É uma troca visual nítida. No vídeo inteiro F1 reteve 87 candidatos e F2 marcou 149. Destes, 86 coincidiam no quadro exato. A taxa de F1 é 31,7/min e a de F2 é 54,3/min. Nenhuma das duas taxas reproduz os 48/min citados no relatório de ganchos. Uma marca ficou só em F1 e 63 só em F2. A mediana dos sete do Baseplate por F1 é também 31,7, por coincidência.

**M · Dois desacordos conferidos frame a frame em Stone Maker.** Aos 6,100 s, quadro 367, só F2 marcou. A mesma figura clara na caverna passa a ocupar mais da tela e muda a posição dos braços. Aos 88,917 s, quadro 5.336, só F1 marcou. O personagem listrado continua deitado, com alteração no enquadramento, expressão, luz e palavra na tela. Esses exemplos localizam mudanças visíveis. Só o arquivo de edição ou uma referência independente poderia resolver com segurança as junções ambíguas.

**M · Casos que exigem imagem.** Em ECxo4BdOyWI, de 38,417 a 38,533 s, faixas claras cruzam a cena e o fundo de vegetação continua visível. F1 sinaliza os quadros 2307, 2309, 2310 e 2311 e mantém apenas 2307. A sequência não comprova quatro cortes. Em l3miv_zzRJ4, o começo está borrado até o grupo aparecer. O pico bruto no quadro 3 desaparece na tabela de planos. Em fSbU3rBxLrg, de 41,85 até antes de 42 s, conferi nove quadros. O piso externo dá lugar a um interior durante o borrão. As duas marcas retidas estão separadas por 50 ms. Proponho classificar esse intervalo como “transição rápida, edição subjacente incerta”.

### Teste com cortes conhecidos

**M · A resposta objetiva sobre o método recebido.** Sem trocar o detector F1, inseri 86 junções entre trechos da própria base. Em cada par, defini o primeiro quadro da segunda parte como referência antes de executar a ferramenta. F1 encontrou **85 das 86 junções exatamente nesse quadro**. A falha foi entre dois trechos do mesmo vídeo do OddlyBlox, fSbU3rBxLrg, quadro 181 do ensaio interno de altura 360. **F2 também achou 85, mas falhou em outra junção**, de spTXhJktBQg para wqS5del6NU0, ambos do SensBlox, no quadro 133 do ensaio entre vídeos de altura 360. Em 84, ambos acertaram. Na união dos detectores, todas as 86 junções tiveram ao menos uma marca. Isso não prova que somar as listas melhore o resultado geral. O controle de clarão mostra o risco de falsos alarmes.

Nas duas primeiras linhas, a contagem representa junções detectadas no quadro exato. Nas demais, indica todas as marcações do controle, inclusive alarmes falsos. Não se pode estimar a precisão nos vídeos naturais a partir dos 86 casos.

| Controle | Referência | F1 retido | F2 |
|---|---:|---:|---:|
| Mesmo vídeo, instantes distantes | 43 | 42 | 43 |
| Vídeos diferentes, mesma proporção | 43 | 43 | 42 |
| Dois segundos de imagem estática | 0 | 0 | 0 |
| Troca de vermelho para verde | 1 | 1 | 1 |
| Metades coloridas trocadas de lado | 1 | 0 | 1 |
| Giro com borrão, sem edição | 0 | 0 | 0 |
| Giro com borrão e troca no meio | 1 | 0 | 1 |
| Clarão de um quadro e volta, sem mudança de plano | 0 | 1 | 2 |

**Como repetir.** Na ordem do CSV 03, separar vídeos por altura. De cada um, selecionar 12 quadros consecutivos a partir da parte inteira de 25% do total e outros 12 a partir de 75%, com índice inicial zero. Unir o primeiro trecho ao segundo do mesmo ID. Depois ligá-lo ao segundo do próximo ID da mesma altura, voltando ao primeiro no fim. Usar FFV1 sem áudio a 30 fps, largura 270, altura 360 ou 480. Cada um dos quatro ensaios tem junções avaliadas nos quadros 13, 37, 61 e assim por diante, contando desde 1. Ignorei as fronteiras entre os pares e edições preexistentes dentro dos trechos. O resultado de F1 repetiu-se na seleção sequencial por índice após seleção por tempo. Não foi medido o número de falsos alarmes em todas as tomadas naturais.

**De onde veio a conta de 30,5.** Na revisão anterior, dividir um plano por 59/30 s e multiplicar por 60 produzia 30,5 em dois segundos sem corte. O detector não tinha sinalizado nenhuma troca nesse controle de imagem estática. O valor de 30,5 vem do cálculo relatado na revisão anterior incluída no ZIP. Agora a taxa usa 60 × (planos − 1) ÷ duração completa em segundos. Os controles com zero e uma troca retornam 0 e 30. A correção da fórmula é válida. A seleção das fronteiras requer verificação própria.

### Comparação por formato

**M · Reprodução.** Recalculei 11 medidas visuais em cada um dos quatro grupos. As **132 comparações** de mediana, mínimo e máximo coincidem nas três casas de metricas-por-formato.json. O conjunto inclui duração, taxa, plano, saturação, brilho, movimento, razão de movimento, cortes iniciais, zoom, pan e índice de branco da legenda. Essa coincidência confirma como os números foram obtidos. A validade de cada interpretação é examinada nos achados.

| Recorte | n | Duração (s) | Candidatos/min | Plano (s) | Pan | Zoom | Movimento | Saturação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 41 IDs do JSON | 41 | 157,0 | 27,8 | 1,53 | 9,3462 | 13,72 | 0,094 | 0,502 |
| 41 + 2 Seven Story | 43 | 155,1 | 27,8 | 1,53 | 9,3851 | 14,2 | 0,095 | 0,502 |
| Baseplate | 7 | 162,2 | 31,7 | 1,42 | 9,0956 | 12,83 | 0,023 | 0,499 |
| Ryex | 7 | 158,4 | 35,5 | 1,42 | 9,6933 | 23,24 | 0,094 | 0,547 |
| Terror | 16 | 159,05 | 31,4 | 1,46 | 9,6276 | 13,365 | 0,0485 | 0,485 |
| Terror central | 14 | 159,05 | 29,6 | 1,495 | 9,6276 | 13,22 | 0,0485 | 0,485 |
| Terror central sem Baseplate | 7 | 141,0 | 17,0 | 2,32 | 16,1247 | 13,61 | 0,09 | 0,435 |
| Desigualdade | 10 | 158,65 | 34,0 | 1,435 | 8,7395 | 20,3075 | 0,101 | 0,514 |
| Desigualdade central | 7 | 157,3 | 32,5 | 1,42 | 8,2195 | 16,93 | 0,108 | 0,547 |
| Desigualdade sem Ryex | 3 | 168,8 | 24,8 | 1,85 | 8,1233 | 14,43 | 0,13 | 0,425 |
| Aventura | 9 | 141,0 | 20,5 | 2,07 | 15,7185 | 18,645 | 0,103 | 0,555 |
| Sem Jake | 8 | 140,2 | 19,85 | 2,275 | 20,1164 | 19,96 | 0,1 | 0,4955 |
| Sem CusterkMC | 8 | 149,0 | 19,85 | 2,275 | 20,1164 | 24,07 | 0,1 | 0,4955 |
| Sem ambos | 7 | 141,0 | 19,2 | 2,48 | 24,5143 | 29,495 | 0,097 | 0,436 |
| Comédia | 6 | 83,35 | 30,0 | 1,465 | 2,6217 | 6,975 | 0,075 | 0,4815 |
| Comédia central EN | 3 | 75,1 | 32,5 | 1,33 | 2,254 | 3,61 | 0,04 | 0,615 |
| Bordas PT | 3 | 130,8 | 27,5 | 1,6 | 4,9074 | 7,36 | 0,108 | 0,468 |

Medianas de valores por vídeo, com peso igual por vídeo. Pan é o módulo do deslocamento líquido por segundo em porcentagem da largura. Zoom é o módulo da variação líquida de escala em %/s. Movimento é a mediana de mexe, uma fração dos pontos, não uma nota de atuação. Saturação é a mediana das médias espaciais de S/255 em HSV. Os agrupamentos “centrais” seguem a classificação descrita nos textos. A revisão não criou uma segunda classificação independente a partir de uma transcrição integral.

**O que muda na prática.** Nos primeiros 3 s, 29/43 têm mediana maior da medida de movimento e 13/43 têm taxa maior de picos brutos por minuto em comparação com o restante do próprio vídeo. Ao usar as marcações filtradas nas duas janelas, q6V41yMV9tE, RvaEBKl_MKw e sdQz3x8CKD4 deixam de cumprir a regra e o segundo resultado vira 10/43. É possível manter a orientação de animar o começo, sem fixar uma meta de cortes a partir desses 13.

### Som dos arquivos entregues

**M · Medição independente.** Medi a primeira faixa de áudio decodificada de cada MP4 com o filtro ebur128 e pico verdadeiro do FFmpeg [11]. Para os 43, a mediana foi **−14,0 LUFS integrados**, com faixa de −17,8 a −9,6. A mediana de LRA foi 2,5 LU. O pico mediano foi −0,5 dBTP, com extremos de −5,5 e +1,2. Em 25 de 43 o teto interno de −1 dBTP seria ultrapassado. Essa comparação não julga o master de origem ou uma regra da plataforma.

| Recorte | n | LUFS integrados, mediana | LRA, mediana em LU | Pico mediano em dBTP | Acima de −1 dBTP |
|---|---:|---:|---:|---:|---:|
| Terror | 16 | −14,1 | 2,45 | −1,05 | 7 |
| Desigualdade | 10 | −11,7 | 3,0 | +0,3 | 10 |
| Aventura | 9 | −13,9 | 2,6 | −0,2 | 5 |
| Comédia | 6 | −14,25 | 2,55 | −2,1 | 1 |
| Baseplate | 7 | −14,1 | 2,1 | −0,2 | 6 |
| Ryex | 7 | −11,1 | 3,0 | +0,3 | 7 |

**Limite de interpretação.** A diferença entre os dois canais é 3 LU nas medianas de arquivo. O nível final não permite deduzir a diferença de volume entre voz e música, a mixagem de origem ou a inteligibilidade da narração. Não houve nova transcrição integral, separação neural dos 43 vídeos nem avaliação da retenção no Studio. As oito medidas pendentes são duas por formato, sílabas por segundo falando e ocupação de fala.

## Achados e testes de aceite

**P · Prioridade.** São 5 críticos, 26 graves, 14 moderados e 1 leve. Crítico significa risco de autorizar uma entrega errada ou invalidar a medição central. Grave muda uma decisão ou impede a reprodução. Moderado limita a comparação. Leve é uma ambiguidade de leitura. Os testes da última coluna são propostas para aprovar a correção. As execuções já feitas estão na coluna de prova.

**Como localizar.** Números após a sigla são linhas do arquivo recebido, contadas a partir de 1. Um código com hífen também pode ser um ID do catálogo. A coluna de prova usa O para leitura e M para teste ou cálculo. A gravidade e as propostas são pareceres.

- Em `cerebro/`, K é `catalogo-de-identidade.md`, C é `identidade-de-conteudo.md`, V é `identidade-visual.md`, S é `identidade-sonora.md`, Índice é `identidades.md`, Música é `musicas-3d.md`, Ficha é `3d/ficha-de-planos.md` e Bíblia é `biblia/Biblia_de_Producao_Audiovisual.md`.
- BP é `analises/08-baseplate/identidade.md`. Em `analises/09-referencias-roblox/`, E é `ESTUDO.md` e G é `reports/Ganchos validados em Shorts de Roblox.md`.
- Em `analises/10-formatos/`, T, D, A e H indicam `terror-com-virada.md`, `desigualdade-heroi-excecao.md`, `aventura-sobrevivencia.md` e `comedia-meme.md`. Grupos é `grupos.json`. O outro JSON é `metricas-por-formato.json`. Em `scripts/`, Início, Lote, Consolidar e Métricas correspondem respectivamente a `comeco_3s.py`, `medir_lote.sh`, `resumir_referencias.py` e `metricas_por_formato.py`.
- Em `ferramentas/`, F1 a F6 correspondem a `quadro_a_quadro.py`, `medir_movimento.py`, `medir_cores.py`, `audio_faixas.py`, `transcrever_local.py` e `folhas_planos.py`. F7 é o conjunto de scripts de formato. F8, F9 e F10 são `medir_voz.py`, `roteiro_medir.py` e `conferir_acoes.py`. Resumo é `resumo_referencias.py` e Mix é `mixar_som.py`.
- F11 refere-se a `desempenho_youtube.py`. F12 é leitura humana, F13 é pesquisa e F14 usa FFmpeg e ffprobe. F9 e F11 estão citados e ausentes. Pedido é `docs/prompt-revisao-identidades.md`.

| Nº | Gravidade | Arquivo e trecho | Problema | Prova | Correção proposta | Teste de aceite |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | Crítico | K 280–286 · C-G1 e C-G7. F1 64–65, 106 e 123–129. Início 11–18 | A abertura e o vídeo usam listas diferentes de cortes. | M · Nos 43, a contagem antes de 3 s muda em 14 vídeos. A afirmação de mais cortes no início vale para 13 com picos e 10 com filtrados. O flash de um quadro gera dois picos e sobra um. | Salvar uma lista de eventos com estado bruto, retido e validado. Calcular todas as taxas sobre o mesmo estado e tempo completo. | Em quatro segundos com eventos em 1, 2 e 3 s, obter 40/min no início e 60/min depois. O script atual dá 62,1 no segundo trecho. |
| R02 | Crítico | F1 64–65 e 123–129. F2 148–161. A 23–27. D 212–215 | O sistema confunde descontinuidade visual com troca de plano e pode perder cortes reais. | M · Na junção de duas partes do OddlyBlox a distância 0,3597 não alcançou o limiar 0,45. Em 41,883 e 41,933 s do original sobraram duas marcas durante um borrão. Não há prova de duas edições. | Tratar medidas como candidatos. Rever em velocidade reduzida a vizinhança, os giros e também trechos sem marcações. Conservar dúvida onde a edição é invisível. | No teste cego com fronteiras conhecidas, publicar perdas e alarmes falsos por classe. Contar uma transição apenas uma vez. |
| R03 | Crítico | F5 13–18. F10 15–41. Ficha 40–50. Mix 95–96 | A conferência prometida pode nem abrir a transcrição e não comprova ações. | M · O JSON no formato de F5 gerou KeyError em palavras. Após a conversão, somente “puxei” virou imagem na sequência com duas ações e quantidades. F10 procura palavras, desloca o instante e suprime vizinhas. | Padronizar tempo, ID da palavra, falante e eventos. Anotar preparação, contato, deslocamento e retorno. Conferir o trecho contínuo. | Rodar F5 → adaptador → F10 e mapa de som. Em P31, duas puxadas ou passagem da mão pela corda reprovam, mesmo com fala correta. |
| R04 | Crítico | S 31–35. Mix 19–23 e 197–213. K S-E5 | O programa aceita arquivo acima do próprio teto de pico verdadeiro. | M · O mixador indicou “ok” e −11,0 LUFS para o MP3. Após decodificação, medi −11,1 LUFS. Na saída decodificada, o pico medido chegou a +0,9 dBTP, 1,9 dB acima do teto. O WAV também excedeu o teto. | Limitar com medição de picos entre amostras e verificar de novo após codificação. Se necessário, reduzir ganho e registrar desvio do alvo. | Repetir os dois sinais de calibração e o arquivo final. Só aprovar se o pico for no máximo −1 dBTP e o alvo integrado tiver sido verificado. |
| R05 | Crítico | S 23–35. Música 9–20 e 30–33. K P14 | Um ativo padrão pode impedir a disponibilidade de um Short inteiro. | O · O projeto registra bloqueio do S15 e admite faixas com possível reivindicação. Há promessa de ausência de risco para alternativas. A documentação da plataforma trata reivindicação ativa em Shorts acima de um minuto [1]. | Guardar comprovante de uso por versão, prever substituição autorizada e preservar veto existente. Distinguir risco, permissão e resultado de verificação. | Simular faixa sem documento e reivindicação ativa em vídeo de 150 s. A versão não pode receber o estado liberado. |
| R06 | Grave | K 21–32 e 395–414. Índice 8–17, 32–34. C 15–23 | Duas sessões podem carregar combinações diferentes. | O · O índice ainda conta capa como terceira identidade, fala em dois arquivos e aponta três. P também diz proteger duas. No texto atual som é a terceira. | Fixar três referências obrigatórias V, C e S. Capa é publicação. Usar índice gerado com estados e versões. | Abrir em duas sessões sem histórico. Ambas devem selecionar o mesmo perfil e rejeitar uma versão sem S. |
| R07 | Grave | E 12–23, 55–72. Grupos. T 7–15. D 7–14. A 7–14. H 6–14 | Universo, mecanismo e grupo de trabalho aparecem misturados. | O+M · 16 + 10 + 9 + 6 = 41 IDs únicos. A relação geral descreve 16 + 8 + 8 + 4 = 36 posições para 38 aberturas. Dos cinco anunciados fora, enumera quatro e Grans reaparece em terror. | Um registro por vídeo, com origem, grupo antigo, regra inicial, mecanismo principal, borda e exclusão. Manter os dois Seven Story fora dos quatro cálculos. | Fechar todos os totais por chave e justificar cada diferença. Não confirmar 43 arquivos históricos nem 23 canais com a lista parcial. |
| R08 | Grave | C 27–36. E 38–40, 55 e 88–90. T 21–24 e 125–126. D 107–126 | O número 43/43 foi estendido de fala para imagem. | O · O estudo registra primeiro tempo de palavra em 0,0. Para abertura por regra relata 38/43. Em terror cita 13/16 com evento e 7/16 com reação simultânea. Em D há amostra a 2,0 s, fora de “antes de 2”. | Manter a decisão criativa. Separar início audível, início registrado, regra falada, prova visual e reação simultânea. | Um caso que só mostra os dois a 2,000 s falha em “antes de 2”. Palavra registrada a zero não preenche coluna visual. |
| R09 | Grave | C 30–51, 66–79. H 22–30 e 48. T 81. Ficha 23–34 | Há requisitos gerais incompatíveis com alguns planos e formatos. | O · Reação de rosto em todo plano conflita com detalhe exclusivo de pés ou mãos. Monstro em 4–6 planos não serve a uma aventura sem criatura. A faixa de 140–170 s não cobre a comédia central. | Definir domínio de aplicação e sinalizar conflitos ao dono. Até decisão, preservar regras escolhidas e bloquear exceção tácita. | Passar um detalhe sem rosto, uma comédia de 75 s e um terror de 150 s pelo perfil. Exigir justificativa de cada exceção. |
| R10 | Grave | C 82–90. V 46–56. G 48, 72–82. E 114–124 | Uma hipótese sobre retenção foi tratada como causa. | O · S15 reúne várias diferenças sem teste isolado. Os estudos externos medem outros desfechos ou contextos. A comparação entre vídeos com curtidas diferentes tampouco controla alcance [8–9]. | Manter medo moderado e ausência de sangue como direção criativa. Remover certeza causal sobre feiura, névoa e faixa de cor. | Cada frase sobre desempenho deve indicar métrica, público, janela e desenho de teste. Sem isso, fica como hipótese. |
| R11 | Grave | G 9, 17, 48 e 82. E 114–123. K C-J2 e C-J3 | A meta de escolha no feed parte de outro indicador. | O · Os 60,56% do S04 são chamados de retenção e depois viram base de uma meta de quem fica. Duração assistida e decisão de continuar têm denominadores diferentes [5–6]. | Criar campos separados. Vincular a informação ao export original, janela e superfície. Retirar a comparação até recuperar o dado. | Se houver apenas percentual médio visto, a escolha no feed deve permanecer indisponível. |
| R12 | Grave | G 48. BP 24–29. F1 e Resumo 18–27 | A taxa de Stone Maker não é reproduzível na versão atual. | M · Em N0mHaSxXqCI, 9.878 quadros, 88 planos e 87 marcas em 164,633 s dão 31,7/min. A conta anterior daria 32,1. O texto cita 48 e 1,24 s. O plano mediano atual é 1,18 s. | Preservar o valor antigo como sem versão identificada. Anexar hash, detector, opções e tabela de eventos à nova medida. | Reabrir o mesmo arquivo e comparar a lista, inclusive a troca no quadro 40. Não atribuir a diferença à fórmula sem reproduzi-la. |
| R13 | Grave | F4 86–115 e 155–178. Resumo 53–58 | A01 ainda não protege o conjunto final de resultados. | M · Entrada muda retornou 2 e preservou material alheio. Um eventos.csv antigo continuou na saída e o resumo tentou ler db_mediano inexistente. Diferença de uma amostra passou pela tolerância e quebrou a soma. | Criar pasta por execução, alinhar comprimentos por regra explícita e publicar manifesto após todos os arquivos. Mudo é estado válido sem métricas de som. | Rodar com som, depois sem som no mesmo destino lógico. Nenhum evento antigo pode aparecer como atual. Testar também diferença de uma amostra. |
| R14 | Grave | Resumo 63–78. Lote 4–16. Consolidar 7–15 | A02 cobre casos isolados e deixa lote parcial parecer completo. | M · Pasta vazia gerou saída 1 e as colunas da segunda medição apareceram. Um terceiro item incompleto foi omitido. Lista inexistente terminou em FIM e código 0. Marcador velho pulou o trabalho. | Conferir entradas esperadas, arquivos, versão e hash antes de concluir. Listar cada falha e terminar com código de erro quando faltar item obrigatório. | Usar três entradas com uma incompleta, diretório com espaço e marcador antigo. Exigir 2/3, nome do pendente e falha. |
| R15 | Grave | F1 30–62 e 119. Resumo 18. F2 30–44 | O relógio não é confiável para toda fonte. | M · Controle de taxa variável com 40 quadros terminou em 59 linhas de F1. Nos 43 arquivos atuais, quantidades e tempos nominais conferiram. A espera do decodificador não verifica sucesso. | Preservar tempo de apresentação de cada quadro e duração do último. Checar erro, vídeo truncado e arquivo de um quadro. | O controle deve gerar 40 tempos originais, último em 1,9 s. Um quadro não pode causar divisão por zero. |
| R16 | Grave | F1 67–88. F2 28–30 e 211–230. A 19–27. H 34–36 | O resíduo é tratado como atuação e o giro pode ser classificado como parada. | M · F1 mede fração dos pontos com erro acima de 2 px. F2 usa área residual. Sem rastreio pode sair zero. Em teste isolado o total de giro de 30° ficou como parada. | Separar câmera, sujeito e erro. Marcar faltante, medir fundo estável e registrar rotação, cobertura e oscilação. | Câmera fixa com ator móvel, câmera girando e parede lisa devem produzir três estados distintos. |
| R17 | Grave | F1 100–114. K V-K3 e C-H4. H 32–35. D 331. A 327 | A coluna de legenda não mede texto nem sua área. | M · Amarelo deu 0, branco 0,1442 e faixa branca sem letra 0,9112. No Drive, T22 deu 0 e LF 0,49875 por mediana dos planos. | Renomear a saída como contraste de branco na faixa. Medir caixas e tempos reais por anotação ou leitura automática validada. | Testar amarelo, branco, borda, fundo de papel, texto de placa e quadro vazio. Separar localização, palavras e tempo. |
| R18 | Grave | K 38–54. F3 20–28 e 40–59. F6 5–15 | F3 não entrega uma paleta para cada plano. As tabelas de plano são incompatíveis. | M · F3 pede duracao, inicio e fim. F6 pede t_ini e dur. Houve falhas cruzadas. Quatro planos alternados de 1 s geraram duas amostras vermelhas e uma paleta conjunta. | Padronizar uma tabela com ID e tempos. Cobrir todos os planos ou nomear a amostragem. Registrar semente, recorte e cores por plano. | Os quatro IDs devem voltar com as cores certas. Um plano de 0,3 s não pode desaparecer sem motivo. |
| R19 | Grave | F5 9–18. F8 55–63. F10 15–41. Mix 65–70 e 95–96 | Cada ferramenta espera outra representação de fala. | O+M · F5 usa segmentos e palavras. F8 aceita words com type ou depende de montagem. F10 e Mix esperam palavras no topo. Índice de palavra 99 no controle foi levado ao fim + 0,3 s. | Manter um esquema único com ID e tempos em segundos, adaptadores testados e rejeição de referência inexistente. | A mesma fala deve passar por todos os leitores, preservar tempos, recusar índice fora da lista e aceitar fala ausente. |
| R20 | Grave | F8 202–233 e 369–387. K S-A2 | A curva de interpretação reutiliza outro intervalo. | M · Sinal com 2 s a 200 Hz e 2 s a 400 Hz deu 200 e 200 nas janelas. A segunda isolada ficou próxima de 401. Quatro palavras provocaram erro em None.items. | Fatiar sinal e tempos com a mesma origem. Tratar amostra insuficiente. | Cada janela deve concordar com o corte isolado dentro da resolução do estimador. Caso curto deve voltar sem dado. |
| R21 | Grave | F4 1–5, 108–116, 142 e 155–168. K S-B2 a S-C3 | O programa separa voz e outras fontes, sem isolar música e efeitos de forma confiável. | O+M · A saída inclui bateria, baixo e resto [10]. Tom de teste sem pulso recebeu 117,5 BPM. A diferença indicada foi 0 dB onde as janelas simultâneas tinham +12,04 dB. A transcrição ainda seleciona CUDA. | Medir pares simultâneos, declarar fonte e separar ataques, batidas e efeitos confirmados. Respeitar a opção de dispositivo. | Misturar fala conhecida, fundo e efeito isolado. Medir +12,04 dB no intervalo pareado. Ausência de pulso deve ficar sem BPM confirmado. |
| R22 | Grave | S 17–20 e 42–56. Métricas 7–30. H 53–69. D 22–31 | O contador de vogais não sustenta a comparação direta entre idiomas. | O + M · O contador dá 2 para saúde, 1 para país, 1 para lua, zero para 10 e 1 para table. Trata todo idioma diferente de pt como inglês. A tabela informa 7,5 no S18 e 7,9 no S15, com cinco referências em português. | Revisar pronúncia e algarismos, idioma e cobertura. Comparar PT com PT em cenas semelhantes. Calibrar por língua antes de cruzar idiomas. | Publicar erro por sotaque e língua contra trechos transcritos manualmente. Separar articulação, pausas e fala sobre duração total. |
| R23 | Grave | Consolidar 15–31. F8. K S-A4. H 55. D 139 | A ocupação pode ultrapassar 100% e o critério de pausa muda. | M · Intervalos 0–2,5 e 2–3,7 num vídeo de 4 s produziram 105%. A união é 92,5%. Há cortes de pausa em 0,25, 0,4, 0,8 e 1 s. | Usar união de intervalos por pessoa e global, guardar sobreposição e definir se igualdade entra. Contar início e cauda à parte. | Exigir 92,5%, 0,5 s de sobreposição e resultados definidos para pausas de exatamente 0,4 e 1 s. |
| R24 | Grave | S 13–21, 24–35. Música 19 e 30–33. Mix 136, 154–159 e 183 | A configuração omitida difere do padrão aprovado. A regra de usar o modelo mais novo pode mudar a voz entre sessões. | O · Padrão B pede −9, 10 e −7. O código assume −9, 4 e 0, com base adicional de −6 para efeito. Há rampa inicial de 0,05 s, exceção C e voz vinculada também ao modelo mais novo. | Fixar modelo, parâmetros e versão por receita. Tornar explícita a exceção C, incluindo início, sem converter o exemplo S16 em regra global. | Exibir configuração efetiva antes da mixagem. Falhar se faltar campo obrigatório. Conferir o envelope da exceção e a amostra de voz aprovada. |
| R25 | Grave | F2 25 e 370–386. K 38–54. Lote 4–16 | O pacote não reproduz o processo inteiro em instalação limpa. | M · A importação de movimento falha. Não vieram movimento.py, montagem.py, drive.py, conferir_padrao.py, roteiro_medir.py nem desempenho_youtube.py. O lote fixa um caminho absoluto. | Inventariar versões e requisitos e fornecer verificação de dependências. Não concluir que os arquivos inexistem no computador de origem. | Executar a partir de outra pasta em instalação limpa e registrar falhas por módulo antes de medir. |
| R26 | Grave | K C-E7–E9 e C-F3–F12. F6 5–15 | A ficha mistura imagem aparente com parâmetros físicos irrecuperáveis. | O · Um recorte semelhante pode ser obtido com câmera em outra distância, outra lente ou reenquadramento digital. Uma vista não recupera partes ocultas do esqueleto. | Guardar três camadas de informação. Vista observada, hipótese com erro e valor confirmado no projeto. | Duas cenas com o mesmo enquadramento e lentes diferentes não podem receber milímetros exatos por inspeção visual. |
| R27 | Grave | F6 5–15. A 7–14. T 21–24. K C-E4 e C-B3 | Uma única imagem do meio de cada plano pode omitir um evento breve. | M · F6 gerou quatro imagens para quatro planos, sem usar a fala solicitada. Força 240 × 426. Oito vídeos do Drive têm 1080 × 1440. As proporções são deformadas. | Preservar aspecto com margens. Usar folhas para triagem e a sequência completa para ação, olhar, abertura e continuidade. | Um evento de dois quadros fora do meio deve ser encontrado no trecho. Um círculo deve permanecer circular nas duas proporções. |
| R28 | Grave | K 395–424. Índice 22–34. C 55–64. V 13–26 | A ordem de carregamento permite contaminar o padrão atual com testes antigos. | O · Valores históricos de corpo, montagem e ritmo convivem com Cenas Leves e Nesta Cidade em teste. O catálogo aponta decisões e cópia de volta externa ao ZIP. | Versão aprovada de cada projeto, estados em teste, guardado e histórico explícitos. Recusar restauração que não identifica todos os arquivos. | Reabrir sem conversa anterior e verificar camisa, cabelo, contorno, som e formato. Kromo Lore e Mundo Grande ficam intactos. |
| R29 | Grave | T 36–42 e 125–126. D 37–48. H 22–35. A 19–29 | Traços de canal podem virar regra de gênero. | M · Terror central tem 7 de 14 do Baseplate. Sem ele a mediana cai de 29,6 a 17,0. Ryex pesa 5 dos 7 centrais em D. A comédia central é inteiramente em inglês. | Guardar resultados do grupo amplo, núcleo, por criador e sem o criador dominante. Tratar os três cômicos como exploração. | Toda recomendação numérica deve apontar o recorte. Se a faixa mudar ao tirar um canal, rotular a dependência. |
| R30 | Grave | Métricas 17–24. T 62. A e Grupos | Uma divisão por piso artificial gera razões gigantes. | M · Em vRGWzsL6BPE a mediana inicial é 0,1135 e a restante é 0. Em Ilf-ug-SFX0 são 0,03 e 0. O piso 0,0001 gera 1.135× e 300×. | Mostrar as duas medianas, a diferença e a cobertura. Sem base positiva estável, omitir a razão. | Os dois casos devem resultar em razão indisponível. Não usar o máximo como meta de dinamismo. |
| R31 | Grave | K P15 e C-J. Índice 45–53. Pedido, abertura | Um plano de validação pode depender de recursos indisponíveis para o episódio. | O · Público pretendido de 8 a 16 anos exige avaliação específica. Há limitações em conteúdo para crianças e no teste nativo de capas em Shorts [2–4]. | Registrar a classificação aplicável, superfície e recursos disponíveis antes de escolher o teste. Priorizar compreensão e métricas que existam. | Simular comentários indisponíveis e capa sem teste nativo. A ficha deve aceitar ausência e manter validação alternativa. |
| R32 | Moderado | K 6–16, 38–54 e 395–424. Bíblia 47–65, 648–740 | A promessa de cobertura completa está acima do que se consegue rastrear. | M · O perfil tem 19 linhas, contra 14 declaradas. A última coluna não cita I-03, I-28 e I-30. Há 30 fundamentos visuais e 20 sonoros. Presença de código não garante cobertura substantiva. | Manter 2.4 intacta. Em tabela externa ligar cada referência ao campo, dono e teste. Incluir mudança de estado e retorno após avaliação. | Validar os 19 campos, 40 invariantes, 15 controles, 11 itens da ficha, 30 fundamentos visuais, 20 sonoros e 18 efeitos. |
| R33 | Moderado | K V-B9, C-A7, P1–P16 e lista SF | Há linhas sem instrução suficiente para a próxima pessoa. | M · Nas 189 linhas V/C/S, 14 medidas, 2 métodos e 2 estados têm traço. No total há 19 destinos em branco. Os 16 P usam outro esquema. V-K3 e C-F1 pedem automatização, embora já admitam leitura assistida. | Separar método atual, automação desejada e fonte de guarda. Usar a lista revisada como proposta de preenchimento. | Todo ID deve ter destino, forma de verificação e estado, incluindo os não aplicáveis. |
| R34 | Moderado | K V-B7, V-E7, V-F2 e V-G7. F1 89–114 | A média da imagem é atribuída a materiais ou pele específicos. | O · Não há máscara de pele, céu ou rosto na saída. A faixa de cima pode ser teto. Contraste e exposição física não são devolvidos diretamente. | Salvar recorte ou máscara, espaço de cor, contexto e transformação. Separar cor do material e aparência iluminada. | Trocar apenas a cor do fundo. A medida da pele no recorte deve permanecer estável. |
| R35 | Moderado | F1 100–114. F3 42–59. K V-H3 e V-H4 | Brilho e matiz são confundidos com propriedades incompatíveis. | M · Dois tons vermelhos nas pontas da escala HSV, 1 e 179, resultaram em 180° por mediana linear. F3 usa o máximo dos canais, F1 usa cinza ponderado. | Separar V de HSV e luma aproximada. Usar estatística circular e omitir matiz sem cor suficiente. | Vermelhos vizinhos continuam vermelhos. Cinza neutro não recebe matiz dominante nem temperatura estimada. |
| R36 | Moderado | V 53–55. BP 33 e 88. T 292–296 | A faixa de cor do Baseplate foi abreviada até a mediana. | M · Nos sete arquivos, saturação mediana 0,499 e intervalo 0,437–0,693. A identidade traz 0,44–0,50. Para S18, BP escreve 0,29 e V 0,30. | Distinguir faixa observada de alvo criativo 0,45–0,65. Registrar nível de agregação, precisão e fonte da medição de S18. | A tabela publicada deve recuperar 0,44–0,69 com duas casas. Uma exceção de arte não vira defeito automático. |
| R37 | Moderado | F1 133–148. F2 248–268. Resumo 19–41. Métricas 21–27 | As noções de impulso, câmera parada e percurso não coincidem. | O · Oito intervalos representam 0,133 s a 60 fps e 0,333 s a 24 fps. F2 usa 0,2 s. O resumo exclui planos menores que 0,5 s em certas medidas e o grupo usa todos. Ida e volta pode zerar saldo. | Padronizar tempo, limiar, denominador e movimento líquido ou percorrido. Preservar versões históricas identificadas. | A mesma animação em três taxas deve produzir duração equivalente de impulso. Ida e volta deve registrar percurso. |
| R38 | Moderado | T 54–62, 77, 84–88, 192–211, 256 e 430–433 | Grupos, contagens e janelas têm definições instáveis. | O+M · O título diz três grupos e há quatro linhas. CS1nd7khqJc dá 3,1/min frente a 3,5. Treze de 16 deixam três exceções, apenas duas nomeadas. Virada final vai até 92,5% e segunda até 98%. | Distinguir núcleo e extremo, virada principal e última. Separar prazo em segundos de percentual. Tratar 17–26 como ensaio de custo. | Gerar faixas e lista de exceções a partir dos IDs. Em 150 s, dez segundos e 10% devem virar limites distintos. |
| R39 | Moderado | D 10–14, 198–207, 256–272. A 11–15 | Contas narradas não fecham com as tabelas e a cobertura declarada. | M · Em D, 5 + 2 × 3 = 11 folhas, não 13. Em A, 2 × 8 + 1 = 17, não 19, se a unidade é canal. Em D, o terço central é o menos luminoso em 5/7. AAl e KeU terminam mais escuros. | Listar folha por ID. Em A, 19 faz sentido com duas por vídeo e uma extra. Em D registrar se escuro é luma ou área abaixo do limite. | Gerar total pela lista de folhas e identificar o terço mínimo por regra explícita. A retomada em 5/7 é compatível. |
| R40 | Moderado | D 22–31, 159, 198–207 e 245. E 109 | Faltam consistência da fala, contagem de pedidos e definição de pan. | O+M · Dois buracos de Rva somam 76 s. Pedidos no Ryex são 5/7 ou 6/7. As dez células de pan dão 5,05. O cálculo vetorial sobre todos os planos reproduz 8,739 no JSON. | Excluir só a medida afetada pela lacuna, publicar número válido por coluna, enumerar pedidos e rotular eixo ou módulo de pan. | Reconstruir pedidos com instante. A coluna de pan usa a mesma fórmula nos dez vídeos e na mediana. |
| R41 | Moderado | H 48–69. Métricas 18–28 | Métricas de comédia misturam granularidades e versões. | M · As taxas silábicas impressas dão 7,0, frente a 6,7 no texto e 6,733 no JSON. O mínimo impresso é 4,7 e no JSON 4,353. Movimento das seis células dá 0,052. Por quadro reproduzi 0,075. | Gerar tabela e JSON da mesma fonte. Separar quadro, plano e vídeo. Pausa na dança altera ocupação sem necessariamente mudar a articulação. | Recalcular com valores completos, arredondar no fim e publicar os seis individuais usados. |
| R42 | Moderado | A 7–10, 19–29 e 252. E 12–17. C 96–105 | A etiqueta Roblox não esgota a variedade de meios e o apelido do canal muda. | O+M · A cita CusterkMC como Minecraft e quadros do trem mostram estética de blocos compatível. E exclui especificamente Blue Mokey. O nome de pasta é ItsGuestCap, também abreviado como ItsGuest. | Guardar plataforma, estilo visual e mecanismo como campos diferentes. Vincular alias ao ID. Usar o trem como referência narrativa separada. | Calcular aventura sem o trem e sem Jake separadamente. Não importar a aparência do trem para o modelo do Kromo. |
| R43 | Moderado | Ficha 23–43. T 433–436. K C-C7 | “Pelo menos 20 a 30” mistura mínimo, faixa e meta. Dez pode ser total ou acréscimo. | O · P31 tem um ator e três ciclos. P34 lista 1, 2, 10 e 25 a 30. A referência a um número isolado não resolve objetos ocultos ou extras. | Registrar contagem prevista, visível, presente e progressão por etapa. Usar o intervalo de P34 nesse plano até nova decisão. | Cenário com dez cadastrados e oito discerníveis reprova se a fala exigir dez visíveis. |
| R44 | Moderado | K S-B3, S-E2 e S-E5. F4 59–71. Mix 210–213 | Ganho configurado, margem entre camadas, dinâmica e loudness são grandezas diferentes. | M · O valor de volume final indicado pelo programa pode divergir da saída. Outro ensaio informou −13,1 LUFS e mediu −14,0 após codificação. A soma em mono pode cancelar canais opostos. | Medir por canal e no conjunto, declarar LUFS, LU, dBTP e diferença pareada em dB. Guardar a escuta em mono à parte. | Inverter a fase em um canal de teste. A ficha deve alertar para cancelamento sem classificar o estéreo inteiro como silencioso. |
| R45 | Moderado | K 395–414. Bíblia 742–764 e 953–992. Índice 17–34 | Ler o catálogo não basta para reproduzir um episódio. | O · Não há no pacote um conjunto fechado de versões, ativos aprovados, decisões e testes de volta. As bíblias dos quatro formatos são futuras por decisão do dono. | Manifesto por versão com origem, responsável e teste de restauração. Manter os projetos futuros em estado de proposta. | Simular troca de sessão com um arquivo alterado. A sessão deve localizar a diferença antes de produzir. |
| R46 | Leve | K 280, 38–54. Bíblia 742–763 | A unidade da duração e o prefixo V podem induzir erro de interpretação. | O · A fórmula abreviada depende de a duração estar em minutos. Os controles V-01 a V-15 da Bíblia também incluem áudio e narrativa. | Escrever 60 × fronteiras ÷ segundos. Referenciar os controles como Bíblia C4/V-xx e o catálogo por seu ID próprio. | Em 120 s, seis cortes devem dar 3/min. Um controle de áudio não entra na estética só por começar com V. |

### Situação da revisão recebida

**O + M ·** Comparei os achados A01 a A16 de `docs/recebidos/revisao-metodos-2026-12-25/02-Revisao-completa.md` com a versão substituta. Considerando as três frentes técnicas no pacote, A01 e A02 foram parcialmente resolvidas e a conta de A04 foi corrigida. Verifiquei à parte o controle de montagem do Lore, alterado em A11.

| Item anterior | Situação nesta versão | O que foi possível confirmar |
|---|---|---|
| A01 · áudio | Parcial | Preservou arquivos alheios e recusou entrada muda. Restam resultados antigos e contrato de saída incompleto, R13. |
| A02 · lote | Parcial | O resumo aceita colunas distintas e recusa pasta vazia. A cadeia ainda anuncia fim com itens omitidos, R14. |
| A04 · taxa | Conta corrigida | Em dois segundos com zero e uma troca, as rotinas de resumo testadas deram 0 e 30/min. A escolha de fronteiras e a janela de abertura continuam em R01 e R02. |
| A11 · Lore | Contradição corrigida no controle ativo | `cerebro/biblia/kromo-lore.md`, 31, 72 e 252, permite várias frases por plano. Com uma frase por plano, 75 frases em 157 s dariam 28,28 cortes/min e 84 em 141 s dariam 35,32. A regra arquivada excedia 15–25. |
| A03, A05 e A06 | Risco mantido | Tempo de fonte variável, rastreio, representação de cor e índice de branco, R15–R17 e R35. |
| A07 e A08 | Falhas reproduzidas em controles | Diferença de níveis sem simultaneidade e janelas de tom, R20 e R21. |
| A09 e A10 | Parcial | A ficha física melhora a especificação. Persistem falhas de integração e cobertura temporal, R03, R18, R19, R27 e R43. |
| A12 a A14 | Pendentes | Atribuição de desempenho, indisponibilidade de recursos e convivência de fases antigas, R10, R11, R28 e R31. |
| A15 e A16 | Sem reteste | O pacote atual não contém F9 e F11. Manter incógnita a situação dos dois. |

## Catálogo revisado

**O ·** Conferi 70 itens visuais, 94 de conteúdo, 25 de som e 16 de produção. **P ·** Conservar os 205 IDs originais para manter o histórico. O destino abaixo é o recomendado. O prefixo antigo permanece como chave. Com **28 inclusões** ficam **233 registros**. A versão CSV 02 conserva, lado a lado, campos originais e propostos.

| Ação | Registros | Como aplicar |
|---|---:|---|
| Manter | 79 | Conservar o conceito e explicitar o teste de leitura. O estado de automação ainda pode mudar. |
| Revisar | 92 | Ajustar definição, evidência, unidade ou ferramenta. |
| Separar | 21 | Dividir grandezas ou usos no mesmo cadastro e manter um endereço principal. |
| Mover | 13 | Transferir o destino principal preservando a chave antiga. |
| Novo | 28 | Acrescentar 5 visuais, 10 de conteúdo, 6 sonoros e 7 de produção. |

**O que sai das identidades.** V-L1 a V-L4 e C-A7 passam a produção. C-I1 a C-I3 e C-I5 passam a publicação. C-J1 a C-J4 passam a resultados. C-I4 fica em conteúdo porque verifica a promessa dentro do próprio vídeo. Abandonar as equivalências entre branco e área de legenda, resíduo e atuação, pico e efeito sonoro, deslocamento aparente e parâmetros físicos do projeto. Uma rotina que chama uma ferramenta não é prova de que o item foi medido.

**Como ler a seta.** O estado recebido aparece à esquerda e o proposto à direita. A significa automático para a grandeza explicitada. S exige intervenção humana apoiada por dados ou imagens. M é avaliação manual ou registro de produção. SF indica falta de extrator validado para o dado pedido. Traço indica campo ausente ou item novo. A coluna de origem traz a ferramenta citada no pacote. A última coluna traz o método que recomendo, inclusive quando pede outra ferramenta.

**Dos 44 itens cujo estado começa em A** (42 A, um A+M e um A frágil), 6 ficam automáticos, 33 assistidos e 5 manuais. Os seis automáticos são V-H2, V-H3, V-L1, V-L2, S-E2 e S-E5. Para os dois últimos, proponho usar F14 com ebur128 na entrega decodificada. Ao todo a proposta tem 6 A, 135 S, 86 M e 6 SF. A letra A descreve a obtenção de um número e não concede aprovação estética.

**O que já estava contemplado.** Silhueta V-B2, figurino V-B5, luz por momento V-G6 e grão V-I4 precisam de critérios e exemplos. Para evitar registros duplicados, os acréscimos tratam da continuidade, atenção, reação, ritmo da piada, variações de arte e som, versões e verificação independente.

### Visual · 71

| ID e item | Ação e método | Origem e ferramenta citada | Proposta e conferência |
| --- | --- | --- | --- |
| V-A1 · Linguagem da imagem | Revisar · M → S | K 63 · F6+F12 | Definir traço, volume e acabamento em três distâncias. Comparar com as vistas aprovadas e um contraexemplo. |
| V-A2 · Grau de realismo e física aparente | Separar · M → S | K 64 · F6+F12 | Separar aparência de peso do movimento C-E5. Julgar deformação aparente e estilização por exemplos de objeto, corpo e ambiente. |
| V-A3 · Nível de detalhe | Revisar · M → S | K 65 · F6+F12 | Contar detalhes distinguíveis por região à mesma escala no celular. Separar desenho de artefato do codec. |
| V-A4 · Assinatura visual do canal | Revisar · M → S | K 66 · F6 | Registrar marcas exclusivas e proibidas. Embaralhar imagens com e sem elas e conferir reconhecimento por dois leitores. |
| V-A5 · Consistência visual entre planos e vídeos | Manter · S → S | K 67 · F6 em vários vídeos + F1 (cor por plano) | Alinhar pose, escala e luz. Registrar desvio por atributo entre dois planos e dois episódios, com a versão da referência. |
| V-B1 · Corpo e proporção | Manter · S → S | K 72 · F6 + medida em pixels | Medir altura em cabeças e largura dos ombros em vista frontal neutra. Em perspectiva forte, marcar só estimativa. |
| V-B2 · Silhueta | Manter · S → S | K 73 · F6 (silhueta em preto) | Conferir silhueta preenchida sem cor em frente, lado e três quartos. Identificar o personagem sem roupa pintada. |
| V-B3 · Contorno | Revisar · M → S | K 74 · F6 + recorte | Medir a espessura em pixels e em fração da cabeça. Testar Kromo, Ana e fundo claro e escuro. |
| V-B4 · Material do corpo | Revisar · M → S | K 75 · F6 + recorte | Comparar recorte de pele e roupa sob a mesma luz. Confirmar material exato apenas no projeto. |
| V-B5 · Figurino | Revisar · M → S | K 76 · F6 | Guardar peças, cores, costuras e variantes por episódio. Conferir frente, costas e estado após ação. |
| V-B6 · Cabelo | Revisar · M → S | K 77 · F6 | Registrar massa, divisão de cores e sentido do topete. Conferir em rotação e no contraluz. |
| V-B7 · Pele | Manter · S → S | K 78 · F1 (cor no recorte) + F6 | Marcar a pele em região neutra e registrar luz e dispersão. A média global de F1 mistura pele, roupa e fundo. |
| V-B8 · Acessórios e objetos pessoais | Revisar · M → S | K 79 · F6 | Atribuir ID, lado, tamanho e ponto de fixação a cada acessório. Checar espelhamento em contraplano. |
| V-B9 · Ficha por personagem fixo | Revisar · — → M | K 80 | Exigir ficha com ID, versão, proporção, expressões, cores, variantes, restrições e vistas aprovadas. Recusar ficha órfã. |
| V-B10 · Figurantes e multidão | Separar · M → S | K 81 · F6 | Catalogar variações de figurino e silhueta. Contar clones próximos no plano aberto. Ação coletiva fica em C. |
| V-C1 · Olhos | Revisar · M → S | K 86 · F6 + recorte do rosto | Medir forma, posição, escala e brilho por emoção na face retificada. Testar reconhecimento em tamanho final. |
| V-C2 · Boca | Revisar · M → S | K 87 · F6 + recorte | Inventariar bocas por forma e emoção. Incluir o V vermelho com dentinho como caso de reprovação. |
| V-C3 · Sobrancelhas | Revisar · M → S | K 88 · F6 + recorte | Medir inclinação e distância ao olho em pose frontal. Validar inversões de medo e raiva. |
| V-C4 · Sinais extras | Revisar · M → S | K 89 · F6 | Registrar cor, forma e ancoragem de lágrimas e sinais. Comparar as duas laterais sem confundir movimento. |
| V-C5 · Biblioteca de expressões | Manter · M → M | K 90 · F6 + modelagem | Uma entrada por expressão, com ID, miniatura, intensidade e aprovação. Pedido de 16 expressões não libera as 16. |
| V-C6 · Rosto 2D (decalque) ou 3D | Revisar · M → S | K 91 · F6 | Verificar relevo e paralaxe em giro. Registrar técnica como desconhecida se faltar o modelo ou evidência conclusiva. |
| V-D1 · Desenho da criatura | Revisar · M → S | K 96 · F6 | Isolar traço reconhecível de longe e de perto. Testar silhueta e detalhe sem importar design da referência. |
| V-D2 · Escala | Manter · S → S | K 97 · F6 + medida | Comparar altura com personagem no mesmo piso e profundidade. Registrar intervalo se houver perspectiva. |
| V-D3 · Nível de feiura ou assustador | Separar · M → M | K 98 · F6+F12 | Trocar feiura por marcadores visíveis de ameaça e repulsa. Usar âncoras aprovadas por público e separar reação em C-A6. |
| V-D4 · Acabamento em relação aos bonecos | Revisar · M → S | K 99 · F6 | Comparar textura, relevo e contraste com personagem à mesma distância. Checar se o destaque distrai da ação. |
| V-E1 · Tipo de lugar e época | Revisar · M → S | K 104 · F6 | Identificar evidências visíveis de época e lugar. Marcar incerto se os sinais forem mistos. |
| V-E2 · Escala e geografia do mundo | Revisar · M → S | K 105 · F6+F12 | Mapear entradas, distâncias relativas e marcos fixos em planta. Conferir contra duas vistas. Trajeto fica em C-F13. |
| V-E3 · Densidade de objetos | Revisar · M → S | K 106 · F6 | Contar objetos reconhecíveis por terço de tela em aberturas equivalentes. Separar repetição decorativa e pistas. |
| V-E4 · Objetos-chave (props) | Revisar · M → S | K 107 · F6 | Registrar ID, escala e variantes de cada objeto de história. Conferir legibilidade antes e depois do uso. |
| V-E5 · Placas e texto no cenário | Revisar · M → S | K 108 · F6 | Guardar desenho, material e contraste da placa. Conferir leitura no celular. C-H2 justifica e temporiza o texto. |
| V-E6 · Inventário do cenário | Revisar · SF → M | K 109 · SF (mapa de profundidade) | Inventariar ativos por zona e versão da cena. Usar planta e vistas, sem esperar mapa automático de profundidade. |
| V-E7 · Céu e fundo | Manter · S → S | K 110 · F1 (luma_cima, RGB de cima) + F6 | Recortar céu e fundo com máscara visível. Testar plano interno sem céu, onde a faixa de cima não serve. |
| V-F1 · Tipo de material | Revisar · M → S | K 115 · F6 + recorte | Classificar material aparente por recortes em duas luzes. Confirmar nó e arquivo no Blender quando disponíveis. |
| V-F2 · Cor na luz e na sombra | Manter · S → S | K 116 · recorte + F1 | Medir pares de regiões do mesmo material em luz e sombra na mesma transformação de cor. Guardar ambas. |
| V-F3 · Brilho | Revisar · M → S | K 117 · recorte | Medir destaque, área e dureza do reflexo. Não deduzir rugosidade física de um único reflexo. |
| V-F4 · Relevo, textura, translucidez | Revisar · M → S | K 118 · recorte | Distinguir relevo, textura e passagem de luz com close e luz rasante. Confirmar a implementação no projeto. |
| V-F5 · Borda nítida ou difusa | Manter · S → S | K 119 · recorte + F1 (nitidez) | Medir largura da transição de borda em pixels em foco. Repetir em movimento para excluir borrão. |
| V-F6 · Fonte dos materiais | Separar · M → M | K 120 · registro | Registrar origem e versão do material. Transferir licença para P14 e verificar vínculo em todo ativo usado. |
| V-G1 · Luz principal | Revisar · M → S | K 125 · F6+F12 (leitura das sombras) | Estimar lado e altura por sombra e reflexo. No projeto, conferir posição real e manter vista de teste. |
| V-G2 · Preenchimento e recorte | Revisar · M → S | K 126 · F6+F12 | Comparar lados do rosto e borda com o fundo. Distinguir preenchimento de recorte com luz isolada no projeto. |
| V-G3 · Sombra | Manter · S → S | K 127 · F6 + F1 (escuro) | Marcar direção, contato e largura da penumbra. Fração de pixels escuros sozinha não identifica sombra. |
| V-G4 · Contraste e exposição | Revisar · A → S | K 128 · F1 | F1 entrega luminância aproximada e extremos. Comparar percentis na face e no fundo, sem inferir abertura ou exposição da câmera. |
| V-G5 · Luz prática | Revisar · M → S | K 129 · F6 | Ligar fontes visíveis à luz aparente. Conferir um exemplo aceso e outro apagado pela influência local. |
| V-G6 · Luz por momento ⚑ | Separar · S → S | K 130 · F6 + F1 por trecho | Guardar a aparência de cada estado de luz. C-K4 marca o momento e o motivo da mudança. |
| V-G7 · Rosto iluminado | Manter · S → S | K 131 · F6 + F1 (brilho no recorte) | Delimitar rosto e olhos. Comparar com fundo e checar leitura da emoção em tela pequena. |
| V-H1 · Paleta | Revisar · A → S | K 136 · F3 | Extrair paleta por plano identificado e por região. Validar todos os quatro planos alternados do teste de cor. |
| V-H2 · Saturação | Manter · A → A | K 137 · F1 | Calcular mediana temporal da média espacial de S em HSV na mesma escala de análise. Comparar com quadro de cor conhecida. |
| V-H3 · Brilho médio | Manter · A → A | K 138 · F1 | Nomear a saída como mediana temporal do cinza médio normalizado. Validar em rampa e não misturar com V do HSV. |
| V-H4 · Matiz dominante e temperatura | Revisar · A → S | K 139 · F1 (matiz, RGB) | Usar média circular de matiz com saturação suficiente e concentração. Dois vermelhos devem permanecer vermelhos. Temperatura é leitura separada. |
| V-H5 · Trajetória de cor ⚑ | Separar · A → S | K 140 · F1 por trecho (o desenho da paleta é visual ·  quando muda é conteúdo) | Guardar amostras por estado emocional e comparar regiões equivalentes. Tempo e causa ficam em C-K4. |
| V-H6 · Cor por personagem | Revisar · M → S | K 141 · F6 | Fixar paleta de cada personagem em luz neutra e tolerar variação motivada. Testar a mesma roupa ao sol e à sombra. |
| V-H7 · Separação figura e fundo | Manter · S → S | K 142 · F1 + recorte | Comparar máscara do personagem à borda externa de fundo em cor e luma. Verificar a silhueta reduzida. |
| V-I1 · Névoa e neblina | Manter · S → S | K 147 · F6 + F1 (saturação baixa, contraste) | Registrar queda de contraste por profundidade em marcos repetidos. Distinguir névoa de cena apenas cinza. |
| V-I2 · Partículas | Revisar · M → S | K 148 · F6 | Anotar tipo, densidade aparente e tamanho relativo. Movimento e colisões ficam com a ação. |
| V-I3 · Vinheta | Revisar · A → S | K 149 · F1 (vinheta) | Usar razão canto e centro como indício. Comparar com cantos naturalmente escuros e uma superfície uniforme. |
| V-I4 · Grão e ruído | Manter · SF → SF | K 150 · SF | Comparar regiões planas e estáveis em quadros adjacentes e no master. Separar grão intencional de compressão. |
| V-I5 · Brilho e bloom | Manter · S → S | K 151 · F6 + F1 (estourado) | Medir halo ao redor de luz forte. Um branco recortado sem halo deve ficar negativo. |
| V-I6 · Aparência do desfoque | Separar · S → S | K 152 · F6 + F1 (nitidez) | Descrever forma e raio do borrão em bordas paradas e móveis. C-F6 registra mudança de foco e alvo. |
| V-I7 · Nitidez geral | Revisar · A → S | K 153 · F1 (nitidez) | Guardar índice de Laplaciano com escala e região. Comparar o mesmo detalhe antes e depois de desfoque conhecido. |
| V-J1 · Curva e tratamento de cor | Manter · S → S | K 158 · F1 (histograma) + F12 | Usar cartela antes e depois para identificar curva. F1 não exporta o histograma completo nem recupera a transformação original. |
| V-J2 · Uniformidade entre planos | Revisar · A → S | K 159 · F1 por plano | Comparar planos com o mesmo objeto e iluminação. Registrar desvio e separar a mudança intencional. |
| V-J3 · Efeitos visuais | Revisar · M → S | K 160 · F6 | Catalogar aparência e composição dos efeitos por camada. Conferir transparência e bordas no master. |
| V-K1 · Fonte da legenda | Revisar · M → S | K 165 · F6 | Comparar letras distintivas e peso com a fonte licenciada. Sem ela, registrar semelhança em vez de nome exato. |
| V-K2 · Cor, contorno, destaque | Revisar · M → S | K 166 · F6 | Amostrar preenchimento, contorno, sombra e destaque em vários fundos. Incluir legenda amarela e branca. |
| V-K3 · Posição e tamanho | Separar · S → S | K 167 · F6 + medida | Medir caixas em fração da largura e altura, inclusive deslocamentos. Testar fundo branco sem texto e duas cores de letra. |
| V-K4 · Outros grafismos | Revisar · M → S | K 168 · F6 | Inventariar estilo dos gráficos por função e escala. Validar consistência com gráficos ativos e tela limpa. |
| V-M1 · Gestão de cor | Novo · — → S | Proposta | Guardar perfil de entrada, transformação de visualização, saída e tela de referência. Comparar cartela no master e na versão de telefone. |
| V-M2 · Estados de arte | Novo · — → M | Proposta | Registrar variantes de desgaste, sujeira, dano e umidade por ativo. Comparar a variante aprovada com C-K5. |
| V-M3 · Aparência óptica | Novo · — → S | Proposta | Registrar distorção, bokeh, reflexos e aberração visíveis. Comparar perto e longe, sem inferir marca de lente. |
| V-M4 · Composição de camadas | Novo · — → S | Proposta | Verificar borda, matte, sombra de contato e reflexo de cada elemento contra dois fundos. Reprovar halo involuntário. |
| V-M5 · Roteiro de cor | Novo · — → M | Proposta | Vincular emoção a uma referência de cor, contraste e luz por sequência. Distinguir continuidade de mudança deliberada. |

### Conteúdo · 95

| ID e item | Ação e método | Origem e ferramenta citada | Proposta e conferência |
| --- | --- | --- | --- |
| C-A1 · Premissa (logline) | Manter · M → M | K 185 · F5+F12 | Reduzir a história a protagonista, objetivo, obstáculo e consequência. Conferir com ação e desfecho. |
| C-A2 · Pergunta dramática | Manter · M → M | K 186 · F12 | Registrar pergunta verificável e onde é respondida ou adiada. Dois leitores precisam apontar a mesma resolução. |
| C-A3 · Regras do mundo | Manter · M → M | K 187 · F5+F12 | Para cada regra, marcar custo, exceção, prova e violação. Comparar o início com a solução final. |
| C-A4 · Tema | Manter · M → M | K 188 · F12 | Ancorar tema numa escolha com consequência. Separar interpretação do que foi dito. |
| C-A5 · Gênero, subgênero e tom | Manter · M → M | K 189 · F12 + Bíblia C5 | Escolher um mecanismo principal e registrar tom e gêneros secundários. Aplicar o teste de retirada do mecanismo. |
| C-A6 · Limites de intensidade | Manter · M → M | K 190 · F12 | Definir teto de intensidade com exemplo limítrofe e reprovado. Registrar tempo e duração de cada susto. |
| C-A8 · Ponto de vista e narrador | Manter · M → M | K 192 · F5+F12 | Separar quem narra, quem percebe e quem sabe. Registrar mudanças e contradições entre som e imagem. |
| C-A9 · Objetivo emocional | Manter · M → M | K 193 · F12 | Definir emoção inicial e final por cena e a pista que deve provocar a mudança. Validar em teste sem indução. |
| C-A10 · Classificação e sensibilidades | Manter · M → M | K 194 · F12 | Vincular sensibilidades e riscos ao perfil. A decisão de distribuição vai para P15. |
| C-B1 · Molde em passos | Separar · S → S | K 199 · F5 (tempo das palavras) + F12 em vários vídeos | Marcar início e fim de cada passo por imagem, fala ou som. Exigir ligação causal e mudança de estado. |
| C-B2 · Gancho falado | Manter · S → S | K 200 · F5 + contagem (F7) | Transcrever frase inicial e marcar ideia, promessa e instante audível. Comparar com a primeira prova visual. |
| C-B3 · Abertura nos 2 primeiros segundos | Manter · S → S | K 201 · F6 (frames de 0,5 e 2 s) + F7 | Inspecionar todos os quadros até antes de 2 s. Anotar evento, rosto e interseção, incluindo duração. |
| C-B4 · A vez do herói | Manter · S → S | K 202 · F5 | Marcar o instante em que a regra atinge o herói. Registrar segundos e percentual em colunas diferentes. |
| C-B5 · Caso anterior | Revisar · S → M | K 203 · F5+F12 | Identificar precedente, vítima, consequência e uso posterior. Aceitar ausente quando não há exemplo anterior. |
| C-B6 · Exposição | Manter · M → M | K 204 · F5+F6 | Distinguir informação mostrada, falada e repetida. Checar o que o espectador pode deduzir naquele momento. |
| C-B7 · Escalada | Revisar · S → M | K 205 · F5+F12 | Contar mudanças de risco ou custo por minuto. Repetição sem consequência não soma degrau. |
| C-B8 · Pistas (preparação e recompensa) | Revisar · S → M | K 206 · F5+F12 | Ligar cada pista ao pagamento por ID. Checar se era legível antes da revelação. |
| C-B9 · Ponto mais baixo | Manter · M → M | K 207 · F5+F12 | Nomear perda concreta e motivo de aparente derrota. Permitir empate ou ausência. |
| C-B10 · Virada | Revisar · S → M | K 208 · F5+F12 | Descrever crença anterior e posterior. Registrar cada virada, separando primeira, principal e última. |
| C-B11 · Clímax | Revisar · S → M | K 209 · F12 + F1 (cortes, movimento) + F4 (volume) | Marcar escolha ou confronto decisivo pelo efeito no conflito. Pico de cortes sozinho não localiza clímax. |
| C-B12 · Final | Manter · M → M | K 210 · F5+F12 | Identificar resolução, gancho e retorno à promessa. Testar se uma pessoa reconta o resultado. |
| C-B13 · Última frase | Revisar · A+M → S | K 211 · F5 | Conferir última unidade ouvida, último quadro e sentido de fechamento. Exigir conferência do fim da transcrição. |
| C-B14 · Pedido de inscrição | Revisar · A → S | K 212 · F5 | Marcar pedido explícito, ação na tela e convite implícito em campos distintos. Contar uma vez por vídeo para incidência. |
| C-B15 · Alternância de intensidade | Manter · S → S | K 213 · F1 + F4 (curva) + F12 | Traçar intensidade em enumeração independente. Cruzar com movimento e som sem tratar pico físico como emoção. |
| C-B16 · Densidade de informação | Manter · M → M | K 214 · F5+F12 | Contar fatos novos indispensáveis por 10 s e por cena. Descontar reformulação e repetição audiovisual. |
| C-B17 · Complexidade narrativa | Manter · M → M | K 215 · F12 | Contar objetivos, linhas narrativas e regras simultâneas. Testar se leitores identificam a principal. |
| C-B18 · Clareza x ambiguidade | Manter · M → M | K 216 · F12 | Registrar leituras alternativas e pistas. Comparar com a ambiguidade pretendida após teste de compreensão. |
| C-B19 · Duração e ponto de corte | Separar · A → S | K 217 · F14 + F5 | F14 mede duração de vídeo e áudio. Marcar fim dramático, última palavra e cauda separadamente. |
| C-B20 · Série ou história solta | Manter · M → M | K 218 · F12 | Registrar continuidade, pendência e situação de entrada do próximo episódio. Checar conflito com o anterior. |
| C-C1 · Elenco e papéis | Revisar · M → S | K 223 · F5+F6 | Mapear personagens por ID, função, entrada e saída. Incluir os que nunca falam. |
| C-C2 · Desejo e obstáculo | Manter · M → M | K 224 · F12 | Exigir ação que revele desejo e força que impeça sua realização. Registrar explícito ou inferido. |
| C-C3 · Escolhas ativas | Manter · M → M | K 225 · F12 | Contar decisões com alternativa real e consequência. Separar reação involuntária de iniciativa. |
| C-C4 · Arco | Manter · M → M | K 226 · F12 | Comparar crença, poder ou relação antes e depois. Admitir arco estável quando justificado. |
| C-C5 · Especificidade | Manter · M → M | K 227 · F5+F12 | Identificar gesto ou escolha distintiva. Testar se trocar o protagonista muda o resultado da cena. |
| C-C6 · Âncora de afeto | Revisar · S → M | K 228 · F5 | Marcar o ato concreto que cria vínculo afetivo e sua consequência. Não depender do nome na fala. |
| C-C7 · Quantidade em cena ⚑ | Manter · S → S | K 229 · F10 + contagem | Registrar por quadro pessoas visíveis, presentes, ocluídas e previstas. Distinguir total acumulado de entradas. |
| C-C8 · Relações | Manter · M → M | K 230 · F12 | Guardar relação inicial e mudanças por dupla. Conferir motivação em diálogo, olhar ou ação. |
| C-D1 · Narração ou diálogo | Manter · S → S | K 235 · F4+F5 | Classificar falante e função por intervalo. Separar voz em cena, narração externa e falas simultâneas. |
| C-D2 · Vocabulário e frases | Revisar · A → S | K 236 · F5 + contagem | Segmentar frases após revisão humana. Medir extensão, termos raros e complexidade por idioma. |
| C-D3 · Humor | Manter · M → M | K 237 · F5+F12 | Marcar preparação, pausa, quebra e reação em segundos. Distinguir humor físico, verbal e de montagem. |
| C-D4 · Repetição e bordão | Revisar · A → S | K 238 · F5 + contagem | Contar repetições literais após normalização e validar variantes com sentido de bordão. |
| C-D5 · Subtexto e ironia | Manter · M → M | K 239 · F12 | Registrar o dito, o entendido e a pista que os separa. Aceitar indeterminado quando há duas leituras. |
| C-D6 · Número de palavras | Revisar · A → S | K 240 · F5 | Definir tokenização, números por extenso e cobertura. Contagem só é automática no texto validado. |
| C-E1 · Marcação no espaço (blocking) | Revisar · M → S | K 245 · F6+F12 | Desenhar posições e trajetos no piso por personagem. Comparar entradas, saídas e distâncias com a planta. |
| C-E2 · Atuação corporal | Manter · S → S | K 246 · F2 (resto) + F6 | Marcar pose, direção, contato e recuperação. Fluxo residual de F2 não identifica gesto individual. |
| C-E3 · Uso das expressões ⚑ | Manter · S → S | K 247 · F6 + contagem | Referenciar ID de expressão e medir início, ápice, duração e troca. Marcar rosto fora de campo. |
| C-E4 · Tempo de reação | Separar · M → S | K 248 · F6 + frames | Subtrair tempo do estímulo do início da primeira mudança visível. Guardar antecipações negativas. |
| C-E5 · Peso e mecânica | Revisar · M → S | K 249 · F6 + frames | Marcar preparação, transferência de peso, contato e retorno. Inspecionar apoio, deslizamento e interseção. |
| C-E6 · Movimentos secundários | Revisar · M → S | K 250 · F6 | Registrar atraso de cabelo, roupa e acessórios relativo ao corpo. Marcar peça rígida intencional. |
| C-E7 · Tempo da animação | Revisar · SF → S | K 251 · SF (esqueleto por frame) | Medir em quadros e segundos antecipação, sustentação e retorno. Usar curvas do projeto quando houver. |
| C-E8 · Esqueleto por frame | Manter · SF → SF | K 252 · SF (estimador de pose) | Distinguir pontos 2D anotados de ossos 3D do projeto. Testar boneco de blocos, cruzamento e oclusão. |
| C-E9 · Movimento dos objetos | Manter · SF → SF | K 253 · SF | Rastrear cada objeto com ID e estado por quadro. Exigir continuidade após sumiço e reaparecimento. |
| C-E10 · Ações reais | Manter · S → S | K 254 · F10 | F10 sugere instantes. Conferir a sequência inteira, contar ciclos e checar contato e resultado. |
| C-E11 · Olhar e eixo | Revisar · M → S | K 255 · F6+F12 | Marcar direção do olhar, alvo e lado do eixo. Testar corte e reposicionamento que justifique inversão. |
| C-E12 · Dança e coreografia | Manter · S → S | K 256 · F6 + F2 | Associar gestos, formação e marcações rítmicas. Medir deslocamento por batida quando aplicável. |
| C-E13 · Fala animada | Revisar · M → S | K 257 · F6 | Comparar começo da fala e movimento de boca. Permitir narração externa sem boca animada. |
| C-F1 · Escala do plano | Manter · S → S | K 262 · F6 + contagem | Classificar pelo corpo enquadrado com referências fixas. Para objetos usar tamanho relativo e ID de alvo. |
| C-F2 · Altura e ângulo | Revisar · M → S | K 263 · F6 | Anotar horizonte, inclinação e posição em relação aos olhos. Separar estimativa de rotação do projeto. |
| C-F3 · Lente e campo de visão | Manter · SF → SF | K 264 · SF (calibração) | Registrar campo de visão aparente. Exigir sensor e projeto ou calibração para afirmar milímetros. |
| C-F4 · Composição e hierarquia ⚑ | Revisar · M → S | K 265 · F6+F12 | Marcar ponto de atenção, tamanho e concorrentes por momento. Validar o que se lê primeiro no celular. |
| C-F5 · Profundidade e paralaxe | Manter · S → S | K 266 · F1 (resíduo) + F6 | Observar deslocamento diferencial entre dois planos de profundidade. Resíduo sem contexto não prova paralaxe. |
| C-F6 · Foco ⚑ | Manter · S → S | K 267 · F6 + F1 (nitidez) | Marcar alvo inicial, transição e alvo final. Medir foco local, controlando movimento e contraste. |
| C-F7 · Movimento · tipo | Revisar · A → S | K 268 · F1+F2 | Separar deslocamento aparente, escala e giro. Órbita ou câmera física exigem outra vista ou dados do projeto. |
| C-F8 · Movimento · velocidade | Separar · A → S | K 269 · F1+F2 | Reportar velocidade líquida e caminho acumulado por segundo. Anotar cobertura e referencial da largura. |
| C-F9 · Movimento · curva | Revisar · A → S | K 270 · F2 | Medir curva de velocidade no tempo. Testar linear, aceleração e ida e volta em câmera conhecida. |
| C-F10 · Soco no corte | Revisar · A → S | K 271 · F2 | Definir janela em segundos, medir impulso e comparar com restante do plano. Testar 24, 30 e 60 fps. |
| C-F11 · Tremor | Revisar · A → S | K 272 · F1 (resíduo) | Medir oscilação de fundo após retirar trajetória suave. Resíduo de personagem não é tremor de câmera. |
| C-F12 · Câmera em 3D | Manter · SF → SF | K 273 · SF | Exportar transformação, lente e tempo do Blender. Na referência final, registrar só projeção ou hipótese com erro. |
| C-F13 · Geografia | Revisar · M → S | K 274 · F6+F12 | Conferir orientação do espectador no trajeto e no retorno. Usar a planta de V-E2 sem duplicá-la. |
| C-F14 · % de planos parados | Revisar · A → S | K 275 · F1 | Definir parado por translação, rotação, escala e caminho. Excluir falha de rastreio e declarar denominador. |
| C-G1 · Cortes por minuto | Separar · A → S | K 280 · F1 | Contar fronteiras validadas × 60 ÷ duração completa em segundos. Guardar picos brutos, filtrados e confirmados. |
| C-G2 · Duração dos planos | Revisar · A → S | K 281 · F1 | Derivar durações de fronteiras aprovadas. Somar a duração inteira, inclusive último quadro, e reportar percentis. |
| C-G3 · Curva de ritmo | Revisar · A → S | K 282 · F1 por trecho | Contar cortes validados por janela fixa e por etapa narrativa. Expor o tempo real em cada janela parcial. |
| C-G4 · Transições | Manter · S → S | K 283 · F1 (corte, dif_hist) + F6 | Marcar início, fim e classe de cada transição. Distinguir corte, mistura, chicote e sobreposição. |
| C-G5 · Continuidade | Revisar · M → S | K 284 · F6 | Conferir estado de saída e entrada em quadros vizinhos. Incluir mão, objeto, direção, luz e ação. |
| C-G6 · Dinamismo | Separar · A → S | K 285 · F1 | Separar atividade aparente de gesto, câmera e edição. Apresentar medidas lado a lado, sem nota única. |
| C-G7 · Começo de 3 s | Separar · A → S | K 286 · F7 (comeco_3s.py) | Reusar eventos de C-G1 em [0,3) e [3,fim). Denominador nulo gera razão indisponível. |
| C-G8 · Manipulação do tempo | Manter · M → M | K 287 · F6+F12 | Comparar tempo da história e da tela. Marcar elipse, repetição, congelamento e velocidade alterada. |
| C-G9 · Montagem paralela e flashback | Manter · M → M | K 288 · F12 | Atribuir linha de tempo e núcleo de ação a cada trecho. Mostrar ponto em que se conectam. |
| C-G10 · Cobertura | Revisar · M → S | K 289 · F6 | Identificar quais vistas comprovam ação e reação. Sinalizar falta de plano de contato ou consequência. |
| C-H1 · Tempo da legenda | Manter · S → S | K 294 · F6 + F5 | Anotar entrada e saída das palavras em todas as cores. Medir diferença para início e fim da fala validada. |
| C-H2 · Texto dentro da cena | Revisar · M → S | K 295 · F6 | Registrar a informação que o texto no mundo entrega e durante quanto tempo pode ser lida. |
| C-H3 · Contadores e relógios | Revisar · M → S | K 296 · F6 | Conferir cada valor do contador, instante e unidade. Vincular alterações aos eventos correspondentes. |
| C-H4 · Quantidade de texto | Separar · S → S | K 297 · F1 (área de legenda ·  frágil) + F6 | Contar palavras e caracteres por tempo visível. Medir área de caixas reais, sem usar o índice de branco. |
| C-I4 · Promessa cumprida | Manter · M → M | K 305 · F12 | Relacionar cada promessa a uma prova inicial e ao pagamento final. Manter esta verificação em conteúdo. |
| C-K1 · Estado e causa | Novo · — → M | Proposta | Para cada cena, registrar o que muda, quem provoca e o que torna possível a próxima. Testar retirada da cena. I-03 e I-04. |
| C-K2 · Informação por ponto de vista | Novo · — → M | Proposta | Marcar quando público, herói e antagonista descobrem cada fato. Bloquear revelação que exige informação indisponível. |
| C-K3 · Ação de fundo | Novo · — → S | Proposta | Contar reações de figurantes, direção e atraso após o gatilho. Verificar se não antecipam a surpresa. |
| C-K4 · Condução do olhar | Novo · — → S | Proposta | Marcar qual pista ganha atenção, por luz, foco, corte, texto ou som, e se chega antes da decisão. |
| C-K5 · Continuidade de estado | Novo · — → S | Proposta | Vincular mão, objeto, dano, figurino e posição à entrada e saída. Registrar troca motivada ou erro. |
| C-K6 · Sustentação da reação | Novo · — → S | Proposta | Separar atraso C-E4, tempo de leitura da expressão e intervalo até o próximo estímulo. Checar se cabe no plano. |
| C-K7 · Ritmo da piada | Novo · — → S | Proposta | Cronometrar preparação, suspensão, quebra, leitura e retorno. Comparar versão com e sem pausa na leitura de entendimento. |
| C-K8 · Arquitetura de sequências | Novo · — → M | Proposta | Ligar atos, sequências, cenas, planos e linhas secundárias por IDs. Verificar pagamento ou transferência de cada pendência. |
| C-K9 · Tempo de exposição | Novo · — → S | Proposta | Medir início e fim da pista necessária, simultaneidade com texto e fala e oportunidade efetiva de leitura. |
| C-K10 · Intenção da atuação | Novo · — → M | Proposta | Registrar objetivo, tática e mudança de intenção por ação. Confirmar que o gesto visível tem função. |

### Som · 31

| ID e item | Ação e método | Origem e ferramenta citada | Proposta e conferência |
| --- | --- | --- | --- |
| S-A1 · Timbre e voz do narrador | Manter · M → M | K 325 · escuta | Comparar timbre e dicção com amostra autorizada. Guardar voz e versão do modelo no projeto. Escuta não recupera o ID. |
| S-A2 · Interpretação vocal | Manter · S → S | K 326 · F8 + escuta | Medir altura, energia, pausa e ênfase em trechos alinhados. Reavaliar as janelas após corrigir F8. |
| S-A3 · Velocidade da fala | Revisar · A → S | K 327 · F5+F7 | Calcular sílabas pronunciadas sobre tempo total e tempo falado por idioma. Validar números, nomes e encontros vocálicos. |
| S-A4 · Ocupação da fala e pausas | Separar · A → S | K 328 · F5 | Unir intervalos revisados por falante e no conjunto. Reportar sobreposição e pausas internas maiores que 0,4 s e 1 s. |
| S-A5 · Diálogos e vozes de personagens | Manter · S → S | K 329 · F4 + escuta | Atribuir falante e função por trecho. Marcar sobreposição. Separação vocal não identifica cada personagem. |
| S-B1 · Música · escolha | Manter · M → M | K 334 · escuta + registro | Registrar ID da faixa, função e versão. P14 exige comprovante específico para a publicação pretendida. |
| S-B2 · Música · onde entra e sai | Revisar · A → S | K 335 · F4 (faixa da música) | Anotar começo e fim audíveis, entrada, saída e deslocamento na fonte. Validar introdução e cauda no mapa. |
| S-B3 · Música · volume em relação à voz | Separar · A → S | K 336 · F4 | Comparar fala e música nas mesmas janelas ativas e com a mesma referência. Separar voz menos fundo de voz menos música. |
| S-B4 · Música · andamento e loop | Separar · A → S | K 337 · F4 | Validar batidas e ponto de repetição por escuta. Tom contínuo sem pulso deve retornar indeterminado. |
| S-B5 · Tema recorrente | Manter · M → M | K 338 · escuta + F4 | Registrar reaparições pelo ID e função. Conferir se o retorno acompanha personagem ou lugar. |
| S-B6 · Presença da música | Revisar · A → S | K 339 · F4 | Somar duração da união dos trechos musicais confirmados. Efeito isolado ou ambiente não prova música contínua. |
| S-C1 · Efeitos sonoros · quantidade | Separar · A → S | K 344 · F4 (eventos) | Contar eventos anotados por minuto. Agrupar caudas e desdobrar múltiplos efeitos do mesmo impacto por regra prévia. |
| S-C2 · Efeitos · tipos | Manter · M → M | K 345 · escuta | Classificar por função e fonte com o vocabulário do estudo B. Permitir classe desconhecida. |
| S-C3 · Efeitos presos à imagem | Manter · S → S | K 346 · F4 + F1 | Ligar evento ao contato visível e medir desvio em ms. Separar antecipação artística de atraso acidental. |
| S-C4 · Foley | Manter · M → M | K 347 · escuta | Marcar cada passo e contato relevante, material e peso. Conferir efeitos faltantes, repetidos e fora de sincronia. |
| S-D1 · Ambiente | Manter · M → M | K 352 · escuta + F4 | Definir ambiente por zona, densidade e perspectiva. Conferir a continuidade em troca de plano no mesmo local. |
| S-D2 · Silêncio | Revisar · A → S | K 353 · F4 (volume baixo) | Descrever quais camadas somem e por quanto tempo. Definir piso e duração mínima antes de localizar candidatos. |
| S-D3 · Espaço e perspectiva sonora | Manter · M → M | K 354 · escuta | Comparar posição, distância e largura com a perspectiva desejada. Verificar em estéreo e em mono. |
| S-D4 · Reverberação e acústica | Manter · M → M | K 355 · escuta | Conferir cauda e reflexos ao trocar de ambiente. Medida acústica exata requer dados adicionais. |
| S-E1 · Camadas de som | Manter · S → S | K 360 · F4 | Inventariar camadas simultâneas confirmadas por escuta e sessão. Quatro saídas do separador não equivalem a quatro fontes. |
| S-E2 · Faixa dinâmica | Manter · A → A | K 361 · F4 | Obter LRA em LU na mixagem completa com F14 e ebur128. Analisar contrastes de trechos curtos separadamente. |
| S-E3 · Transições sonoras | Manter · M → M | K 362 · escuta + F4 | Registrar corte, sobreposição ou continuidade e o deslocamento em relação à imagem. Conferir a ponte sonora. |
| S-E4 · Equilíbrio de frequências | Manter · SF → SF | K 363 · SF (espectro) | Comparar energia por faixa de frequência no mesmo nível e trechos com fala. Verificar mascaramento por escuta. |
| S-E5 · Volume final | Separar · A → A | K 364 · F4 | Medir LUFS integrado e pico verdadeiro com F14 após decodificar cada entrega. Comparar alvo e teto separadamente. |
| S-F1 · Assinatura sonora | Manter · M → M | K 369 · escuta | Vincular som identificador ao ativo autorizado, uso, duração e frequência. Testar reconhecimento sem imagem. |
| S-G1 · Edição de diálogo | Novo · — → S | Proposta | Conferir tomadas, respiração, ruído de boca, emenda e fim de consoantes com e sem fundo. B2. |
| S-G2 · Fundo contínuo do lugar | Novo · — → M | Proposta | Guardar trecho de ambiente por locação e conferir a continuidade entre falas e planos. B6. |
| S-G3 · Automação | Novo · — → S | Proposta | Registrar ganho por intervalo, ataque, retorno e prioridade de cada camada. Ouvir a transição e checar curva aplicada. B18. |
| S-G4 · Som fora de campo e subjetivo | Novo · — → M | Proposta | Identificar o que se ouve sem ver e de quem é a escuta. Conferir se uma revelação não vaza antes da hora. |
| S-G5 · Inteligibilidade | Novo · — → S | Proposta | Ouvir em mono e no celular. Registrar as palavras críticas entendidas sem legenda e repetir após corrigir mascaramento. |
| S-G6 · Versões de áudio | Novo · — → S | Proposta | Especificar canais, idioma, dublagem e stems. Conferir dobra para mono e reconstrução da mixagem. |

### Produção · 28

| ID e item | Ação e método | Origem e ferramenta citada | Proposta e conferência |
| --- | --- | --- | --- |
| V-L1 · Proporção e resolução | Mover · A → A | K 173 · F14 | Ler dimensões, aspecto do pixel e rotação. Testar 1080 × 1440 e 1080 × 1920 sem esticar. |
| V-L2 · Frames por segundo | Mover · A → A | K 174 · F14 | Ler taxa racional e tempos de apresentação. Testar 24, 30000/1001, 30, 60 e taxa variável. |
| V-L3 · Codec e qualidade de entrega | Mover · A → S | K 175 · F14 | Extrair codec e taxa quando presentes. Inspecionar blocos, bandas e contornos no arquivo de entrega. |
| V-L4 · Área segura | Mover · M → S | K 176 · F6 | Aplicar máscaras da interface por dispositivo. Exigir olhos, ação e textos essenciais livres de sobreposição. |
| C-A7 · Público, idade, idioma | Mover · — → M | K 191 | Fixar faixa, idioma e familiaridade no perfil do projeto. Não inferir idade pelo estilo do vídeo. |
| P1 · Documento de referência (bíblia, fichas, guia) | Revisar · — → M | K 376 | Cada entrega identifica Bíblia, perfil, fichas e versões aplicadas. Confirmar que as dependências abrem. |
| P2 · Versão barata antes da cara (roteiro lido, animatic) | Revisar · — → M | K 377 | Medir leitura gravada e animatic antes do acabamento. Registrar aprovação ou motivo da volta ao roteiro. |
| P3 · Testes de aparência e voz (lookdev) | Revisar · — → M | K 378 | Validar amostras de rosto, luz, movimento e voz no telefone. Vincular decisão ao arquivo exato. |
| P4 · Plano de produção (planos, assets, prazos) | Revisar · — → M | K 379 | Mapear plano, ativo, responsável, custo e prazo. Bloquear dependências pendentes antes do render. |
| P5 · Nomes e versões | Revisar · — → M | K 380 | Dar ID e versão imutável a cada entrega. Reabrir a versão anterior e comparar sua impressão digital. |
| P6 · Fonte única de verdade | Revisar · — → M | K 381 | Um campo tem um único documento responsável. Conferir referências duplicadas e divergências antes da sessão. |
| P7 · Margem de captura | Revisar · — → M | K 382 | Definir sobra em quadros e segundos para imagem e áudio. Testar se é possível remontar sem perder contato. |
| P8 · Teste com público fresco | Revisar · — → M | K 383 | Registrar respostas sem indução de pessoas que desconhecem o roteiro. Evitar dados pessoais e resguardar participantes. |
| P9 · Critério de pronto definido antes | Revisar · — → M | K 384 | Definir antes o que reprova e quem aceita exceção. Verificar que a decisão foi tomada antes do teste. |
| P10 · Controle técnico | Revisar · — → S | K 385 | Conferir formato, quadros, áudio, sincronia e imagem no arquivo final. Reprovar qualquer etapa incompleta. |
| P11 · Teste no aparelho real | Revisar · — → M | K 386 | Checar no celular texto, fala, promessa visual e impacto sem fones. Registrar aparelho e falha reproduzível. |
| P12 · Masters e versões | Revisar · — → M | K 387 | Arquivar master, elementos separados e versão publicada. Abrir uma cópia restaurada e conferir hash. |
| P13 · Acessibilidade | Revisar · — → M | K 388 | Conferir entendimento sem som, leitura, contraste, identificação de falantes e estímulos luminosos. Rever falhas. |
| P14 · Direitos e licenças | Revisar · — → M | K 389 | Exigir evidência de autorização, escopo, crédito e validade por ativo. Bloquear itens sem comprovação. |
| P15 · Responsabilidade (classificação) | Revisar · — → M | K 390 | Registrar destinatários, sensibilidade, decisão de público e recursos permitidos na plataforma. Reavaliar por episódio. |
| P16 · Quem decide | Revisar · — → M | K 391 | Registrar quem propôs, conferiu e aprovou. Decisão do dono vincula versão, escopo e data. |
| P17 · Dados da referência | Novo · — → M | Proposta | Registrar origem, ID, hash, duração, grupo, idioma, motivo de exclusão e versão de ferramentas. Detectar duplicata e ausência. |
| P18 · Revisão da hipótese | Novo · — → M | Proposta | Ligar versão, alteração única, resultado e decisão de manter ou voltar. I-28. |
| P19 · Remontagem após teste | Novo · — → M | Proposta | Guardar versão anterior, problema de compreensão, novo corte e reteste independente. I-30. |
| P20 · Concordância de avaliadores | Novo · — → M | Proposta | Guardar fichas independentes, desacordo e resolução. Impedir que o consenso sobrescreva leituras originais. |
| P21 · Conformação e arquivo | Novo · — → M | Proposta | Vincular montagem aos arquivos usados, fontes, render, cena e versões de software. Reabrir um plano em ambiente limpo. |
| P22 · Localização e entregas | Novo · — → M | Proposta | Relacionar idioma, legenda, acessibilidade, enquadramento e destino. Conferir que nenhuma versão omite pista crítica. |
| P23 · Registro de exceções | Novo · — → M | Proposta | Definir campo, motivo, dono, validade e episódio. Uma exceção vencida deve falhar na montagem do perfil. |

### Publicação · 4

| ID e item | Ação e método | Origem e ferramenta citada | Proposta e conferência |
| --- | --- | --- | --- |
| C-I1 · Título | Mover · A → M | K 302 · F11 + contagem | Conferir promessa, comprimento e elementos do título no pacote de publicação. F11 não veio no ZIP. |
| C-I2 · Capa (thumbnail) | Mover · M → M | K 303 · F12 | Registrar composição e promessa da capa no pacote de publicação com referências a V e C, conforme superfície. |
| C-I3 · Descrição, créditos e tags | Mover · A → M | K 304 · F11 | Validar descrição e créditos contra ativos autorizados. Conservar versão e data do pacote. |
| C-I5 · Horário e frequência | Mover · A → M | K 306 · F11 | Registrar fuso, horário planejado e efetivo por plataforma. Separar frequência de publicação do ritmo da montagem. |

### Resultados · 4

| ID e item | Ação e método | Origem e ferramenta citada | Proposta e conferência |
| --- | --- | --- | --- |
| C-J1 · Visualizações e curtidas | Mover · A → M | K 311 · F11 | Importar contagens com data, idade do post, fonte e definição. Oculto ou inacessível fica sem dado. |
| C-J2 · Retenção | Mover · A → M | K 312 · F11 (Analytics, 1 a 2 dias depois) | Guardar curva, duração e percentual médio por janela comparável. Excluir períodos ainda em processamento. |
| C-J3 · Assistido x deslizado | Mover · M → M | K 313 · F11 (Studio) | Registrar escolha no feed com denominador, período e origem. Separar de retenção após início. |
| C-J4 · Comentários | Mover · S → M | K 314 · F11 | Identificar se comentários estão disponíveis. Quando houver, anotar amostra, temas e viés, sem dados pessoais. |

## Divisão recomendada

**P · Uma história usa um mecanismo principal.** Para escolher, retire mentalmente o obstáculo. Se a resolução deixa de funcionar quando a regra e seu castigo somem, use terror com virada. Se depende do tratamento desigual e da exceção, use desigualdade. Se depende de superar um perigo físico, use aventura. Se a recompensa é a quebra de expectativa cômica, use comédia. Quando dois mecanismos sustentam o final, registre o secundário e deixe a dúvida visível. Um vídeo entra uma vez na conta principal. Uma história fora desses quatro pode ficar sem grupo.

Guarde separadamente o tom, o público, a intensidade, a duração, o idioma, o meio, a plataforma, o canal e a presença de uma regra na abertura. Assim, uma aventura engraçada continua comparável a aventuras, e a equipe pode estudar o humor nos quatro formatos. Criar um quinto perfil só se o mecanismo voltar em histórias independentes, exigir escolhas próprias e justificar um teste.

| Perfil e decisão | O + M · O que os dados sustentam | P · Aplicação no Kromoverso e teste |
|---|---|---|
| Terror com virada · testar primeiro | Nos 16, há 14 centrais. A mediana de candidatos/min cai de 29,6 para 17,0 ao retirar o Baseplate dos 14. O rosto reagindo no início tem apoio bem menor do que a narração imediata. | Nesta Cidade com Cenas Leves. Construir regra, consequência, vez do Kromo e virada. Testar se uma pessoa entende regra e perigo sem legenda. Tratar a proximidade da câmera e o número de detalhes do monstro como escolhas da versão. |
| Desigualdade com herói exceção · guardar | Sete de dez centrais. Cinco desses sete são do Ryex. Os três de outros canais, incluindo borda, têm mediana 24,8/min. Comparar com 34,0/min nos dez. | Manter contraste de tratamento e demonstrar a exceção por ação. Testar se a diferença de acesso fica clara sem a fala. Comparar a versão com menos cortes. Evitar amarrar caráter moral a cor de pele ou figurino. |
| Aventura e sobrevivência · guardar | Dos nove, Jake é híbrido, e o trem do CusterkMC exige separação estética. Tirando ambos, o pan passa de 15,72 para 24,51 e a taxa de 20,5 para 19,2. | Manter objetivo, risco, tentativa e consequência. Em três pausas, apontar origem, obstáculo e destino. Verificar contato e geografia antes de acelerar o movimento. |
| Comédia e meme · guardar | Os três centrais em inglês duram 75,1 s na mediana. Os três de borda em português duram 130,8 s. Idioma, composição do grupo e duração variam juntos. | Guardar preparação, pausa, quebra e reação. Testar em português. Cronometrar o tempo até entender a piada. Não esticar uma referência curta para preencher dois minutos. |

A remoção de um canal mede a sensibilidade do resultado. Os grupos menores continuam dependentes de quem entrou. Para uma conclusão sobre gênero, reservar novos canais fora da criação da regra, publicar valores por canal e por vídeo e repetir o teste em português. Enquanto houver só uma fonte para uma característica, atribuí-la à fonte.

### Onde guardar cada decisão

**P · Uma Bíblia 2.4 preservada, um perfil preenchido por formato e bibliotecas compartilhadas.** Manter o arquivo-mãe como referência. Criar as quatro fichas gradualmente, começando pelo piloto autorizado. A versão preenchida referencia os valores gerais e registra apenas decisões próprias. Uma mudança local só vale para os campos que o canal permitiu variar. Na abertura de cada sessão, usar esta ordem de autoridade.

| Ordem | Fonte responsável | Decisão e conflito |
|---|---|---|
| 1 | Decisão explícita do dono, datada e com escopo | Identifica o que foi aprovado, proibido, arquivado ou deixado em teste. Uma restrição de direitos ou de entrega pendente impede a publicação. Se duas decisões aplicáveis se contradizem, suspender apenas o ponto afetado e registrar a dúvida. |
| 2 | Identidades gerais V, C e S | Guardam as escolhas do canal. Cada regra tem um único endereço. A referência mais antiga ou o exemplo de um concorrente não altera uma decisão vigente. |
| 3 | Bíblia do formato | Combina os três vínculos, descreve variações permitidas, registra exemplos, contraexemplos e ensaio de aceitação. Uma escolha local só substitui uma regra geral com exceção documentada. |
| 4 | Ficha do episódio e de cada plano | Guarda roteiro, função, ações, tempos, versão do modelo, ativos, mixagem, exceções e entrega. Uma solução de episódio não vira regra sozinha. |
| 5 | Rotina de produção e conferência | Cada formato pode ter sua própria rotina. Ela busca os valores acima por ID e versão, testa dependências e registra as versões efetivamente usadas. Se faltar um ativo, marca pendência. |

O catálogo é o dicionário das medidas e o índice aponta para os arquivos. A Bíblia 2.4 dá os critérios de produção. As análises e métricas são evidência. Nenhuma dessas três fontes aprova automaticamente uma preferência de arte. Em cada biblioteca, guardar proprietário, versão, estado, origem, direitos, exemplo válido, limite de uso e formatos que apontam para a peça.

- **Visual** reúne modelos e vistas, proporção, silhueta, cabelo, figurino, expressões, objetos, estados de cenário, materiais, luz, paletas, acabamento e exemplos de erro.
- **Conteúdo** reúne mecanismos, ganchos, viradas, padrões de ação, marcações de câmera, cortes, continuidade, tempo de reação e mapas de informação. Guarda a função da fala e o que deve aparecer.
- **Som** reúne vozes e interpretações aprovadas, ambientes, efeitos e permissões de uso, parâmetros e mapas por evento. Guarda o que se ouve e quando se ouve.
- **Medição e produção** guarda os dados originais, definições, máscaras ou regiões, roteiros de teste, versões, métricas por referência, histórico de experimentos, resultados de publicação e o arquivo final identificado. Separar dados de audiência do cadastro de ativos.

**Exemplo de fronteira.** O desenho da boca de choque pertence a V. A passagem de rosto neutro para choque, o tempo de tela e o corte pertencem a C. A respiração e a pausa pertencem a S. O mesmo ID de evento liga os três. Para uma legenda, o estilo é V, o que ela revela e por quanto tempo é C, a palavra sincronizada é S, e a margem segura depende da entrega. Uma transição segue a mesma divisão entre acabamento, função e áudio.

### O que preencher e como preservar

**O · Bíblia 2.4, linhas 47–65 e 745–763.** São 19 campos de perfil e 15 controles. **P ·** Na parte 2, validar a presença dos 19 campos abaixo. Cada um recebe valor ou justificativa de inaplicabilidade. Um campo aguardando o dono continua pendente.

| Bloco | Campos do perfil |
|---|---|
| Público e limites | Público e idioma, gênero e tom, objetivo emocional, limites de intensidade, classificação e sensibilidades |
| Dramaturgia | Identidade e ponto de vista, curva por cena, premissa e pergunta, personagens, regras do mundo, série e continuidade |
| Forma | Linguagem visual e sonora, meio e recursos, formato e duração, funções das referências |
| Entrega | Orçamento e prazo, direitos e licenças, embalagem e distribuição, critério de pronto |

Para C4, prefixar sempre com **Bíblia C4**. Os controles 01–05, 07, 11 e 12 pertencem à condução da história. O 06 separa aparência física em V e comportamento em C. O 08 é V. O 09 e o 10 são S. O 13 registra limites do projeto e sua aplicação em C, V e S. O 14 combina formato de entrega e momento de corte. O 15 combina estilo do texto, função e tempo. Para cada controle, escrever escolha, cena de referência e sinal de excesso. Em C5, preencher promessa, motor, estrutura e ritmo, imagem, som, atuação, limites, recompensa, erro típico e teste decisivo. Vincular também as exigências comuns de C3.

**Um filme grande cabe como índice de criação.** Para funcionar como produção, o índice precisa apontar para estado de cada personagem e objeto por sequência, geografia, continuidade entre unidades, controle de cor, material bruto e versões, composição e efeitos, diálogos regravados, ambientes, mixagens e idiomas, legendas, contratação, direitos, orçamento, segurança, revisão técnica e arquivo de restauração. Para câmera e luz reais do Blender, guardar os parâmetros do projeto junto com o resultado renderizado. Uma imagem isolada permite descrever a aparência com graus de dúvida.

**P · Passagem entre sessões.** Salvar um manifesto com data, perfil ativo, versões das três identidades, ID e resumo digital de cada dependência, última decisão, pendências, último teste aprovado e próximo passo. Registrar no histórico o valor anterior, o novo, motivo, prova, autor e possibilidade de voltar. Uma correção de texto muda a revisão, uma nova opção compatível muda a versão secundária e redefinir uma medida exige versão principal nova e recálculo ou separação das séries.

1. Abrir uma sessão sem histórico e localizar o manifesto, os três arquivos vigentes e os ativos por versão. Confirmar que um arquivo alterado é detectado. Não montar com a última versão encontrada por acaso.
2. Reconstruir os planos de teste e comparar com vistas e tempos aprovados. Conferir manualmente cor, legibilidade, pose e ação. Repetir os controles de corte, duração, voz e áudio. Divergências ficam associadas ao primeiro arquivo que mudou.
3. Uma **medição** muda com fonte ou método identificado, nova tabela e comparação no mesmo conjunto. Uma **meta artística** muda com decisão do dono. Uma **hipótese de desempenho** exige definir antes da publicação a métrica, a janela, o público e a melhora mínima que justificaria trocar a regra.
4. Comparar pilotos equivalentes variando um fator, guardar resultados negativos, verificar alcance e repetir em outras histórias. Separar escolha de continuar, duração média, percentual visto e retenção no ponto da história. Registrar disponibilidade do relatório e restrições de público [2–7]. Uma associação em um único episódio é insuficiente para inferir causa.

### Como tornar a avaliação humana repetível

**P · F12.** Usar uma cópia da ficha 10 por avaliador. Treinar em exemplos fora da avaliação. Duas pessoas observam separadamente o mesmo vídeo, sem saber a classificação da outra. Na primeira passagem, marcar os eventos sem as previsões automáticas. Na segunda, examinar divergências frame a frame, incluindo trechos que nenhum detector sinalizou.

- Usar tempo inicial incluído e final excluído. Antes de 2 s significa [0, 2). Abertura de 3 s significa [0, 3). Identificar o primeiro quadro novo de um corte seco. Para dissolução ou borrão, marcar início e fim e contar um evento separado. Distinguir corte seco, transição gradual, clarão, giro, mudança interna, sobreposição e indeterminado.
- Para qualidade visível, usar **0** ausente, **1** parcial, **2** claro, **?** oculto ou impossível de decidir e **NA** inaplicável. Definir antes o que caracteriza cada nível por item. Guardar quantidades exatas, segundos e IDs em colunas próprias. Um número errado reprova uma ação obrigatória mesmo com composição boa.
- **P31 · 102,4–103,6 s.** Contar um puxão quando a tensão aumenta, o corpo recua e há soltura de tensão suficiente para iniciar outro ciclo. Exigir três ciclos, mãos em contato, corda sem atravessar o corpo, uma pessoa. Marcar os picos. Duas puxadas visíveis são parciais. Mãos ocultas deixam contato incerto. Verificar também se as três ações são legíveis em velocidade normal.
- **P34 · 107,5–113,0 s.** Registrar quatro etapas com seus próprios tempos, 1, 2, 10 e 25 a 30 pessoas visíveis na interpretação de total acumulado da tabela. Se “depois dez” significar dez a mais, atualizar roteiro e tabela juntos antes da animação. Separar pessoas no projeto das discerníveis no quadro. Os dois exemplos são critérios de teste para o S18, sem afirmação sobre o vídeo final.
- Comparar contagens exatas, diferença de tempo e concordância por classe. Para cortes, usar primeiro o quadro exato, depois tolerância de um quadro com pareamento único. Publicar acertos, falsos alarmes e perdas, precisão = acertos ÷ marcações e sensibilidade = acertos ÷ cortes de referência. Reportar denominador zero como indefinido. Para a escala 0–2, registrar matriz de discordâncias e, se houver variação e amostra, kappa ponderado. Publicar quantos casos ficaram ? ou NA.
- Conservar os dois julgamentos iniciais. Um terceiro revisor resolve divergências críticas com o trecho à vista. Sem evidência, manter dúvida. Só liberar um evento obrigatório com evidência suficiente e sem divergência crítica pendente. Validar o método em canais reservados antes de dispensar a conferência humana.

## O que não mudar

- Preservar as definições do dono para visual, conteúdo e som, a Bíblia 2.4 e as instruções de construção em `kromo-blocos-3d`.
- Manter Nesta Cidade e Cenas Leves em teste, os outros três perfis guardados, Kromo Lore e Mundo Grande separados e intactos. Evitar que R6 de Cinema ou Kromo Ligeiro sejam carregados por padrão.
- Conservar a versão visual do pacote. Kromo tem camisa e tênis verdes, calça preta, cabelo de topete verde-limão e branco e contorno preto forte exclusivo. Ana tem cabelo marrom, corpo fino e rosto suave. Preservar o veto à boca vermelha em V com um dente, a ausência de sangue e o pedido de pelo menos 16 expressões ainda sujeito a aprovação.
- Preservar a narração direta na voz Killua, sem acelerar ou converter a voz. A regra de origem cita `eleven_v4` ou um modelo mais recente e mais humano. Registrar o modelo efetivamente aprovado e disponível [12]. Manter o padrão B de música −9, redução 10 e efeitos −7 dB, com alvo de −11 LUFS e teto −1 dBTP como escolhas internas. A exceção C exige identificação. Respeitar o veto musical registrado.
- Manter o começo vivo, a ação física concreta, a ficha com contato e força e a correção da taxa de cortes. Usar números de outras produções como referência para o piloto.

## Mapa de cortes

As posições aparecem no arquivo 09. Cada linha corresponde a um quadro de um vídeo marcado por pelo menos um detector. O tempo identifica o primeiro quadro após a mudança. “Sem par” indica ausência de correspondência até um quadro de distância. Para localizar os casos removidos pelo filtro de F1, use o arquivo 04.

Para consultar os tempos por ID, abra [09-Posicoes.csv](09-Posicoes.csv) ou a seção Mapa de cortes em [00-Abrir.html](00-Abrir.html).

### Relação dos 43 vídeos

Contagem F1 por arquivo. “Brutos” inclui todo pico de cor. “Mantidos” aplica o filtro de planos. A duração é a da imagem. A última coluna resume os comprimentos dos planos. O arquivo 03 inclui origem, grupo, hash e medições. Números arredondados nesta tabela não devem ser usados para reconstruir contagens.

| ID no nome do vídeo | Pasta ou fonte | Segundos | Brutos | Mantidos | Por min | Plano mediano (s) |
| --- | --- | --- | --- | --- | --- | --- |
| XVmrVgXTqD8 | Baseplate | 162,67 | 95 | 95 | 35,0 | 1,52 |
| l3miv_zzRJ4 | Baseplate | 164,27 | 123 | 122 | 44,6 | 1,2 |
| N0mHaSxXqCI | Baseplate | 164,63 | 87 | 87 | 31,7 | 1,18 |
| q6V41yMV9tE | Baseplate | 159,53 | 80 | 74 | 27,8 | 1,47 |
| -n5OhGvm-fw | Baseplate | 158,63 | 101 | 100 | 37,8 | 1,42 |
| 5MTmRxP48lc | Baseplate | 162,2 | 86 | 85 | 31,4 | 1,45 |
| ECxo4BdOyWI | Baseplate | 160,4 | 121 | 84 | 31,4 | 1,35 |
| 23qMYt1D9L4 | KirbyFloats | 151,13 | 29 | 28 | 11,1 | 5,07 |
| CS1nd7khqJc | KirbyFloats | 136,52 | 7 | 7 | 3,1 | 13,67 |
| YNd0x3q3CRQ | Volze | 144,42 | 30 | 13 | 5,4 | 1,76 |
| vRGWzsL6BPE | Zennik | 140,0 | 56 | 55 | 23,6 | 2,32 |
| rzuf98SHed4 | Zennik | 140,97 | 41 | 40 | 17,0 | 2,52 |
| XMGgxe8tjzs | custki | 134,27 | 82 | 71 | 31,7 | 1,37 |
| bofZk0-i-EI | Zuppo | 168,93 | 71 | 71 | 25,2 | 2,1 |
| 8QsuRiybLkU | PAGSUBLOXX | 169,57 | 230 | 201 | 71,1 | 0,71 |
| 5AnnvtTqMZE | Grans | 89,8 | 51 | 50 | 33,4 | 1,3 |
| RvaEBKl_MKw | Ryex | 179,2 | 123 | 121 | 40,5 | 1,17 |
| AAlRg5QoZ34 | Ryex | 147,5 | 51 | 51 | 20,7 | 2,05 |
| JaN3sSWI5Dk | Ryex | 155,1 | 88 | 84 | 32,5 | 1,23 |
| vsFpMsw-gpc | Ryex | 149,17 | 73 | 67 | 26,9 | 1,62 |
| v4l5nprkFrc | Ryex | 158,87 | 97 | 94 | 35,5 | 1,42 |
| KeUM98Q_JKk | Ryex | 161,93 | 103 | 101 | 37,4 | 1,45 |
| 1X4CSvZWwPU | Ryex | 158,4 | 189 | 153 | 58,0 | 0,85 |
| su5eeFEZFJc | Loremaxing | 157,33 | 65 | 65 | 24,8 | 1,85 |
| 3tLFxy2HfPY | OrangeBlox | 177,3 | 61 | 60 | 20,3 | 2,27 |
| sdQz3x8CKD4 | RoStoriez | 168,78 | 141 | 123 | 43,7 | 0,96 |
| spTXhJktBQg | SensBlox | 120,17 | 48 | 41 | 20,5 | 1,98 |
| wqS5del6NU0 | SensBlox | 128,33 | 46 | 41 | 19,2 | 2,48 |
| VrgQ8fTyldU | CusterkMC | 139,37 | 81 | 75 | 32,3 | 1,53 |
| fSbU3rBxLrg | OddlyBlox | 157,03 | 86 | 28 | 10,7 | 4,88 |
| sT745MzEEjQ | ItsGuestCap | 140,98 | 70 | 34 | 14,5 | 3,48 |
| Ilf-ug-SFX0 | Dusk | 175,37 | 75 | 75 | 25,7 | 1,78 |
| incmRSiW7HY | OrangeBlox | 159,03 | 58 | 57 | 21,5 | 2,07 |
| U_IpqtNJKLU | berni | 136,0 | 40 | 38 | 16,8 | 3,25 |
| V3MLrEkVg3I | Jake’s World | 157,15 | 123 | 113 | 43,1 | 1,05 |
| tt7721120574595927297 | TikTok · T21 | 91,58 | 54 | 53 | 34,7 | 1,33 |
| tt7718937431906602273 | TikTok · T18 | 75,13 | 45 | 45 | 35,9 | 1,33 |
| tt7715779678891511073 | TikTok · T15 | 75,1 | 32 | 32 | 25,6 | 1,83 |
| tt7722719720599719175 | TikTok · T22 | 130,83 | 60 | 60 | 27,5 | 1,6 |
| cCOhE2pOf1Y | Dancinhas e música · YO | 66,47 | 38 | 36 | 32,5 | 1,27 |
| nYgD3CIy1Zw | Leifrango · LF | 169,83 | 59 | 59 | 20,8 | 2,2 |
| NKMqn4BSqj4 | Seven Story | 47,93 | 20 | 20 | 25,0 | 2,1 |
| i4VaT2wH7sM | Seven Story | 53,92 | 34 | 34 | 37,8 | 1,4 |

## Como conferir os resultados

**Base desta revisão · 26 de dezembro de 2026.** Pacote recebido `Revisao-identidades-Kromo_1.zip`, SHA-256 `8574254b208c566f96f4c1e6ab3fee90bbf6509d5ee7d6d504c4fe60cf8d9af4`. O nome com sufixo identifica a substituição. Os anexos avulsos usados foram `Catalogo de identidade completo_1.md`, `Identidade sonora do Kromo.md` e `Prompt de revisao das identidades_1.md`. Os vídeos permanecem no Drive do projeto. O pacote de resultados inclui tabelas e referências para conferência sem redistribuir as mídias.

### Arquivos de apoio

| Arquivo | Uso |
| --- | --- |
| [01-Achados.csv](01-Achados.csv) | Os 46 problemas, suas provas e testes de aceite. |
| [02-Catalogo.csv](02-Catalogo.csv) | Os 205 itens originais e 28 inclusões com a decisão proposta por item. |
| [03-Videos.csv](03-Videos.csv) | Os 43 vídeos com identificadores, SHA-256, grupo e medidas individuais. |
| [04-Marcacoes.csv](04-Marcacoes.csv) | Os 3.250 picos de F1 com decisão do filtro por quadro. |
| [05-Reproducao.csv](05-Reproducao.csv) | As 44 medidas reproduzidas e 8 pendentes, com os valores de origem. |
| [06-Cortes-inseridos.csv](06-Cortes-inseridos.csv) | As 86 junções conhecidas, pares de IDs e resultado de cada detector. |
| [07-Som-final.csv](07-Som-final.csv) | Nível integrado, faixa dinâmica e pico verdadeiro por MP4. |
| [08-Comparacao-F1-F2.csv](08-Comparacao-F1-F2.csv) | Contagens por vídeo e concordância exata ou até um quadro. |
| [09-Posicoes.csv](09-Posicoes.csv) | As 5.014 posições com marcação de pelo menos um detector. |
| [10-Ficha.csv](10-Ficha.csv) | Cabeçalho para avaliação humana independente. |

As tabelas usam UTF-8, separador ponto e vírgula e vírgula decimal. Na importação, definir IDs e hashes como texto para preservar maiúsculas, sinais iniciais e números longos. No arquivo 03, `cortes_nos_3s` reproduz a coluna bruta do estudo e `mantidos_antes_3s` usa o filtro. O arquivo 04 dá a distância em quadros desde o pico bruto anterior, contando o início como referência. No 06 o início de leitura de cada trecho é contado de zero, mas a posição da junção no ensaio começa em um. A ficha 10 é um modelo em branco. Usar uma linha por evento e avaliador.

### Registro dos controles executados

**M · Ambiente.** Python 3.12.16, OpenCV 5.1.0, NumPy 2.3.5, FFmpeg e ffprobe 7.1.6, pyloudnorm 0.2.0. Comparação de pacotes e tempos nominais do primeiro fluxo de imagem. Nos 43 arquivos conferidos, a quantidade de linhas da medição coincidiu com a de pacotes e quadros declarados. Isso não garante o comportamento em vídeos com taxa variável.

- **Cortes artificiais.** Gerar quadros de 270 × 152 pixels a 30 fps, codec FFV1. Para a imagem estática, repetir 60 vezes uma textura com valores de 0 a 255, NumPy default_rng com semente 26. Nos demais controles, usar vermelho por 30 quadros e verde nos 30 finais, ou verde somente no 31 para o clarão. Para preservar o histograma, pintar a metade esquerda de verde e a direita de vermelho e trocar os lados no 31. Para o giro, segurar 27 quadros, girar de 12° a 84° em passos de 12°, depois 26 quadros a 90°. Refletir as bordas e usar borrão de 29 × 3 nas inclinações intermediárias. Repetir com troca das metades no quadro 31. F2 usou o modo horizontal nos controles de paisagem.
- **Texto, cor e relógio.** Em 15 quadros pretos por teste, escrever KROMO em (36, 110), fonte Hershey Simplex, escala 1,4 e espessura 3. Comparar amarelo, branco e uma faixa branca sem letras nas linhas 76 a 120. Testar metades de matiz 1 e 179 em HSV do OpenCV. No controle de taxa variável, preservar os 30 primeiros quadros e um em cada três a partir do índice 30, mantendo tempos. A origem tem 40 quadros. F1 produziu 59 linhas.
- **Fala e ação.** Para F10, fornecer “puxei”, “três”, “soltei”, “três” e “10” com inícios em 0, 0,2, 0,4, 1,3 e 2,2 s, em dois esquemas de transcrição. Para F8 usar sinal mono de 16 kHz, amplitude 0,25, 2 s a 200 Hz seguidos de 2 s a 400 Hz e 16 intervalos de palavra espaçados de 0,25 s. Comparar a segunda janela com leitura isolada a partir de 2 s. Testar também quatro palavras.
- **Níveis simultâneos.** Para testar apenas o cálculo de F4, fornecer faixas conhecidas no ponto de saída do separador, com transcrição desativada. Seno de 440 Hz, 44,1 kHz, três segundos. No primeiro, amplitude 0,04 na voz e 0,01 na outra faixa. Nos demais, voz muda e outra faixa a 0,04. Baixo e bateria mudos. O trecho simultâneo tem diferença de 20 × log10(4) = 12,04 dB. Esse teste isola a aritmética da ferramenta.
- **Pico e volume.** Usar WAV mono de 48 kHz em ponto flutuante, quatro segundos, sem efeitos, música ou cauda. Em ruído normal de semente 26 e desvio 0,04, substituir as amostras de 1,0 até antes de 1,1 s por seno a 12 kHz, amplitude 0,85 e fase inicial π/4. Comparar saída do programa com WAV e MP3 decodificados. No outro controle, semente 245, desvio 0,025 e valor 0,93 a cada 4.800 amostras a partir da primeira. A leitura independente usa `ffmpeg -hide_banner -nostats -i ARQUIVO -map 0:a:0 -af ebur128=peak=true -f null -` e o resumo final.
- **Interpretação.** LUFS integrado resume o nível perceptivo da faixa inteira. LU mede diferenças de nível. LRA é uma medida da variação de volume em LU. dBTP registra o pico verdadeiro estimado, inclusive entre amostras. Nenhum desses números isoladamente mede se as palavras estão compreensíveis no celular.

### Fontes externas e alcance

Documentação e referências consultadas para esta revisão. As fontes de plataforma descrevem as condições consultadas. Revalidar na publicação. Os resultados numéricos dos vídeos vieram dos arquivos de trabalho.

1. [YouTube · Shorts de três minutos](https://support.google.com/youtube/answer/15424877?hl=pt-BR). Efeito de uma reivindicação ativa em Shorts com mais de um minuto. A página não determina o licenciamento de uma faixa concreta.
2. [YouTube · como identificar conteúdo para crianças](https://support.google.com/youtube/answer/9528076?hl=pt-BR). Fatores de classificação e público misto. A faixa de 8 a 16 anos sozinha não decide a classificação.
3. [YouTube · definição do público](https://support.google.com/youtube/answer/9632097?hl=pt-BR). Recursos limitados, incluindo comentários em conteúdo para crianças. Não registrar indisponibilidade como zero comentários.
4. [YouTube · comparação de miniaturas](https://support.google.com/youtube/answer/13861714?hl=en). A comparação nativa de miniaturas em questão não abrange Shorts. Registrar ensaios externos de compreensão como testes próprios.
5. [YouTube · métricas de conteúdo](https://support.google.com/youtube/answer/12220281?hl=pt-BR) e [Analytics API · definições](https://developers.google.com/youtube/analytics/metrics). Escolha de continuar, percentual médio visto e contagens têm bases diferentes.
6. [YouTube · retenção do público](https://support.google.com/youtube/answer/9314415?hl=pt-BR). Leitura por momento do vídeo e tempo de processamento, normalmente de um a dois dias.
7. [YouTube · monetização do canal](https://support.google.com/youtube/answer/1311392?hl=pt-BR). Conferir se os episódios têm diferenças substanciais ao reaplicar um molde. Este parecer não determina elegibilidade.
8. [Andersen e colaboradores · Playing With Fear](https://journals.sagepub.com/doi/full/10.1177/0956797620972116). Estudo de medo recreativo em atração presencial com 110 visitantes de 12 a 57 anos. Sem teste de retenção de crianças em Shorts.
9. [TikTok for Business · material publicitário, página 1](https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf). O dado de abertura trata de anúncios classificados por cliques. Não estabelece necessidade de reação simultânea em uma história orgânica.
10. [Demucs · documentação do projeto](https://github.com/facebookresearch/demucs). A divisão básica em voz, bateria, baixo e outros não fornece uma faixa limpa de todos os efeitos narrativos.
11. [FFmpeg · ebur128](https://ffmpeg.org/ffmpeg-filters.html#ebur128-1) e [ffprobe · quadros e pacotes](https://ffmpeg.org/ffprobe.html#Main-options). Medição de pico verdadeiro, inspeção da duração e conferência temporal.
12. [ElevenLabs · modelos de voz](https://elevenlabs.io/docs/overview/models). Confirmar identificador e disponibilidade na conta e no serviço antes da gravação. A regra de voz escrita no pacote não confirma acesso técnico.
