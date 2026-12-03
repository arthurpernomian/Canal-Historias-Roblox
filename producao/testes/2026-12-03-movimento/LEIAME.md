# Teste de movimento do gancho (B')

Os passos 6 e 7 do tutorial da LABS (`referencias/tutorial-animacao-labs.md`):
montar a cena com a biblioteca, medir, comparar com a referência e refinar.
Pedido do usuário em 03/12/2026: "Ajuste a movimentação dos personagens...
Siga o passo a passo do vídeo, mas personalizado de acordo com o nosso
projeto". É só um teste: nunca publicar.

- **Trecho:** o gancho do vídeo 01 (36,6 s), de "Nesta cidade, quem tira zero
  vira zumbi" até "eu preciso voltar pra segunda-feira".
- **Voz:** a voz 3, a do narrador [usuário]. **Imagens e música:**
  provisórias. As imagens são as do teste do gancho
  (`producao/testes/2026-12-03-gancho/imagens/`), ainda com o meteoro e o
  zumbi com o brócolis no começo: as imagens do começo novo (a prova com zero
  em primeira pessoa) ainda não foram geradas. Músicas de Kevin MacLeod
  (incompetech.com, CC BY 4.0).

## As três versões

| Versão | Vídeo | Montagem | O que mudou |
|---|---|---|---|
| v1 | `gancho-movimento.mp4` | `montagem.json` | curvas de animação e desfoque de movimento; cada plano com a sua aproximação lenta (de 4% a 12% no plano); sem soco |
| v2 | `gancho-movimento-v2.mp4` | `montagem-v2.json` | a receita da câmera tirada da primeira medição (0,6% de zoom e 1% de pan por segundo; soco de 2,2% só em 8 acentos); cores mais vivas (`"saturacao": 1.6`); troca de expressão na palavra-chave nos planos 11 ("Duda") e 12 ("resultado") |
| v3 | `gancho-movimento-v3.mp4` | `montagem-v3.json` | a receita corrigida: 2% de zoom e 0,6% de pan por segundo e soco de 2,5% em todo corte; os cortes caem num quadro inteiro |

Para montar de novo:
`python3 -I ferramentas/montar_teste.py producao/testes/2026-12-03-movimento --json montagem-v3.json`.
As músicas são baixadas sozinhas e não ficam no repositório.

## As medidas

Tudo medido com `ferramentas/medir_movimento.py` já corrigida, do mesmo jeito
que as referências [medido em 03/12/2026]:

| | Custki "Cidade" | v1 | v2 | v3 |
|---|---|---|---|---|
| Tempo com a câmera andando | 100% | 100% | 95% | 100% |
| Planos com soco de mais de 1% | 98% | 0% | 27% | 100% |
| Soco (mediana) | 3,0% | 0,3% | 0,2% | 2,9% |
| Deriva do zoom (mediana por segundo) | 2,19% | 1,82% | 0,60% | 1,94% |
| Deriva do pan (mediana por segundo) | 0,61% | 0,56% | 1,08% | 0,85% |
| Personagens parados | 51% | 31% | 35% | 29% |
| Troca seca de pose ou expressão | 11% | 6% | 41% | 35% |
| Se mexendo boa parte do plano | 17% | 19% | 18% | 18% |
| Pequenos movimentos | 21% | 44% | 6% | 18% |

Cortes por minuto: 27,9 nas três versões (17 planos em 36,6 s), dentro da
faixa do Custki (de 25 a 34). A medição dá 34 a 36, porque conta como corte
as inserções que aparecem de uma vez (o telão, o clarão).

## O que o teste mostrou

1. **A primeira medição estava errada, e a v2 seguiu o erro.** A ferramenta
   media a câmera lenta com cerca de um quarto do valor certo. A v2 copiou
   esses números (0,6% de zoom por segundo) e saiu com a câmera mais parada
   que a v1, que já tinha 1,8%. A ferramenta foi corrigida e conferida num
   vídeo com a câmera de tamanho conhecido (erro de cerca de 1%), e as cinco
   referências foram medidas de novo (`cerebro/biblioteca/movimento.md`,
   parte 1). [medido]
2. **A v3 ficou com a câmera do Custki "Cidade":** soco de 2,9% em todo
   corte (o Custki tem 3,0%) e deriva de zoom de 1,94% por segundo (2,19%).
   [medido]
3. **O soco tinha dois defeitos no motor, já corrigidos.** Num plano que
   começa perto do zoom 1, ele sumia (a imagem não pode ficar menor que a
   tela); agora a câmera ganha a folga que falta. E o corte caía entre dois
   quadros, comendo o começo rápido do soco; agora o corte cai num quadro
   inteiro. Antes disso, a v3 media 2,0% de soco. [medido]
4. **O pan ficou um pouco acima** (0,85% contra 0,61% por segundo). Nos
   planos com o centro fora do meio, a borda da imagem segura o
   enquadramento, e a deriva do zoom empurra a vista para o lado [deduzido].
   Se o lado a lado incomodar, dá para baixar o `deriva_pan` para 0,004.
5. **Os personagens trocam mais e ficam menos parados que no Custki** (35%
   contra 11% de troca seca; 29% contra 51% parados). O gancho está cheio de
   inserções que aparecem de uma vez (telão, carimbo, X, relógio, título), e a
   medição conta cada uma como uma troca seca [deduzido]. No meio do vídeo,
   com menos inserções, deve ficar mais perto do Custki: conferir quando o
   primeiro bloco inteiro for montado.

## O que falta o usuário ver

Assistir à v3 (e, se quiser, comparar com a v2) e dizer:

- se o soco em todo corte dá ritmo ou cansa (no Custki "Cidade" é assim; no
  "Casar", do mesmo canal, quase não tem soco);
- se a aproximação lenta deixa a imagem viva sem enjoar.

Enquanto o usuário não aprovar, a receita é [proposta].
