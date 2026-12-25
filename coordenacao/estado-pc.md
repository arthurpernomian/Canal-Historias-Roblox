# Estado do PC

Atualizado em 25/12/2026, 14h50.

- **25/12, 14h45: S18 "A corda mais longe" entregue.** Drive `Kromo entregas/s18-final-1080.mp4` (id `1_PrnmhhbR98U4oOurxGrFH5pxTJePaOM`, 56.578.425 bytes; 1080x1920, 30 qps, 135,6 s, −11,3 LUFS, 7 Weeks). Monstro: goblin de Srthebox (só corpo, esqueleto em `producao/3d/s18-corda/goblin_rig.py`); 40 planos em `historia18.py`. Render 1080 em 2h45 (3 filas). Cópia do PC apagada. Recado `para-nuvem/20261225-1445-s18-pronto-no-drive.md`; horário de postagem ainda não dito pelo usuário. Fracos conhecidos: puxados parecem caixas deitadas, noite escura. Próximo: S20 → S19 → S17.

- **24/12, 18h15: S15 entregue.** Drive `Kromo entregas/2026-12-24-s15-final-1080p30.mp4` (id `1ryTwMRrgHqlleQvXR5gQCugG55v3pIRW`, 41.802.546 bytes, sha256 `6f3605632578ab4d59478afd446304ccac50e8af0152dec767247f0478ce425c`; 1080x1920, 30 qps, 132,9 s, −11,3 LUFS, som Burning Memory). Cópia do PC apagada. Lembranças do P25 (82–90 s) montadas com quadros do P13, P10a e P12, um pouco desbotadas. Recado `para-nuvem/20261224-1815-s15-final.md`.
- **24/12, 9h: S15 (a criatura que canta) em render completo** [usuário: "vamos fazer o video do monstro que se aproxima toda dia da ilha"; "faça a versão completa já. use 2 blenders"]. 38 planos em `roteiros/s15-a-criatura-que-canta/planos.md`, código em `producao/3d/s15-criatura/historia15.py` (motor dos bonecos + ilha da cena 1), névoa pintada (`nevoa_pintada.py`, 8,5 s por quadro contra 41 s da de volume) e texturas reais do Poly Haven na casa [usuário: "deixe o chão, portas, janelas... mais realista"]. Filas em `Kromo3D/render-s15/fila.sh` (a: dia, mar, aurora; b: noite, sala), quadros em `render-s15/q/` (a cena 1 já copiada). O S17 espera; o S18 também.
- **23/12, 18h: S17 (o rei de gelo) começou.** O PC fez a história, a voz (Kile v4, 703 créditos, 78,9 s) e o plano de 29 planos (`roteiros/s17-artefato-de-gelo/`). Gigante de gelo versão 2 (`producao/3d/s17-gelo/gigante_gelo.py`) e a ruína mandados ao usuário para aprovar. Placa: a cena 1 do S15 em 1080 (`Kromo3D/render-s15/final-c1`). Atenção: o Blender grava caminho relativo na raiz do C: (`C:\render-s17`); usar sempre caminho absoluto.

- **23/12: S16 (o muro dos monstros) versão 2 entregue às 17h30** no Drive: `Kromo entregas/2026-12-23-s16-final-v2-1080p30.mp4` (62.423.419 bytes; recado à NUVEM `20261223-1730-s16-final-v2.md`). Correções do usuário de 23/12 feitas (ver `DECISOES.md`). Código em `producao/3d/s16-mumias/`; quadros em `Kromo3D/render-s16/` (apagar depois de 5 dias). Próximo: **S17 (gigante de gelo, `producao/3d/s17-gelo/`)**, e o S15 nos intervalos da placa.
- PC tem 32 GB de RAM agora; até 5 Blenders juntos. Nunca duas filas nos mesmos quadros (estraga PNG): dividir com `--quadros` e conferir os PNG com PIL antes de montar.

- **22/12: tarefa 005 (S15) em andamento.** Criatura escolhida: modelo B (mulher + SCP-096), `producao/3d/s15-criatura/criatura_scp.py mulher`; modelos do Sketchfab em `%LOCALAPPDATA%/kromo3d-cache/sketchfab` (fora do git). Próximo: a primeira cena (do rosto dela até a janela do Kromo), no mar com névoa. Som: `Kromo entregas/2026-12-22-s15-som-final-burning.mp3`. Créditos para a descrição: `producao/3d/s15-criatura/CREDITOS.md`.
- **S11 público** desde 21/12 às 18h: https://youtu.be/NgdyyP7ZI3E (1080x1920, entregue no Drive às 14h23; render de 3 h com dois Blenders).
- **Limpeza do S11 (22/12):** "Deixe só o arquivo final. Apague as prévias" [usuário]. No Drive ficou só `Kromo entregas/s11-final-1080p30.mp4`; as 5 outras (`s11-completo` e 4 prévias) foram para a lixeira do Drive. No PC, com o ok do usuário ("Pode"), a cena, os quadros e as provas de `Kromo3D/render-s11/` foram apagados (de 22 GB para 74 MB; ficaram scripts, registros e o som).

- Feito: cena do armário (versão final em 1080x1920 a 60 quadros, em `Kromo entregas/2026-12-16-cena-armario-final-1080p60.mp4` no Drive), skill `kromo-blocos-3d`, biblioteca visual, voz com a Ana.
- Feito: tarefa 002, o Short S04 inteiro em 3D, aprovado pelo usuário, com a narração mais alta. Versão final no Drive: `Kromo entregas/2026-12-16-s04-3d-final-1080p60.mp4`.
- Tarefa 003 (S09): **versão final entregue em 18/12 às 5h20** no Drive: `Kromo entregas/2026-12-18-s09-ilha-final-1080p60.mp4` (1080x1920, 60 qps, 128 s, −11,3 LUFS). A NUVEM posta em 18/12 às 18h.
- Tarefa 004 (S10): **versão final entregue em 17/12 às 17h48** no Drive: `Kromo entregas/2026-12-17-s10-labirinto-ep1-final-1080p30.mp4` (1080x1920, 30 qps, 125,6 s, −11,4 LUFS). A NUVEM posta. Código em `producao/3d/s10-labirinto/`; quadros em `Kromo3D/render-s10/hoje`.
- Voz do narrador: **Killua**, padrão definido [usuário, 17/12]; a huss huss fica guardada. **S10 posta hoje, 17/12, 18h** (1080x1920, 30 qps, `Kromo3D/hoje-s10.sh`); **S09 em 18/12, 18h** (60 qps, `Kromo3D/noite-s09.sh`, à 0h03). Trilhas: `render-sNN/sNN-som-acorde.mp3` (7 Weeks a partir do acorde, `pos_s` 4,45).
- Render 2 a 4 vezes mais rápido desde 17/12 (ver a skill, "Render rápido").
- Os renders do canal rodam de madrugada, enquanto o usuário dorme (umas 8 h) [usuário, 16/12/2026].

## O PC
RTX 5060 Ti (16 GB), 15,8 GB de RAM, Blender 5.3.1 fora do PATH, ffmpeg no PATH. Python com pacotes: `C:\Users\Pichau\AppData\Local\kromo3d-venv\Scripts\python.exe` (dividido com o
projeto Recriando-videos: não trocar versões sem avisar). O outro projeto também renderiza neste PC: nunca fechar um Blender que não foi aberto por esta sessão.
