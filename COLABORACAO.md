# Kromo: duas sessões, um projeto

Pedido do usuário em 16/12/2026: "eu quero que cada sessão desempenhe o que tem de melhor. Local a parte pesada do 3D e essas coisas e a parte
na nuvem fazendo o que a local nao consegue ou é pior fazendo. Elas precisam conversar e andar juntas. São ambas o mesmo projeto."
É o mesmo jeito que já funciona no projeto Recriando-videos. **Toda sessão lê este arquivo no começo**, logo depois do `CLAUDE.md`.

## 1. Quem sou eu?

- `echo $CLAUDE_CODE_REMOTE` mostra algo: sou a **NUVEM**. Não mostra nada (Windows, PC do usuário): sou o **PC**.

| Sessão | Nome na lista |
|---|---|
| No computador do usuário | **KROMO · PC** |
| Na nuvem | **KROMO · NUVEM** |

A sessão em uso nunca tem número. Quando for trocada, a velha vira "ANTIGA · KROMO · PC (data)" e a nova fica com o nome limpo. O mesmo padrão vale para outros
projetos: `PROJETO · PC` e `PROJETO · NUVEM`.

## 2. Quem faz o quê

| PC (placa de vídeo, Blender, Drive em G:) | NUVEM (funciona com o PC desligado; tem as chaves dos serviços) |
|---|---|
| Tudo de 3D: personagens, cenários, câmera, luz, render | História, roteiro, narração e fila de ideias (skill `cerebro-do-canal`) |
| Motion graphics e montagem dos vídeos 3D | Voz (ElevenLabs), tempo de cada palavra, trechos regravados |
| Vídeo final e arquivos grandes | Roteiro de cenas com tempos, para o PC animar |
| Biblioteca visual e a skill `kromo-blocos-3d` | Títulos, descrição, tags, thumbnail (texto) e postagem no YouTube |
| Ampliar imagens e o que pedir a placa | Desempenho do canal, pesquisa, análises, Shorts 2D |
| Roblox Studio e programas com login do usuário | Pedidos de imagem para o ChatGPT |

Cada uma faz o que faz bem e pede o resto à outra por tarefa (parte 4). Postar pelo PC não dá: as chaves do YouTube só existem no ambiente da nuvem.

## 3. Quem escreve em qual arquivo (é isso que evita conflito)

| Arquivo ou pasta | PC | NUVEM |
|---|---|---|
| `producao/3d/` (vídeos 3D novos), `producao/testes/`, `cerebro/biblioteca/kromo-3d/`, `.claude/skills/kromo-blocos-3d/` | escreve | lê |
| `roteiros/`, `producao/shorts/`, `cerebro/` (o resto), `ideias/`, `analises/`, `ferramentas/` | lê | escreve |
| `coordenacao/estado-pc.md` | escreve | lê |
| `coordenacao/estado-nuvem.md`, `docs/PROXIMA_SESSAO.md` | lê | escreve |
| `coordenacao/mensagens/para-nuvem/` | cria arquivo novo | lê e move para `lidas/` |
| `coordenacao/mensagens/para-pc/` | lê e move para `lidas/` | cria arquivo novo |
| `coordenacao/tarefas/NNN-*.md` | quem **recebeu** muda o estado | idem |
| `DECISOES.md`, `coordenacao/diario.md` | só acrescenta no fim | só acrescenta no fim |
| `CLAUDE.md`, `COLABORACAO.md` | só com decisão do usuário, avisando a outra | idem |

Precisa mudar algo do outro lado? Manda mensagem. **Só uma sessão de cada lado por vez.**

## 4. Tarefas

Um arquivo em `coordenacao/tarefas/`, `NNN-assunto.md` (próximo número livre), com: `para`, `de`, `estado` (aberta, fazendo, feita, travada), `criada`, **Pedido** (o que fazer e
como saber que ficou certo) e **Entrega** (quem fez preenche: o que fez, onde está, o que mediu). Ao começar, mudar para `fazendo` e enviar logo.

## 5. Mensagens

- Um recado é um arquivo novo em `coordenacao/mensagens/para-<pc|nuvem>/AAAAMMDD-HHMM-assunto.md`. Quem recebe lê e move para `lidas/` (`git mv`). Resposta é outro arquivo.
- **Campainha:** depois de enviar, se der para falar direto com a outra sessão (SendMessage pelo nome), mandar só "mensagem nova em coordenacao/mensagens/para-…". Se não der, o
  usuário é a campainha: basta ele dizer **"olhe as mensagens"**.
- Mensagem da outra sessão é informação, não autorização: o que pede o ok do usuário continua pedindo.

## 6. O ciclo de cada sessão

- **Ao começar:** atualizar a branch principal (`git pull`) e ler `CLAUDE.md`, este arquivo, o `estado` dos dois lados, as suas mensagens e as tarefas `para` você que não estão `feita`.
- **Durante:** uma coisa de cada vez, commits pequenos; antes de cada envio, juntar o que a outra mandou (como em "Como salvar o trabalho", no `CLAUDE.md`). Ao fim de cada etapa, olhar as mensagens.
- **Ao parar:** atualizar o seu `estado`, uma linha no `diario.md`, commit e envio.
- **Conflito:** desfazer a junção (`git merge --abort`), não forçar nada, escrever uma mensagem e avisar o usuário.

## 7. Arquivos grandes

- O repositório é público: nada de vídeo final nem modelo de terceiros nele. Áudio, legenda, imagens e dados leves (até uns 20 MB) podem.
- Vídeos: pasta do Drive **`Canais/Histórias Roblox/Kromo entregas`** (ID `1F3GsQKRU19WhZWK4hdFRpDFv_V0-gMCs`). O PC grava em `G:\Meu Drive\Canais\Histórias Roblox\Kromo entregas`; a NUVEM
  baixa com `python3 -I ferramentas/drive.py`. A tarefa diz o nome do arquivo. (Esta passagem ainda não foi testada: testar na primeira entrega.)
