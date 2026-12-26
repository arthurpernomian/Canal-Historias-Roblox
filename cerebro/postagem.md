> **Antes de postar vídeo 3D (regra de 25/12/2026 [usuário]):** rodar `python3 -I ferramentas/conferir_acoes.py VIDEO.mp4 roteiros/<pasta>/narracao/palavras.json PASTA` e olhar **todas** as folhas. Cada ação da narração (segurar, puxar, correr, pular...) tem que aparecer de verdade, com contato, no mesmo momento; cada quantidade ("vila", "todo mundo") com o número certo (vila = 20 a 30 pessoas ou mais). Achou erro: **não posta**, manda a lista com os tempos para o PC e avisa o usuário. Mesmo se o pedido for "posta agora", a conferência leva uns 2 minutos e vem antes.

# Como postar (vale para todo vídeo e todo Short do canal)

O usuário pediu em 05/12/2026: "Estude também SEO e técnicas para ajudar no
engajamento. Aplique sempre ao postar os vídeos" e "As que tiverem resultado
positivo use e salve como instrução para realizar sempre" [usuário]. Esta
página é essa instrução. A pesquisa completa, com os links, está em
`referencias/postagem-pesquisa-2026-12-05.md`. Os horários dos canais do nicho
estão em `referencias/dados/horarios-de-postagem-2026-12-05.txt` [medido].

Canal: **Kromoverso**, youtube.com/@kromoverso. **Não é "conteúdo para
crianças"**, igual ao Custki [usuário: "Use a mesma classificação do canal
do cutski"]. Os longos são animação para todos, com crush e humor de 11 a 15
anos. Por isso nunca escrever "para crianças" nem usar linguagem de criança
pequena.

## 1. Dias e horários [usuário: aprovados em 05/12/2026; horário de Brasília]

| O quê | Quando | Por quê |
|---|---|---|
| Vídeo longo | **terça 17h, quinta 17h, domingo 10h** | Nos 10 canais brasileiros do nicho, os longos saem das 16h às 18h (39 de 81, quase a metade) [medido]. Às 17h quem estuda de manhã já está livre e quem estuda de tarde está chegando em casa. Domingo de manhã é o melhor dia em duas pesquisas grandes (vidIQ, Buffer). Quarta é o pior dia na vidIQ |
| Short | **todo dia, 12h e 18h** (2 por dia) [usuário, 10/12/2026: "pode"] | 18h é o horário mais usado nos Shorts do nicho (15 de 56) [medido]; a Buffer acha a faixa de 18h às 21h. O das 12h pega a hora do almoço e a saída da escola da manhã [proposta aprovada]. Antes (05/12): segunda, quarta e sexta, 18h |
| Férias escolares (de 20/12 ao começo de fevereiro, e julho) | os longos às **14h** | A criança fica livre o dia todo |

- Nunca mais de 3 vídeos em 24 horas (com 2 Shorts por dia, um longo no mesmo dia chega ao limite): o YouTube pode pausar as notificações
  por 24 horas.
- Depois de uns 2 meses, trocar esta tabela pelo gráfico "Quando seus
  espectadores estão no YouTube" (YouTube Studio → Análises → Público).
- O próprio YouTube diz que a hora não muda o resultado no longo prazo. O que
  mais conta é a regularidade (o público cria o hábito) e o vídeo prender.

## 2. Como subir (o programa faz sozinho)

O programa: `python3 -I ferramentas/postar_youtube.py roteiros/PASTA/postagem.json`
(só confere; `--canal` confere também o canal do token; `--confirmar` envia,
e só se o pacote tiver `"aprovado": true`). Modelo de pacote:
`roteiros/01-zero-vira-zumbi/postagem.json`. Com `"publicar_em": "proximo"`,
ele escolhe o próximo horário aprovado livre no canal.

1. Subir como **privado com agendamento** (`publishAt`), pelo menos 2 horas
   antes da hora marcada. Assim as checagens de direitos autorais e de
   anúncios terminam antes, e o vídeo abre público na hora certa, avisando os
   inscritos.
