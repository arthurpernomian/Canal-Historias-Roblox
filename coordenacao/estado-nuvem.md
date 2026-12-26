# Estado da NUVEM

Atualizado em 26/12/2026 (KROMO · NUVEM).

- **26/12, fim:** a revisão das identidades é a **bíblia padrão** [usuário] (`cerebro/biblia/BIBLIA-PADRAO.md`; inteira em `docs/recebidos/revisao-identidades-2026-12-26/`). Criadas as **4 skills por formato** (`terror-com-virada` em uso; as outras 3 guardadas), cada uma com `SKILL.md` e `biblia-do-formato.md`; comum em `cerebro/formatos/LEIAME.md`. Corrigidos os achados R03 (`conferir_acoes.py` v2), R04 e R24 (`mixar_som.py`). Pendências do usuário escritas em cada skill (cortes, placas com texto, final escuro, falas do S20, conflitos R09). 42 achados da revisão continuam em aberto.

- **S15 no ar** desde 25/12 às 10h31 [medido]: https://youtu.be/ZISJvsDIN-s (3º envio: gigante nova do PC, modelo "John McStrong" de Jungle Jim, e som com a 7 Weeks; pacote `postagem-v3.json`). O 2º envio (uya2ZDBxsLs) continua privado. **Atrasou 3 h:** o PC pediu 7h30 e a NUVEM só viu o recado às 10h25 (não havia checagem de recados entre as conversas).
- **S18 no ar** desde 25/12 às 15h04 [medido; usuário pelo PC: "posta agora já"]: https://youtu.be/prjajp9Cpyg (`postagem.json`). O PC me chamou direto (campainha) e funcionou.
- **S16:** falta pôr na descrição o autor do kit Desert Fortress (Nicolai Kilstrup, CC BY 4.0; links em `coordenacao/mensagens/para-nuvem/lidas/20261223-1900-s16-autor-do-kit.md`). O `postar_youtube.py` não edita descrição: usar a API (videos.update) ou pedir ao usuário no Studio.
- **25/12: identidade 2D apagada** [usuário]; a 3D atual guardada como "Kromo Lore" + "Mundo Grande"; em proposta a **Cenas Leves** (Baseplate). Falta: o usuário pôr 2 ou 3 vídeos do Baseplate no Drive para a análise quadro a quadro (o YouTube barrou o download). Retenção do S15 e do S18: o Analytics ainda não tinha os dados às 15h (atraso de 1 a 2 dias).
- **26/12:** S18 fica no ar com os erros [usuário]. Revisão externa dos métodos recebida (`docs/recebidos/revisao-metodos-2026-12-25/`); **não substituir** os métodos ainda [usuário]; depois o usuário aprovou 3 correções, feitas em 26/12 (programas, `cerebro/3d/ficha-de-planos.md` e regra V-01); volta de emergência em `docs/metodo-anterior-2026-12-26/` e no ramo `claude/metodo-anterior-2026-12-26`.
- **26/12, análise frame a frame:** 43 referências de Roblox medidas e transcritas. Identidade do Baseplate em `analises/08-baseplate/identidade.md` ("Nesta Cidade" + "Cenas Leves", em teste). Estudo somado à Kromo Lore em `analises/09-referencias-roblox/ESTUDO.md`, com 5 acréscimos propostos esperando o ok do usuário. Pedido ao PC: gama de 16 expressões na biblioteca. Drive organizado por canal (`docs/drive/`).
- **Fila do PC** [usuário, 24/12: "Faça o S15 antes do S18"]: S15 com a gigante do mar (tarefa 009) → S18 (tarefa 006) → S20 (008) → S19 (007); depois o S17 (roteiro e voz feitos pelo PC). Som final no Drive (`Kromo entregas`):
  - S18: `2026-12-24-s18-som-final-7weeks.mp3` (a de 23/12 com a Burning não vale);
  - S20: `2026-12-24-s20-som-final-numbers-vozes.mp3` (Léo grave, Teteu fino);
  - S19: `2026-12-24-s19-som-final-molina-B.mp3` (a Molina normal, desde o loop).
