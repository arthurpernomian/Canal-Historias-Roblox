# Estado do PC

Atualizado em 21/12/2026 (fim da sessão que fez o S11).

- **21/12, 11h53: S11 em 1080x1920 renderizando** desde as 11h10 (`fatia-1080.sh`, dois Blenders, quadros em `render-s11/quadros-1080/`): 717 de 3648 prontos, uns 18 por minuto, fim previsto entre 14h30 e 15h. Prova de 8 quadros igual à versão aprovada. Entrega no Drive como `s11-final-1080p30.mp4`; a NUVEM agenda para as 18h de hoje [usuário].
- **S11 (a ilha do rolo): falta a versão em 1080x1920.** O vídeo completo em 720x1280 foi aprovado pelo usuário em 21/12 (história, imagem, som), mas "Não será postado em 720p, vai esperar chegar no 1080 para postar, depois apaga" [usuário]. O próximo PC renderiza em 1080x1920, põe no Drive e avisa a NUVEM, que posta (o pacote `roteiros/s11-ilha-do-rolo/postagem.json` está pronto; hora a definir com o usuário). Passo a passo em `producao/3d/s11-rolo/LEIAME.md`, "Versão em 1080".
- **Só depois de o S11 estar público:** apagar o vídeo e as prévias `s11-*` do Drive (pelo `G:`; o conector não tem permissão) e a cena, os quadros e as provas de `Kromo3D/render-s11/`. Antes disso, não apagar nada.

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
