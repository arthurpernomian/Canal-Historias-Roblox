# Short 01 (trailer): "NÃO TIRE ZERO AQUI 😭"

Criado em 04/12/2026. É um Short do tipo trailer, feito a partir do gancho do vídeo 01, "Nesta CIDADE, quem tira
ZERO vira ZUMBI". Pedido do usuário: "Crie shorts como trailer". Status: [proposta], esperando o usuário aprovar.

- **O que é:** as 17 primeiras linhas do vídeo modelo (o gancho), em pé (1080 x 1920), com 50 s. Termina no
  "eu preciso voltar pra segunda-feira", que chama para o vídeo longo.
- **Receita:** `cerebro/modelo/montagem-short.json` [proposta]. É a receita do canal, com estas mudanças:
  - o vídeo fica em pé;
  - cada plano é um recorte 9:16 da imagem, e o "foco" diz onde fica o recorte;
  - a legenda fica a 72% da altura;
  - o pan anda 0,0019, que dá os mesmos 0,6% da largura da tela por segundo do modelo.
- **Sem gasto novo:** usa a narração e as imagens do vídeo modelo e não gastou créditos.
- **Conferência:** `conferencia.txt` [medido]. Passou em todas as regras. O personagem se mexe em 14% dos planos;
  a meta é 15%.
- **Montar de novo:** `python3 -I ../../../ferramentas/montar_teste.py .` (rodar nesta pasta). O mp4 não vai para
  o repositório.
- **Para publicar** [proposta]: o título é "NÃO TIRE ZERO AQUI 😭". Na descrição e no comentário fixado, vai o
  link do vídeo 01 quando ele sair.

## Reprovado (04/12/2026)

"O seu shorts teste não ficou bom. A imagem ficou distorcida." [usuário]. Cada quadro era um pedaço estreito da
imagem deitada, ampliado umas 3 vezes [observado]. Regra nova: cada Short tem as próprias imagens, feitas em pé.
