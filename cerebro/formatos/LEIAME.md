# Formatos de história: como escolher e em que ordem carregar (26/12/2026)

[usuário, 26/12/2026]: "cada estilo de vídeo que criarmos terá uma skill diferente. E cada skill vai ter uma identidade de conteudo e
identidade visual"; "por enquanto vamos começar fazendo no estilo terror com virada. Não exclua os outros tipos de história"; e, ao mandar a
revisão (`docs/recebidos/revisao-identidades-2026-12-26/`): "Para as novas skills vamos usar esse arquivo. pode preencher e fazer elas".

## As 4 skills

| Skill | Estado | Mecanismo principal (o que segura a história) |
|---|---|---|
| `.claude/skills/terror-com-virada/` | **em uso (piloto)** [usuário] | uma regra que castiga; a resolução deixa de funcionar se a regra e o castigo somem |
| `.claude/skills/desigualdade-heroi-excecao/` | guardada | o tratamento desigual e o herói que é a exceção |
| `.claude/skills/aventura-sobrevivencia/` | guardada | um perigo físico que é preciso atravessar |
| `.claude/skills/comedia-meme/` | guardada | a quebra de expectativa cômica |
| `cerebro/biblia/kromo-lore.md` | separada, sem mudança [usuário] | fábula de humor com os 8 passos; não é carregada por nenhuma destas skills |

**Guardada** quer dizer: a skill existe, preenchida, mas não se produz vídeo com ela sem o usuário pedir.

## Como escolher o formato de uma história (proposta da revisão, P)

1. **Tire o obstáculo da história na cabeça.** Se o final deixa de funcionar quando somem a regra e o castigo: terror com virada. Se
   depende do tratamento desigual e da exceção: desigualdade. Se depende de vencer um perigo físico: aventura. Se a recompensa é a quebra
   cômica: comédia.
2. **Um formato principal por história.** Se dois sustentam o final, anote o segundo na ficha do episódio e deixe a dúvida escrita.
3. **Uma história fora dos quatro fica sem formato** até o usuário decidir. Um 5º formato só nasce se o mecanismo voltar em histórias
   diferentes e precisar de escolhas próprias.
4. **Tom, público, duração, idioma e plataforma são campos à parte**: uma aventura engraçada continua sendo aventura.

## Ordem de autoridade (quem manda quando duas regras brigam)

| Ordem | Fonte | O que faz |
|---|---|---|
| 1 | **Decisão do usuário**, com data e palavras (`DECISOES.md`, `CLAUDE.md`) | O que foi aprovado, proibido, guardado ou deixado em teste. Se duas decisões se contradizem, para só aquele ponto e pergunta. |
| 2 | **As 3 identidades gerais**: visual (`cerebro/identidade-visual.md`), conteúdo, parte 1 (`cerebro/identidade-de-conteudo.md`) e sonora (`cerebro/identidade-sonora.md`) | Cada regra tem um endereço só. Referência mais antiga ou exemplo de concorrente não muda uma decisão vigente. |
| 3 | **A Bíblia do formato** (`.claude/skills/<formato>/biblia-do-formato.md`) | Junta as 3 identidades para aquele formato, diz o que pode variar, dá exemplos, contraexemplos e o teste de aceite. Só troca uma regra geral com exceção escrita e aprovada. |
| 4 | **A ficha do episódio** (`roteiros/<pasta>/planos.md` no modelo de `cerebro/3d/ficha-de-planos.md`) | Roteiro, ação, contato, contagem, tempos, música e versão de cada coisa. Uma solução de um episódio não vira regra sozinha. |
| 5 | **A rotina de conferência** (a parte "Antes de entregar" de cada `SKILL.md`) | Busca os valores acima, confere e registra o que foi usado. Se faltar algo, marca pendência e não libera. |

O catálogo (`cerebro/catalogo-de-identidade.md`) é o dicionário das medidas. As análises (`analises/`) são evidência. **Nenhum dos dois
aprova sozinho uma escolha de arte.**

## Os 3 estados de cada número

Toda regra com número diz de onde ele veio:
- **[usuário]**: escolhido pelo usuário. É regra.
- **[medido em X]**: medido num recorte de referências. É **referência**, não meta. Sempre com o recorte, porque muda quando se tira um
  canal (achado R29): no terror, 29,6 cortes por minuto com o Baseplate e 17,0 sem ele.
- **[hipótese]**: ideia sobre o que dá retenção. Só vira regra com teste: métrica, janela, público e melhora mínima escritos antes de
  postar (achado R10). Um vídeo só não prova causa.

## O manifesto da sessão (para trocar de sessão sem perder nada)

Ao começar um episódio, criar `roteiros/<pasta>/manifesto.md` com:

```
Data: 
Formato (skill): terror-com-virada | desigualdade-heroi-excecao | aventura-sobrevivencia | comedia-meme
Versões: identidade-visual.md @ <commit> · identidade-de-conteudo.md @ <commit> · identidade-sonora.md @ <commit> · biblia-do-formato.md @ <commit>
Voz: <nome e ID> · modelo <id do modelo de voz efetivamente usado>
Música: <faixa> · origem · permissão/licença · resultado da verificação de direitos no Studio
Mapa de som: <caminho> · configuração efetiva impressa pelo mixar_som.py
Última decisão do usuário: 
Pendências: 
Último teste aprovado: 
Próximo passo: 
```

O `<commit>` é o resultado de `git log -1 --format=%h -- <arquivo>`. Se, ao voltar, um arquivo tiver commit diferente do manifesto,
**ver o que mudou antes de produzir** (achado R45).

## Os achados críticos da revisão que valem para os 4 formatos

| Achado | O que era | Estado em 26/12/2026 |
|---|---|---|
| R01 | A abertura e o vídeo usavam listas diferentes de cortes | **aberto**. Até corrigir, "cortes nos 3 primeiros segundos" das análises é **só referência**, não meta. |
| R02 | O detector confunde descontinuidade com troca de plano | **aberto**. Corte medido é **candidato**; o número final de cortes de uma referência sai da revisão humana frame a frame. |
| R03 | O `conferir_acoes.py` não lia o arquivo do transcritor e tirava 1 frame por ação | **corrigido** (versão 2: lê os dois formatos, 6 frames por momento, nada descartado; `ferramentas/test_conferir_acoes.py`). |
| R04 | O `mixar_som.py` aceitava +0,9 dBTP com teto de −1 | **corrigido**: mede o arquivo final e abaixa até ficar ≤ −1 dBTP, dizendo quanto saiu do alvo de volume. |
| R05 | Uma música com dono derruba um Short inteiro | **regra de processo**: cada entrega registra música, origem, permissão e o resultado da verificação; reivindicação ativa num Short de mais de 1 min = **não libera**. |
| R24 | O mixador tinha valores próprios diferentes do padrão B | **corrigido**: mostra a configuração e para se o mapa não disser `musica_db`, `duck_db`, `efeitos_db` e `lufs_final`. |

A lista completa (46 achados) e o catálogo revisado estão em `docs/recebidos/revisao-identidades-2026-12-26/`.
