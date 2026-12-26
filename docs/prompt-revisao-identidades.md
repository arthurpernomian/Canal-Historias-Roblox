Você vai revisar, como especialista em produção audiovisual, roteiro de vídeos curtos e análise de vídeo, o sistema que usamos para
**extrair, guardar e reaplicar a identidade de conteúdo e a identidade visual** de vídeos animados no estilo Roblox, para um canal brasileiro
(Kromoverso) de Shorts de 2 a 3 minutos, feitos em 3D no Blender e narrados em português, para crianças e jovens de 8 a 16 anos.

Não quero elogio. Quero erros, faltas e alternativas melhores, cada um com a prova (arquivo e trecho). Se algo estiver certo, diga em uma
linha e siga.

## As definições que valem (do dono do canal)
- **Identidade visual:** "somente aquilo que mexe na estética, cor, luz, sombra, detalhes dos personagens, como eles são feitos, estilo".
- **Identidade de conteúdo:** "tudo aquilo que está relacionado com a história e como elas aparecem para o espectador. Movimento de câmera,
  cortes, dinamismo, transição, ritmo, movimento de personagens".
- **Identidade sonora:** tudo o que se ouve: voz, música, efeitos, ambiente, silêncio e mixagem. É a 3ª identidade, decidida pelo dono.
- **O plano:** cada estilo de vídeo vira uma skill de produção diferente, e cada skill tem a sua identidade de conteúdo e a sua identidade
  visual. Os 4 formatos previstos são: terror com virada, desigualdade com herói exceção, aventura e sobrevivência, comédia e meme.

## Os arquivos (estão no pacote anexado, com os mesmos caminhos)
1. `cerebro/catalogo-de-identidade.md`: **o principal.** A lista mestra, refeita depois que o dono viu a 1ª versão com só 45 itens:
   - **205 itens em níveis**: identidade → área → item → medidas;
     - 70 visuais (V-A a V-L);
     - 94 de conteúdo (C-A a C-J);
     - 25 sonoros (S-A a S-F), que formam a 3ª identidade, decidida pelo dono;
     - 16 de produção (P);
   - para cada item: o método (ferramentas F1 a F14) e o status:
     - A, automático;
     - S, a ferramenta prepara e uma pessoa conta;
     - M, manual;
     - SF, sem ferramenta;
   - onde cada item fica guardado e a referência na Bíblia.
2. `cerebro/identidade-visual.md`, `cerebro/identidade-de-conteudo.md` e `cerebro/identidade-sonora.md`: as regras gerais do canal nas 3 identidades.
3. `analises/10-formatos/*.md`: as 4 análises frame a frame por formato (43 vídeos de referência), mais `metricas-por-formato.json` e
   `grupos.json` (quais vídeos em cada formato).
4. `cerebro/biblia/Biblia_de_Producao_Audiovisual.md` (edição 2.4): a bíblia mãe, que fica intacta. `cerebro/biblia/kromo-lore.md` e
   `cerebro/biblia/kromo-3d.md` são exemplos de bíblia preenchida.
5. `cerebro/3d/ficha-de-planos.md`: a ficha de planos com ações reais.
6. **O código das ferramentas:**
   - `ferramentas/quadro_a_quadro.py`, `medir_movimento.py`, `medir_cores.py`, `audio_faixas.py`, `transcrever_local.py`,
     `folhas_planos.py`, `conferir_acoes.py` e `resumo_referencias.py`;
   - `analises/10-formatos/scripts/`.
7. `analises/09-referencias-roblox/ESTUDO.md` e `analises/09-referencias-roblox/reports/Ganchos validados em Shorts de Roblox.md`: o estudo
   geral e a pesquisa de ganchos.
8. `docs/recebidos/revisao-metodos-2026-12-25/02-Revisao-completa.md`: uma revisão anterior dos métodos (16 achados), para você não repetir
   o que já foi apontado e conferir se as 3 correções feitas resolveram.

## O que revisar, nesta ordem