- **Guardados:** S12 (cidade no céu: roteiro e voz bruta), S13 (muro da dança) e S14 (linha do roubo), em `ideias/banco-de-ideias.md`.
- **Regras novas desta sessão** (no `CLAUDE.md`): nunca apagar o vídeo pronto; a Numbers é sempre só o instrumental.
- **Lição:** o "looping" da Molina que o usuário quer cai por volta de 102 s da música instrumental; mandar opções para ele ouvir em vez de confiar só na medida.
- **Lição:** o S15 era para 19h e saiu às 20h, porque esperei o aceite no chat da NUVEM depois de o PC já trazer a ordem do usuário ("Era para você ter postado!!!").
- **Ferramentas:** `ferramentas/pausas_elevenlabs.py` (pausas e tempos a partir do alinhamento da ElevenLabs). Numa máquina nova, para mixar: `pip install pyloudnorm` e baixar as músicas do Drive (`Músicas` e `Músicas/Loops`) para `producao/som-cache/musica/`. A Molina instrumental sai com o Demucs (`pip install --index-url https://download.pytorch.org/whl/cpu torch torchaudio` e `pip install demucs`).

## Antes (histórico)
- **21/12, 14h UTC:** conferido o Drive (`Kromo entregas`): a versão 1080p do S11 **ainda não chegou** (só o `s11-completo.mp4` de 720x1280 e as prévias). Regras de voz e da Numbers (18/12) passadas para o `CLAUDE.md`; recados antigos movidos para `lidas/`.

- **Ordem do PC** [usuário, 24/12: "S18 primeiro"]: S18 → S20 → S19, depois S15 e S17.
- **S20, "Escolha uma porta"** (vai antes do S18 e do S19) [usuário, 24/12]: som **aprovado** (Numbers só instrumental, +8%); som final no Drive; tarefa 008 com o PC (vai primeiro).
- **S19, "Quem leva a gente toda noite"** (reviravolta) [usuário, 24/12]: **aprovado** ("Gostei muito"), com a primeira cena do usuário (meio rosto de criança estranha no fundo); som final no Drive; tarefa 007 com o PC.
- **S18, "A corda mais longe"** (vai primeiro) [usuário, 23/12]: roteiro e som **aprovados** ("Pode seguir"), som final no Drive; tarefa 006 com o PC.
- **S16 no ar** (público desde 23/12 18h): https://youtu.be/MfabU4pFUmc (falta o autor do kit Desert Fortress na descrição).
- **S15, "A criatura que canta"** (o monstro gigante, vai primeiro) [usuário, 22/12]: roteiro e voz prontos; tarefa 005 para o PC (criatura sozinha primeiro, para aprovar). Som pronto (fundo **Burning Memory** [usuário], no Drive; a da Molina não vale); falta o PC fazer o vídeo. S12 (cidade no céu, roteiro e voz bruta), S13 (muro da dança) e S14 (linha do roubo) guardados em `ideias/banco-de-ideias.md`.
- **S11 no ar** desde 21/12 18h no Kromoverso: https://youtu.be/NgdyyP7ZI3E (público às 18h10). Recado ao PC liberando a limpeza dos `s11-*` do Drive e da cena.
- **KuBo:** "Exército das IAs" saiu em 17/12 22h24 (https://youtu.be/VYP38l98-G0). Nunca postar versão compactada (18/12).
- **Qualidade:** exportação dos Shorts fica como está (21/12, "Manter como está").

- **S10 agendado** 17/12 18h no Kromoverso: https://youtu.be/ssDoMg_B5_c (legenda enviada). Falta o S09 em 18/12 (12h ou 18h), quando o final do PC chegar. A voz dos dois é a "Killua" (escolha do usuário, pelo PC); as trilhas "voz-huss" do Drive estão superadas.
- **S09 agendado** 18/12 18h no Kromoverso: https://youtu.be/adj1H3RZhO4 (legenda enviada).
- **Só 3D** (16/12/2026). S07 e S08 (2D) parados.
- **Agendados:** S04 3D no Kromoverso, 17/12 12h (https://youtu.be/9-0V0zITXr0). No KuBo (a pedido da RECRIAR · PC, com o ok do usuário): El Gato 17/12 12h
  (https://youtu.be/B6NggpBfvjU) e Cachorro-quente 17/12 18h (https://youtu.be/KdLoOpHVYOg).
- **S09 e S10 (O Labirinto, ep. 1):** voz "Jovem - Roblox huss huss" (do PC), abertura com a 7 Weeks (versão C), padrão B; trilhas finais no Drive
  (`Kromo entregas/2026-12-17-s09-som-voz-huss-7weeks.mp3` e `...-s10-labirinto-ep1-som-voz-huss-7weeks.mp3`). Postagens prontas (`postagem.json`,
  `"aprovado": false`). Esperando: o usuário ouvir as prévias do PC e o vídeo final do PC; depois eu agendo nos próximos horários livres.
- Músicas (regras em `cerebro/musicas-3d.md`): fundo padrão Numbers (a parte do Ryex) nos próximos; loops no Drive (`Músicas/Loops`), cópia de trabalho em
  `producao/som-cache/musica/loops/` (fora do git; numa máquina nova, baixar do Drive).
