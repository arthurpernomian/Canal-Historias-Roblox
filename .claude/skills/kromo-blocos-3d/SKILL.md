---
name: kromo-blocos-3d
description: Use when criar, animar, ajustar, renderizar ou revisar vídeo do Kromo em 3D com bonecos de blocos no Blender (a cena do armário e as próximas), incluindo personagem novo, cabelo, roupa, rosto, expressão, boca, câmera, transição, luz, textura, cenário, motion graphics, colisão, prévia ou versão final. Não vale para os Shorts 2D nem para bonecos 2D recortados.
---

# Kromo em blocos 3D: o padrão aprovado

**Referência fixa:** a versão 2 da cena do armário (16/12/2026; "Está ótimo o vídeo criado" [usuário]). Vídeo novo mantém este visual. Mudança só com
pedido do usuário, registrada aqui e no `DECISOES.md` no mesmo dia.

Código: `producao/testes/2026-12-16-bonecos-blocos/` (chamada aqui de PASTA). Quadros de exemplo: `cena-viva-quadros.jpg`. Histórico: `LEIAME.md` da PASTA.

**Biblioteca visual:** `cerebro/biblioteca/kromo-3d/index.html` (página: https://claude.ai/artifact/HfGLUW5KK79wc3vFNJgFES). Olhar antes de planejar: tem cada personagem, as 17 expressões, os 19 planos, os
movimentos em clipe, materiais, luz e cores. O usuário copia os nomes de lá para pedir. Mudou um personagem, rosto ou tecido: rodar `biblioteca_fotos.py`, trocar as
imagens, juntar com `juntar.py` e republicar na mesma página.

## Regras do usuário (não quebrar)

- **Kromo:** corpo de blocos clássico, camisa e tênis verdes, calça preta, cabelo metade verde-limão (direita dele) e metade branco, em **topete para
  cima** (`estilos.topete`), rosto modelo 1 (`classico`/`classica`).
- **Contorno preto forte só no Kromo.** Todo o resto (cabelo mecha por mecha, tecido, relevo, sombra) vale também para os secundários.
- **Cabelo e camiseta do Kromo são só dele** (16/12/2026): nenhum outro personagem usa o topete (`estilos.topete` ou `estilos._a` em qualquer cor) nem camiseta verde. Cabelos prontos para
  os outros em `producao/3d/s09-ilha/gente.py`: `espetado`, `de_lado`, `tigela`, `cabelo_liso_curto`; testar em foto (`retratos.py`) e variar.
- **Boca proibida:** a de anime, vermelha, em V, com um dentinho só ("Eu não quero boca assim nunca").
- **Mulher não é bloco largo:** corpo fino, cabeça menor e rosto próprio (`menina.afina()`, rosto `suave`/`suave`). A parceira do Kromo é a
  **Ana**, de cabelo marrom (`menina.ana`); só na cena do armário o nome interno dela continua `nina`.
- **Roupa por cima de roupa tem volume:** peça de verdade, com borda e sombra, nunca só pintada (`elenco.peca`).
- **Cabelo fluido:** mechas vizinhas no mesmo rumo, mudando aos poucos. Nada de sorteio mecha a mecha, volume demais, buraco no alto ou contorno quadrado.
- **Todo personagem é bonito e bem vestido** ("quero sempre personagens bonitos e com roupas bonitas", 17/12/2026): nada de camiseta lisa com calça. Meninas: uniforme de
  `s10-labirinto/gente10.py` (`aluna`: manga fofa, colete de losangos, laço, saia de pregas, meia-calça) ou algo do mesmo nível; meninos: `jaqueta` de time. Barriga e pernas cobertas.
- **Roupa no estilo de avatar real do Roblox** (25/12/2026: "use modelos e estilos de bonecos que as pessoas estão usando ou jogam no roblox da vida real. use isso como regra"): streetwear largo, camadas, moletom
  oversized, cargo ou jeans largo, tênis grosso, corrente, fone no pescoço, jersey, e-boy/grunge, soft boy. Nunca camiseta e calça genéricas. Dizer o estilo escolhido na foto de aprovação.
- **Cabelo natural em todos, não só no Kromo** ("Todas as mudanças que usamos para deixar o cabelo do kromo natural use nos outros bonecos"): camadas de mechas largas, 2 ou 3 lascas em cada `tufo`,
  vizinhas no mesmo rumo, franja própria e nuca em camadas (`estilos._costas`). Prontos: `curto` (menino) e `liso_franja` (menina). Mecha solta sem lascas fica estranha.
- **Sequestradores do Labirinto: estilo máfia** (terno risca de giz, gravata, sobretudo, luvas, chapéu por cima do capuz cinza, óculos de lentes vermelhas). Manto rasgado foi recusado: "está parecendo ceifadores". Mão é o bloco normal, sem dedos.
- Prioridade: expressão facial extrema, movimento fluido, câmera que anda, ângulo com intenção, transição no ponto certo.
- Ninguém atravessa porta, parede ou outro boneco. Nada de texto nem marca em cartaz ou roupa. Sem gastar Robux nem dinheiro.

## Peças prontas

| Arquivo | O que faz |
|---|---|
| `blocos.py` | Corpo e personagens: `kromo`, `nina` (a antiga), `gervasio`, `professora` |
| `menina.py` | A menina; `afina()` para outras mulheres; `_segue_corpo()` para cabelo comprido |
| `elenco.py`, `tecidos.py` | Cabelos e roupas com volume; trama e relevo por cor de tecido |
| `estilos.py` | `Malha` (mecha e tufo), `topete` |
| `rosto_vivo.py` | Expressões feitas de números (`POSES`), modelos de olhos e boca, piscar, olhar, fala pelo volume da voz |
| `texturas.py`, `acabamento.py` | Material de cada objeto; luz, poeira, objetos de cena, cor. A lista do que é profissional: `ACABAMENTO.md` |
| `cena_armario.py` | Caminhos, porta, ventilação e o conferidor de colisão |
| `cena_viva.py` | Gestos, caras, câmera e transições desta história |
| `grafismos.py` | Motion graphics, som das transições e montagem |

## Receita

**Corpo:** gestos por tempo em `GESTOS`, passados por uma mola (o braço atrasa, passa do ponto e volta). Todo susto tem antecipação: encolhe uns 0,15 s e
depois estoura, com pulo (`PULOS`). Com medo, treme.

**Rosto:** uma expressão por ideia da fala (`CARAS`), trocada na palavra-chave, com passagem elástica de 0,16 a 0,26 s. Nunca deixar a cara parada: pisca e
olha para os lados.

**Câmera:** um plano por ideia (`PLANOS`); foram 19 em 29 s, perto do 1,4 s medido no Ryex. Cada plano tem ângulo próprio, um pouco inclinado, e **sempre anda**.
Rosto no alto do quadro, porque a legenda fica a 74% da altura. Susto e alarme usam `curva='bate'`. Ameaça (o zelador) é filmada de baixo, vindo para a câmera.

**Transição:** chicote (a câmera gira para fora de um plano e entra girando no outro) em cima da palavra, com sopro de ar. Sem corte seco.

**Motion graphics:** poucos e só na palavra certa: círculo e seta para mostrar um objeto; linhas de impacto em susto, batida e grito. Não cobrir o que se quer mostrar.

**Luz:** principal quente de lado com sombra macia, preenchimento fraco, contraluz fria e rebatida do chão; no apagão, azul com recorte vermelho. Luz perto
da câmera fica **fora da névoa** (`volume_factor = 0`), senão aparece uma trama na imagem.

**Cenário:** todo objeto tem material (regra nova em `texturas.REGRAS` para cada nome novo) e há objetos que contam onde estamos, fora do caminho dos bonecos.

## Cena nova

1. História e narração aprovadas primeiro (skill `cerebro-do-canal`). Tirar o tempo de cada palavra do `alinhamento.json` da narração.
2. `cena_viva.py` e `grafismos.py` estão presos à história do armário (tempos, caminhos, porta, voz e legenda do S04). Para outra história, criar uma pasta nova com a cena
   dela, importando as peças genéricas da PASTA. Não alterar a cena aprovada.
3. Definir: caminhos dos bonecos, `PLANOS`, `GESTOS`, `CARAS`, objetos e grafismos.
4. Seguir a ordem de trabalho abaixo.

## Ordem de trabalho (na PASTA, no PC do usuário)

`BLENDER` é `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`; `PYTHON` é o `5.3\python\bin\python.exe` dentro da mesma pasta do Blender.

1. Colisão: `BLENDER -b --python cena_viva.py -- SAIDA --previa --colisao`. Ela acha quem entra em quê e quando. Corrigir caminho ou gesto, não a folga.
2. Fotos: `... -- SAIDA --previa --tempos 0.9,3.6,17.7`. Olhar **todos** os planos, com atenção a rosto cortado, braço na frente de rosto, pessoa de costas, foco e parede vazia.
3. Posição na tela: `... -- SAIDA --previa --tela tela.json` (refazer sempre que a câmera mudar).
4. Render da prévia, em segundo plano: `... -- QUADROS --previa --res 720x1280 --amostras 24` (uns 17 a 19 min para 870 quadros).
5. Montagem: `PYTHON grafismos.py QUADROS tela.json SAIDA.mp4`.
6. Conferir uma folha do vídeo montado (2 quadros por segundo), a duração e o volume; enviar pelo chat. Só depois de aprovada, a versão final em 1080x1920 a 60 qps (sem `--previa`).
7. Registrar no `LEIAME.md`, no `DECISOES.md` e no `docs/PROXIMA_SESSAO.md`; commit e push.

Opções: `--simples` desliga o acabamento (para comparar); `--menina 2` põe a loira; `--quadros 96-166` refaz um trecho (apagar antes os quadros antigos, porque o render não
sobrescreve). Personagem novo: fotografar sozinho antes, como em `conferir_menina.py`.

## Render rápido (medido em 17/12/2026)

O `motor.py` do S04 já faz: cenário fora da conta enquanto monta (7 min → 30 s de preparação) e bordas gravadas na malha (metade do tempo por quadro), sem mudar a imagem.
Renderizar **em partes** (`--planos 1,2,3`, agrupando planos com os mesmos bonecos), esconder de vez o cenário que a parte não usa, e no máximo 2 filas ao mesmo tempo (`FILA=a`, `FILA=b`),
porque o PC só tem 16 GB de memória. Exemplo: `Kromo3D/render-s10/partes.sh`.

## Erros que já aconteceram

| Erro | Certo |
|---|---|
| Duas rodadas desta cena ao mesmo tempo | Uma por vez: brigam pelos mesmos arquivos temporários |
| Fechar todo Blender aberto | Parar só o processo que esta sessão começou; pode haver outro projeto renderizando |
| "Shadow buffer full" no registro do render | Sombras somem ou piscam, e só aparece em 1080p. Usar `shadow_pool_size` 1024 (já está no `acabamento.py`) e testar algumas fotos no tamanho final antes |
| Rosto desfocado no close | O foco vai na frente do rosto, não no centro da cabeça |
| Reduzir o cabelo achatando por igual | Vira caixa; reduzir num contorno redondo |
| Cabelo comprido preso só na cabeça | Atravessa o braço quando ela vira; usar `_segue_corpo()` |
| Entender um pedido ambíguo e renderizar tudo | Mandar a foto antes do render longo e dizer o que foi entendido |
| Dizer que o vídeo está fluido ou o som está bom | Só conferimos quadros e volume; quem avalia movimento e som é o usuário |