2. Campos fixos:
   - categoria **1 (Filme e animação)**;
   - idioma **pt-BR** no texto e no áudio;
   - `selfDeclaredMadeForKids: false`;
   - `containsSyntheticMedia: false`: animação não precisa marcar; a marcação
     de IA é só para conteúdo realista;
   - `hasPaidProductPlacement: false`, mandado de propósito;
   - licença padrão, permitir incorporar.
3. Thumbnail própria (a parte 5) e a **legenda em .srt** tirada da narração
   (as palavras e os tempos já saem da montagem).
4. Pôr na playlist certa (uma por tipo de história, e uma "Shorts").
5. Confirmar com o YouTube que o vídeo ficou agendado no canal certo.

**O que o usuário faz no YouTube Studio** (a API não tem como fazer)
[usuário: "Eu mesmo mudo essas pequenas coisas no yt studio"]:
- a tela final, nos últimos 5 a 20 segundos, apontando para outro vídeo;
- fixar o comentário (eu deixo o texto pronto);
- no Short, o "vídeo relacionado" levando para o longo;
- o "Testar e comparar" com as 3 thumbnails.

## 3. Título

- **Em teste [usuário, 05/12/2026]: títulos maiores, de **até 90
  caracteres** ("Limite de 90"; o do YouTube é 100), terminando em "|
  Animação Roblox".** O `postar_youtube.py` recusa título com mais de 90. "Vamos
  testar. Use títulos com o roblox e maiores de 90 caracteres. Após o
  resultado dos vídeos analise o desempenho e salve como padrão do nosso
  conteúdo aquele que performar melhor." A regra antiga (de 45 a 60
  caracteres, sem "Roblox") fica guardada abaixo para a comparação.
- Como comparar: em cada longo, os 3 títulos (e as 3 thumbnails) no "Testar
  e comparar" do Studio; o usuário manda a foto do resultado. Entre os
  vídeos, `python3 -I ferramentas/desempenho_youtube.py KROMOVERSO` grava as
  visualizações, a retenção e os traços de cada título em
  `referencias/dados/desempenho/`. Depois de uns 6 longos públicos (ou
  antes, se a diferença for grande), o estilo que performar melhor vira o
  padrão aqui, com os números.
- **Nos Shorts [usuário, 10/12/2026: "Pode"]:** o S01 e o S04 saíram com "| Animação
  Roblox" (70 e 72 caracteres). Os próximos Shorts testam a outra regra, a da identidade
  dos Shorts (`cerebro/shorts/identidade.md`): de 3 a 6 palavras em maiúsculas, 1 emoji,
  sem "| Animação Roblox". Comparar com o `desempenho_youtube.py`; a que for melhor vira o
  padrão dos Shorts.
- Regra antiga, guardada: de 45 a 60 caracteres (o título é cortado depois
  de uns 70; nos Shorts, depois de uns 40).
- 1 ou 2 palavras em MAIÚSCULAS, no máximo 1 emoji.
- Diz a premissa mais estranha da história, sem mentir: o vídeo tem que
  entregar o que o título promete (título enganoso dá strike).
- Não repetir o texto da thumbnail. Os dois se completam.
- Regra antiga, suspensa durante o teste: sem "Roblox" no título (o vídeo
  não é gravado no Roblox, e a marca não deixa sugerir que ela apoia o canal).
- Longo: usar o "Testar e comparar" com 3 thumbnails e, se o Studio
  oferecer, 3 títulos.

## 4. Descrição

```
LINHA 1: o gancho da história, com as palavras que a criança buscaria (história, escola, zumbi, crush...)
LINHA 2: a pergunta que só o vídeo responde.

(3 a 5 linhas: a premissa, sem contar o final)

Capítulos (só nos longos, no máximo 5, sem revelar o final; o primeiro em 00:00, cada um com 10 s ou mais)

Música: "Nome", Kevin MacLeod (incompetech.com), licença CC BY 4.0 (creativecommons.org/licenses/by/4.0/)
Efeitos sonoros: Mixkit

Histórias animadas inventadas, no estilo Roblox, narradas pelo Kromo. Toda semana tem história nova.

#historia #animacao #kromoverso
```

