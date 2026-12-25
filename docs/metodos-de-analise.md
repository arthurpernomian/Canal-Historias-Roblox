# Os métodos que usamos para analisar identidade de conteúdo e identidade visual

Pacote montado em 25/12/2026 pela KROMO · NUVEM, a pedido do usuário: "mande os arquivos dos métodos que usamos para conseguir analisar a identidade de conteudo e identidade visual. Junto um texto dizendo qual o objetivo de cada método".

**Identidade de conteúdo** é como a história é contada: gancho, estrutura, ritmo, narração e som.
**Identidade visual** é como a imagem é: personagens, cenário, luz, câmera, cortes e cores.

Os métodos se encaixam numa ordem: o **1** diz o que queremos (sair do vídeo pronto e chegar à receita); o **2** é a lista do que observar; do **5** ao **10** estão as medições; o **3** e o **4** mostram como fica preenchido; do **11** ao **13** estão os usos no dia a dia.

---

## 01 · Método B → C (engenharia reversa)
**Objetivo:** partir de um vídeo pronto (B) e reconstruir a "base de produção" (C) que permite fazer um vídeo equivalente no mesmo estilo, estrutura, ritmo e qualidade, **sem copiar** história, falas, personagens, arte, música ou voz. A prova de que C está completa é um trecho de teste (B') ficar equivalente ao mesmo trecho do original. Se não ficar, o erro está em C.
**Serve para:** conteúdo e visual. É o método "mãe": os outros são ferramentas dele.

## 02 · Bíblia de produção audiovisual (edição 2.4)
**Objetivo:** ser a lista completa e fixa do que olhar em qualquer vídeo: história, roteiro, processo, imagem e som. Tem os estudos A, B, C e D: levantar a referência, analisar o áudio, separar o que é fixo do que muda, e o método de produção. Veio de outro projeto do usuário e fica **intacta**. As análises preenchem cópias dela.
**Serve para:** conteúdo e visual. É o "questionário" que garante que nenhuma parte fica sem análise.

## 03 · Bíblia preenchida: identidade de conteúdo "Kromo Lore"
**Objetivo:** mostrar a Bíblia preenchida com os dados do Lore Maxing e do Its Guest, virando uma identidade de conteúdo nossa: a primeira frase é a regra do mundo, depois as consequências, o segredo e a reviravolta. O foco é o roteiro e o áudio, porque, como o usuário disse, "o que faz viralizar é a história e o audio".
**Serve para:** conteúdo. É o modelo de como uma análise vira identidade de conteúdo.

## 04 · Bíblia adaptada: identidade visual 3D
**Objetivo:** preencher a parte da Bíblia que cada produção define, com os números medidos quadro a quadro no Ryex e no Custki: duração dos planos, câmera, luz, cores e som. Virou a base das identidades 3D. Nada do que já estava aprovado foi substituído.
**Serve para:** visual (e ritmo). É o modelo de como uma análise vira identidade visual.

## 05 · Análise quadro a quadro (Ryex e Custki)
**Objetivo:** medir por código **todos os quadros** de cada vídeo de referência, sem pular nenhum: onde estão os cortes, quanto a câmera anda, dá zoom ou gira, quanto os personagens se mexem, o brilho e as cores. O áudio é separado em voz, música e efeitos, com o volume de cada um quadro a quadro e a fala com tempo. Os vídeos são lidos direto do Drive, sem copiar para o computador.
**Arquivos:** `LEIAME.md` (o que foi feito e o resultado), `medir_todos.sh` e `audio_todos.sh` (os comandos), `quadro_a_quadro.py`, `audio_faixas.py` e `resumo_referencias.py` (as ferramentas).
**Serve para:** visual (cortes, câmera, cor) e conteúdo (ritmo da fala, música, efeitos). É a parte "medida": troca a opinião por números.

## 06 · Comparar a referência com os nossos vídeos
**Objetivo:** passar as referências e os nossos vídeos (S09 e S10) pelo mesmo método e mostrar, lado a lado, **o que está diferente**. Nasceu quando os nossos vídeos não foram bem: "me fale o que está diferente das nossas produçoes atuais". O resultado foram as mudanças que viraram a Kromo Lore.
**Serve para:** conteúdo e visual. É o método de diagnóstico: por que o nosso vai pior.

## 07 · Os 3 Cs dos Shorts (Custki)
**Objetivo:** desmontar 63 Shorts de história do Custki e achar o padrão de um Short que funciona: a estrutura dos "3 Cs", a duração, o gancho, onde entram as reviravoltas e o final. Regra do usuário: "Estude shorts como shorts e vídeo longo como vídeo longo". O `retencao-shorts.md` liga essa estrutura à retenção.
**Serve para:** conteúdo (Shorts).

## 08 · Retenção
**Objetivo:** entender como a referência prende a atenção, cria curiosidade e segura o espectador até o fim, e virar regras que valem em todo vídeo nosso ("Use essas informações sempre nos nossos vídeos").
**Serve para:** conteúdo.

## 09 · Medir o visual e virar receita 3D (Ryex)
**Objetivo:** medir os Shorts do Ryex (câmera, cortes, cores, luz) e transformar as medidas numa **receita prática no Blender**: o que ajustar, com quais números. O `LEIAME.md` é a análise e o `receita-3d.md` é a receita.
**Serve para:** visual. É o caminho da medida até o "como fazer".

## 10 · Recriar animação (movimento e câmera)
**Objetivo:** não pedir para a IA "fazer igual", porque sai clichê. O estilo de movimento é **medido**, guardado numa biblioteca e validado pelo usuário. Toda dúvida volta para a referência original, nunca para a nossa cópia. `medir_movimento.py` mede câmera e movimento por plano, `movimento.py` guarda as curvas de animação e `medir_cores.py` mede a paleta.
**Serve para:** visual (movimento, câmera, cores).

## 11 · Manual de produção
**Objetivo:** juntar, num manual só, o Guia Visual e o Manual de Roteiro do canal, a partir do PDF "Bases_Criação_Canal_do_0" do usuário: o que vale sempre e o que se faz a cada vídeo.
**Serve para:** conteúdo e visual. É o resumo prático para produzir.
**Atenção:** é de 05/12, da época do 2D. As regras de imagem do ChatGPT dele não valem mais.

## 12 · Cérebro do canal
**Objetivo:** transformar qualquer ideia nova numa ficha completa no estilo do canal, passando pelas regras fixas, pelo tema e pela história.
**Serve para:** conteúdo.
**Atenção:** a parte de prompt de imagem ficou só como histórico, porque o 2D foi apagado.

## 13 · Emoção Dirigida (thumbnail)
**Objetivo:** montar a capa a partir da **emoção** que ela tem que causar, como medo divertido, curiosidade ou vergonha engraçada, usando 8 alavancas. Está em teste e não substitui o padrão.
**Serve para:** identidade de thumbnail.

## 14 · Ferramentas de apoio
- `transcrever.py`: transcreve a fala com tempo de cada palavra e separação de vozes (ElevenLabs).
- `frases_planos.py`: junta a fala com os cortes, mostrando o que é dito em cada plano.
- `medir_voz.py`: mede a expressividade da narração, palavra por palavra.
- `roteiro_medir.py`: mede um roteiro nosso (palavras por minuto, cortes, falas, efeitos) para comparar com a referência.
- `detalhes.py` e `resumo.py`: números públicos de um vídeo ou canal (visualizações, duração, frequência, comentários mais curtidos).

---

### Onde cada coisa mora no repositório
Os arquivos deste pacote são cópias. Os originais continuam nos mesmos lugares: `docs/`, `cerebro/biblia/`, `cerebro/3d/`, `analises/03`, `analises/06`, `analises/07`, `analises/08-loremaxing-itsguest/`, `.claude/skills/` e `ferramentas/`.
