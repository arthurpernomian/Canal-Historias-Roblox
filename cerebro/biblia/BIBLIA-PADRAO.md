# A bíblia de produção audiovisual do canal (padrão desde 26/12/2026)

[usuário, 26/12/2026]: "deixe essa como a nossa nova bíblia de produção audiovisual. use como padrão nosso a partir de agora. sempre que for
analisar um video referencia... qualquer coisa relacionada a produção audiovisual".

**"Essa" é a revisão das identidades** (`Kromo-Revisao-Identidades.zip`), guardada inteira em
`docs/recebidos/revisao-identidades-2026-12-26/`:
- `Revisao.md`: o texto (resumo, evidência, 46 achados, catálogo revisado, divisão por formato, onde guardar, o que preencher, avaliação
  humana repetível, o que não mudar);
- `00-Abrir.html`: o mesmo texto em página;
- `01-Achados.csv` a `10-Ficha.csv`: achados, catálogo revisado, vídeos, marcações, reprodução, cortes inseridos, som final, comparação
  F1 x F2, posições dos cortes e a ficha de avaliação humana.

## Como ela convive com a Bíblia 2.4

A própria revisão manda **preservar a Bíblia 2.4** (`Biblia_de_Producao_Audiovisual.md`, nesta pasta) e as definições do usuário. Então:
- **A revisão é o padrão de método e de conferência:** como analisar, como medir, como separar as identidades, como preencher, como conferir.
- **A 2.4 é a base que ela corrige e completa:** os 19 campos do perfil, os 40 invariantes (C3), os 15 controles (C4), as fichas de gênero
  (C5) e os Estudos A, B e D continuam valendo, lidos com as correções da revisão.
- Quando as duas divergem, vale a revisão, **menos** onde ela mesma manda manter a 2.4 ou uma decisão do usuário.

## O que fazer sempre (resumo operacional; o texto completo manda)

**Ao analisar um vídeo de referência**
1. Análise **frame a frame**, todos os frames (regra do usuário). Guardar o hash do arquivo, a versão do detector e as opções.
2. **Corte medido é candidato** (R02). O número final sai da revisão humana do trecho, em velocidade reduzida, olhando também os trechos sem
   marcação. Corte seco, transição gradual, clarão, giro e indeterminado são classes diferentes; uma transição conta uma vez.
3. **Uma lista de eventos só** (bruto, retido, validado) para todas as taxas, a abertura e o vídeo inteiro (R01). Taxa = 60 × fronteiras ÷
   segundos (R46).
4. **Janelas com início incluído e fim excluído:** "antes de 2 s" é [0, 2); "abertura de 3 s" é [0, 3) (F12). Um evento a 2,000 s falha.
5. **Separar o que se ouve do que se vê** (R08): início da voz, regra falada, prova visual e reação simultânea são colunas diferentes.
6. **Número com recorte:** todo número diz de qual grupo saiu e se muda ao tirar o canal dominante (R29). Um traço de um canal só fica
   atribuído ao canal.
7. **Medida não é atuação** (R16): movimento residual não é nota de atuação; câmera, sujeito e erro são separados.
8. **Legenda** (R17): a coluna automática mede contraste de branco na faixa, não texto; legenda se marca à mão ou com leitura validada.
9. **Cor** (R34, R35): sem máscara, a média é da imagem, não da pele ou do material; matiz com estatística circular; faixa observada não é
   alvo criativo (R36).
10. **Fala entre línguas** (R22): comparar português com português; sílabas por segundo com cuidado (o contador é aproximado).
11. **Três camadas na ficha** (R26): o que se vê, a hipótese com erro e o valor confirmado no projeto. Nada de milímetro "medido" de uma
    imagem.
12. **Folhas são triagem** (R27): ação, olhar, abertura e continuidade se conferem na sequência completa.
13. Fechar com a lista de ferramentas para recriar (regra de 15/12/2026).

**Ao produzir**
1. Carregar na ordem de autoridade (`cerebro/formatos/LEIAME.md`): decisões do usuário → identidades V, C e S → Bíblia do formato → ficha do
   episódio → rotina de conferência.
2. Cada regra tem um endereço só; visual, conteúdo e som não se misturam (exemplo de fronteira na revisão: o desenho da boca é V, a passagem
   e o tempo são C, a respiração é S, ligados pelo mesmo ID de evento).
3. **Uma linha do tempo única** para cortes, ações, palavras e eventos de som (2ª mudança da revisão).
4. **Testar um esboço animado curto e a exportação final** antes do episódio inteiro (3ª mudança).
5. Manifesto do episódio com as versões (modelo em `cerebro/formatos/LEIAME.md`).
6. Conferir ações com `ferramentas/conferir_acoes.py` (versão 2) e som com `ferramentas/mixar_som.py` (pico verdadeiro medido no arquivo
   final). Direitos registrados por entrega (R05).
7. Hipótese de desempenho só vira regra com teste definido antes de postar: métrica, janela, público e melhora mínima (R10, R11).

**Avaliação humana repetível (F12)**: ficha `10-Ficha.csv`, uma cópia por avaliador; escala 0 ausente, 1 parcial, 2 claro, ? impossível de
decidir, NA inaplicável; quantidades exatas em colunas próprias; um número errado reprova uma ação obrigatória.

## O que ela manda não mudar

As definições do usuário para visual, conteúdo e som; a Bíblia 2.4; as instruções da skill `kromo-blocos-3d`; Kromo Lore e Mundo Grande
intactas; R6 de Cinema e Kromo Ligeiro fora do padrão; o Kromo (camisa e tênis verdes, calça preta, topete verde-limão e branco, contorno só
nele), a Ana, a boca proibida, nada de sangue; a voz Killua sem acelerar; o padrão B e −11 LUFS com teto de −1 dBTP; o começo vivo, a ação
física concreta e a ficha com contato e força.

## Estado dos achados

Corrigidos em 26/12/2026: **R03** (`conferir_acoes.py` v2), **R04** e **R24** (`mixar_som.py`). Regra de processo: **R05**. Em aberto: os
outros 42 (os críticos R01 e R02, 25 graves, 14 moderados e 1 leve), listados em `01-Achados.csv`. Cada correção nova entra aqui e no `DECISOES.md`.
