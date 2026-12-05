# Manual de produção de vídeos do canal

Feito em 05/12/2026 a partir do PDF do usuário "Bases_Criação_Canal_do_0"
(`docs/recebidos/Bases_Criacao_Canal_do_0.pdf`): "Preencha com as
informações que já temos e adicione no nosso manual de produção de vídeos".

O PDF tem 4 prompts: dois montam a base do canal uma vez (1A, o Guia Visual,
e 2A, o Manual de Roteiro) e dois rodam a cada vídeo (2B, o roteiro, e
depois 1B, o plano de edição). Aqui estão os 4, com os campos preenchidos
com o que o projeto já decidiu, e os resultados que já temos: o Guia Visual
e o Manual de Roteiro, um para os vídeos longos e outro para os Shorts
("Shorts tem que ser analisado como shorts", 05/12/2026).

Marcas: **[usuário]** o usuário decidiu; **[medido]** ou **[observado]**;
**[proposta]** espera resposta; **[minha escolha]**.

## Índice

1. Como o manual se liga ao resto do projeto
2. Os campos dos prompts, preenchidos
3. Guia Visual: vídeos longos (resultado do 1A)
4. Guia Visual: Shorts
5. Manual de Roteiro: vídeos longos (resultado do 2A)
6. Manual de Roteiro: Shorts
7. O caminho de cada vídeo (2B e 1B, no nosso jeito)
8. Os 4 prompts do PDF, preenchidos, para colar numa IA

## 1. Como o manual se liga ao resto do projeto

- **Aqui, o Claude faz os papéis dos 4 prompts**, nas sessões do projeto:
  as regras ficam em `cerebro/` e as skills `cerebro-do-canal` (ideia nova,
  base, roteiro, prompts) e `recriar-animacao` (cenas, movimento, montagem)
  seguem este manual. Os prompts da parte 8 servem para usar outra IA, se o
  usuário quiser.
- **O que o PDF pede e onde já está no projeto:**

| O PDF pede | Onde está |
|---|---|
| Etapa 1 do 1A: o método do vídeo da LABS | `referencias/tutorial-animacao-labs.md` e a skill `recriar-animacao` |
| Etapa 2 do 1A: a decupagem plano a plano | `analises/*/planos.csv`, `analises/*/movimento/` e a parte A de cada `analises/*/retencao.md` |
| Etapa 3 do 1A: os padrões (ritmo, paleta, movimento, texto) | `cerebro/biblioteca/movimento.md`, `cerebro/biblioteca/estilo.md`, `cerebro/modelo/alvos.json` |
| Etapa 4 do 1A: o Guia Visual | parte 3 (longos) e parte 4 (Shorts) |
| Etapa 5 do 1A: o teste | o vídeo modelo aprovado (`producao/testes/2026-12-03-primeiro-minuto/`) |
| 1B: o plano de edição cena a cena | `producao/video-01/cenas/*.jsonl` e os `montagem.json` |
| Etapas 1 e 2 do 2A: técnicas e "por que A funciona" | `cerebro/retencao.md` e `analises/*/retencao.md` |
| Etapa 3 do 2A: o modelo de roteiro | o esqueleto do C (`analises/01-custki-cidade-proibido-cobrir-o-rosto/C.md`, item 4) |
| Etapa 4 do 2A: o Manual de Roteiro | parte 5 (longos) e parte 6 (Shorts) |
| 2B: o roteiro de cada vídeo | `roteiros/NN-nome/historia.md` (base) e `roteiro.md` (narração) |

## 2. Os campos dos prompts, preenchidos

| Campo do PDF | O que o projeto já decidiu |
|---|---|
| Canal (tema e nicho) | Histórias animadas, inventadas e divertidas, no visual do Roblox, contadas pelo avatar do canal, o **Kromo**, em primeira pessoa [usuário]. Qualquer tema (escola, terror de brincadeira, curiosidade, mistério, aventura, magia, espaço, games) no mesmo estilo [usuário] |
| Público | Brasil, crianças e jovens, mais meninos [usuário]. Uma criança de 8 anos pode ver tudo (sem sangue, armas, palavrão ou susto de verdade) |
| Formato dos longos | Horizontal 16:9, 1920 × 1080, 30 quadros por segundo; uns 25 min; 3 por semana [usuário] |
| Formato dos Shorts | Em pé 9:16, 1080 × 1920; de 2 a 3 min (120 a 180 s) [usuário]; imagens próprias, nunca as do longo [usuário] |
| Tom | Extrovertido, bem-humorado, conversando com quem assiste ("você"); humor em todo bloco; crush de leve, sem beijo [usuário] |
| Ferramentas | Imagens: o usuário gera no ChatGPT com os prompts que o Claude escreve [usuário]. Voz: ElevenLabs, a voz 3 ("Kromo - narrador (voz 3)"), tratamento E [usuário]. Montagem: os scripts do projeto (`ferramentas/montar_teste.py`), sem editor manual. Música provisória de Kevin MacLeod (CC BY 4.0) e efeitos provisórios do Mixkit |
| Nada de | OpenArt (evitar), imagens feitas por código (descartadas), imagens pela ElevenLabs, créditos da ElevenLabs fora da narração, texto dentro das imagens [usuário] |
| Vídeos de referência bons | Custki: "Nesta Cidade É Proibido Cobrir o Rosto" e "Fui OBRIGADO a me CASAR com a GAROTA MAIS FEIA"; MSA: "No one has seen my real face" e "I'm A secret Star"; Tenkai Manhwa: "Renasci como um Tigre Gordo"; 63 Shorts de história do Custki. Todos no Drive do usuário. Deles, só números e jeitos de fazer [usuário] |
| Vídeos ruins | Ainda não temos (o canal não foi criado). Os testes descartados estão em `docs/PROXIMA_SESSAO.md`, parte 3 |
| Tutorial do método | O vídeo da LABS ("Esqueça CLAUDE: essa IA cria qualquer estilo de vídeo"), resumido em `referencias/tutorial-animacao-labs.md` |

<!-- As partes 3 a 8 entram quando a análise de retenção dos vídeos do Drive terminar. -->
