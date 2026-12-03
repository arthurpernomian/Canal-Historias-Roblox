# Biblioteca do canal

Tudo o que um vídeo novo reaproveita: o movimento, o estilo, os temas, os
personagens, as expressões, os cenários, os objetos e as cores, medidos nos
vídeos de referência e validados pelo usuário. Veio do tutorial de animação
que o usuário mandou seguir em 03/12/2026
(`referencias/tutorial-animacao-labs.md`): cada vídeo novo pega daqui em vez
de criar do zero, gasta menos e o estilo não muda. Faz parte do cérebro do
canal (`cerebro/LEIAME.md`).

## A regra

**Antes de escrever um prompt ou montar uma cena, confira a biblioteca e siga
o estilo que foi validado.** Para uma ideia nova, a skill `cerebro-do-canal`;
para montar e medir, a skill `recriar-animacao`.

- Siga sempre a referência original medida (os vídeos dos canais de
  referência), nunca uma cópia da cópia: refazer em cima do que já foi refeito
  vai piorando.
- Não copiar: daqui só saem números e jeitos de fazer. História, falas,
  personagens, arte, música e voz dos canais de referência nunca entram.
- O que está marcado [proposta] ainda espera o usuário. Só o que ele aprova
  vendo um vídeo vira [validado].

## O que tem aqui

| Arquivo | O quê |
|---|---|
| `biblioteca.json` | O índice: cada item com um id que não muda (o que vai no `montagem.json` e nos pedidos) e o status: "pronto" (a imagem existe), "provisorio" (existe, mas precisa ser refeita ou aprovada; a nota diz por quê) ou "falta" (com o pedido para o ChatGPT) |
| `biblioteca-visual.html` | A biblioteca visual. Abre no navegador (a página procura as imagens em `cerebro/assets/` e aqui do lado). Abas: começar, temas, montar prompt, montar personagem, montar cena (com a prévia animada e o plano em JSON), Kromo, personagens, cenários, objetos e materiais, movimentos, planos-tipo, curvas e cores |
| `pranchas/` | A biblioteca em 8 imagens, com o id de cada item embaixo, para a IA olhar |
| `movimento.md` | As referências medidas, o que se repete e o que muda, a receita da câmera e dos personagens, as curvas e quando usar cada uma, o que o motor faz e o que ainda não faz |
| `estilo.md` | O jeito de montar (personagem recortado por cima do cenário vazio), personagens, expressões, cenários e cores |
| `catalogo/movimentos.mp4` | Cada movimento do motor, com o nome e o pedaço do `montagem.json` que o produz |

**A página publicada** (para abrir no celular ou mandar para alguém):
https://claude.ai/artifact/KY919mLPwW5QYSrce9oRTp. Em 03/12/2026, qualquer
pessoa com o link abre a página; o usuário muda isso no menu Compartilhar
dela.

## Quando atualizar

Depois de qualquer mudança abaixo, refaça o que sai por script e rode o teste:

```
python3 -I ferramentas/pranchas.py
python3 -I ferramentas/biblioteca_visual.py
python3 -I -m pytest -q ferramentas/test_cerebro.py
```

- **Chegaram imagens novas do Kromo** (expressões, poses, a versão zumbi):
  salve em `producao/avatar/oficial/`, acrescente a folha no `FOLHAS` do
  `ferramentas/avatar_pecas.py`, rode
  `python3 -I ferramentas/cerebro_assets.py kromo` e troque o status na
  `biblioteca.json` para "pronto".
- **Chegou um cenário novo:**
  `python3 -I ferramentas/cerebro_assets.py cenario IMAGEM --nome NOME` e um
  item novo em `biblioteca.json`, parte `cenarios`.
- **Chegou a folha de um personagem de um vídeo** (com fundo transparente):
  acrescente a folha no `FOLHAS` do `ferramentas/avatar_pecas.py`, rode
  `python3 -I ferramentas/cerebro_assets.py personagem IMAGEM --nome NOME` e
  ponha o caminho no "arquivo" do personagem na `biblioteca.json`.
- **O usuário aprovou lugares ou pessoas novos, gerados no ChatGPT:** troque
  as imagens de `ferramentas/referencia_cenarios.py` (listas `EM_CIMA` e
  `EMBAIXO`), rode o script e peça ao usuário para subir a
  `cerebro/chatgpt/referencias/04-cenarios-e-figurantes.jpg` de novo no
  projeto do ChatGPT.
- **Chegou um vídeo de referência novo:** meça (skill `recriar-animacao`,
  parte "Referência nova"), salve em `analises/`, ponha a coluna nova na
  tabela de `movimento.md` e veja se muda o que se repete. Mudar a receita é
  decisão do usuário.
- **O motor ganhou um movimento novo:** acrescente em `movimento.md` (parte 5)
  e na `biblioteca.json`, e refaça o catálogo:
  `python3 -I ferramentas/catalogo_movimentos.py cerebro/biblioteca/catalogo/movimentos.mp4`.
- **O usuário aprovou ou reprovou um teste:** marque [validado] ou corrija, com
  a data.
- **A página publicada:** gere a cópia com
  `python3 -I ferramentas/biblioteca_visual.py --assets assets --saida PASTA/biblioteca-visual.html`
  e publique de novo no mesmo endereço, com os arquivos ao lado: `assets/`
  (de `cerebro/assets/`), `pranchas/` e `catalogo/`.