### 1. A lista de itens está completa e na identidade certa?
- **Falta algum item** de conteúdo ou de visual que muda a identidade de um vídeo desse tipo? Pense, por exemplo:
  - no conteúdo: som, voz, atuação de voz, ponto de vista, exposição de informação, uso de texto na tela, ritmo de humor, figurantes,
    continuidade entre planos, tempo de reação;
  - no visual: proporção dos personagens, silhueta, design de figurino, iluminação por cena, grão, desfoque, efeitos, paleta por emoção.
- **Algum item está na identidade errada** pelas definições acima?
  - Os itens de fronteira estão marcados com ⚑: o desenho fica no visual e o uso no conteúdo.
  - Essa divisão faz sentido?
- **Um filme grande caberia nesta lista?** O que de cinema profissional ainda falta?
- **Há itens repetidos, vagos ou impossíveis de medir?**

### 2. O método de extração de cada item funciona?
Para cada item do catálogo:
- A ferramenta citada **mede mesmo** o que o item diz? Leia o código, não só a descrição.
- Onde o método é "leitura humana com a Bíblia" (F12): dá para tornar isso repetível, com uma ficha, uma escala ou contagem por dois
  avaliadores?
- **Os números são comparáveis entre vídeos e entre línguas?** Exemplos:
  - sílabas por segundo em inglês e em português, contadas por um contador de vogais;
  - cortes por minuto quando a câmera gira rápido com borrão;
  - a medida de legenda, que falhou com legenda amarela.
- **Há riscos de erro** já conhecidos (veja a revisão anterior) que continuam valendo?
- Proponha **testes de aceite** para os métodos que você achar frágeis.

### 3. As análises por formato estão certas?
- **A classificação dos 43 vídeos nos 4 formatos é boa?** As próprias análises dizem que alguns vídeos estão na borda: só 7 de 10 são
  desigualdade de verdade, e só 3 de 6 são comédia de verdade.
- Os 4 formatos são **a melhor divisão**? Seria melhor dividir por outra coisa (tom, mecanismo da história, público, duração), ter mais ou
  menos formatos, ou combinar formato e tom?
- **As conclusões de cada formato** se sustentam com a amostra (16, 10, 9 e 6 vídeos), ou alguma é jeito de um canal só?

### 4. As bíblias vão cumprir a função?
A função é: **guardar a identidade de cada formato e preservá-la ao longo de muitas sessões e meses**, sem perder o padrão aprovado e sem
virar uma pilha confusa.
- A Bíblia 2.4 mais uma **bíblia preenchida por formato** (perfil da parte 2, controles C4, ficha C5) é o jeito certo?
- **Seria melhor ter várias bibliotecas separadas?** Por exemplo:
  - uma biblioteca visual (personagens, expressões, cenários, materiais);
  - uma biblioteca de conteúdo (moldes, ganchos, finais);
  - uma de som;
  - uma de métricas.
  Ou uma por formato, ou uma mistura das duas?
- **Como evitar duplicação e contradição** entre o catálogo, as identidades gerais, as bíblias por formato e as skills? Proponha a hierarquia
  e quem manda em caso de conflito.
- **O que falta para a preservação funcionar:** versão, registro de mudança, testes de regressão, critério para um número mudar.

### 5. Erros, faltas e contradições nos arquivos
Liste tudo o que estiver errado, faltando ou contraditório entre os arquivos: números, nomes, caminhos, regras.

## Formato da resposta
1. **Resumo em 10 linhas:** os 5 problemas mais graves e as 3 mudanças que você faria primeiro.
2. **Tabela de achados:** nº | gravidade (crítico, grave, moderado, leve) | arquivo e trecho | o problema | a prova | a correção proposta | o
   teste de aceite.
3. **A lista de itens revisada:** a lista completa de conteúdo e de visual como você acha que deve ficar, marcando o que é novo, o que mudou
   de lugar e o que sai.
4. **A divisão recomendada:** formatos, bíblias e bibliotecas, com a hierarquia de quem manda.
5. **O que NÃO mudar,** porque já está bom.

**Regras:**
- Escreva em português do Brasil, simples.
- Diga "frame a frame" para análise de vídeo.
- Separe o que é **observado nos arquivos**, o que é **medido por você** e o que é **opinião**.
- Não reescreva os arquivos inteiros; aponte e proponha.