- O crédito da música é **obrigatório** (a licença CC BY exige).
- **Hashtags:** 3, no fim. As 3 aparecem acima do título. Nunca mais de 15,
  e nenhuma que não tenha a ver com o vídeo.
- **Tags:** poucas, só a grafia certa e as erradas mais comuns ("kromo",
  "cromo", "kromoverso"). O YouTube diz que elas quase não contam.

## 5. Thumbnail

Seguir `cerebro/thumbnail.md` [proposta]. Para cada vídeo longo vão **3
versões**, para o "Testar e comparar".

## 6. Engajamento

- Pedir para curtir e se inscrever só depois de uma recompensa (uma revelação
  ou uma piada boa), curto, nunca nos primeiros 30 segundos.
- O comentário fixado: uma pergunta sobre a história ("E você, teria contado
  para a Duda?"). Eu escrevo; o usuário fixa.
- Responder e dar coração em comentários (o coração avisa quem comentou). Não
  esperar efeito no algoritmo: o efeito é na comunidade.
- Short: sempre com o "vídeo relacionado" levando para o longo do mesmo
  tema. Postar 1 a 3 Shorts parecidos na semana do longo (a vidIQ diz que
  rende mais do que o longo sozinho).
- Cada vídeo tem história e narração próprias. O YouTube corta a
  monetização de conteúdo repetitivo ou "de molde" (regra de julho de 2026).

## 7. O que NÃO fazer (mitos testados, com fonte)

| Dizem | Verdade |
|---|---|
| "Deixar não listado 30 min e depois público ajuda" | **Não ajuda.** O YouTube só começa a recomendar quando o vídeo fica público. Esperar não muda nada (Rene Ritchie, nov/2025; o FAQ do YouTube). Também não atrapalha, se for a primeira vez que o vídeo fica público. Por isso usamos o agendamento |
| "Apagar e reenviar o vídeo que foi mal" | **Faz mal:** apaga a ligação do canal com o público (Todd Beaupré). Deixar o vídeo como está, ou trocar a thumbnail |
| "A 1ª hora decide tudo" | **Mito:** conta a reação do público depois de público, sem janela de 1 hora |
| "Tags e nome do arquivo ajudam no SEO" | **Quase nada / nada** |
| "Postar todo dia faz o canal crescer" | O YouTube diz que o crescimento não depende do intervalo entre vídeos. Vale a regularidade |
| "Premiere dá impulso" | **Não:** depois da estreia vira um vídeo comum. Só vale quando houver público para o chat |
| "Marcar 'conteúdo para crianças' por segurança" | **Não:** desliga os comentários, as notificações e a tela final. Marcar errado também é problema. Seguimos o Custki |

## 8. O que eu mando ao usuário antes de cada postagem

Título, descrição, as 3 thumbnails, a data e a hora, e o comentário para
fixar. Desde 11/12/2026 eu mesmo ponho `"aprovado": true` e agendo, sem pedir ok ("Não precisa mais pedir aprovação") [usuário].

**Todo Short e todo longo sai da montagem com o pacote pronto** [usuário,
05/12/2026: "o mesmo pacote pronto para cada Short e cada vídeo longo - Ok"]:
um `postagem.json` na pasta do roteiro, no modelo de
`roteiros/01-zero-vira-zumbi/postagem.json` (Short com `"tipo": "short"`),
com `"aprovado": false` até o ok do usuário.

**Conferência semanal automática** [usuário, 05/12/2026]: toda segunda às
7h47 (Brasília), uma tarefa agendada abre uma sessão nova, roda o
`desempenho_youtube.py` nos canais com `YT_TOKEN_*`, grava o resumo em
`referencias/dados/desempenho/` e avisa no celular. Só lê; nunca posta.
