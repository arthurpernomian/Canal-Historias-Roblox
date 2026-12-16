# Estado do PC

Atualizado em 16/12/2026.

- Feito: cena do armário (versão final em 1080x1920 a 60 quadros, em `Kromo entregas/2026-12-16-cena-armario-final-1080p60.mp4` no Drive), skill `kromo-blocos-3d`, biblioteca visual, voz com a Ana.
- Feito: tarefa 002, o Short S04 inteiro em 3D, aprovado pelo usuário, com a narração mais alta. Versão final no Drive: `Kromo entregas/2026-12-16-s04-3d-final-1080p60.mp4`.
- Fazendo: tarefa 003 (S09). Cenas, personagens, 93 planos, som e montagem prontos; prévia com 2.190 de 3.843 quadros. **Parada a pedido do usuário em 16/12 às 19h26; volta à meia-noite.**
  Para retomar: `bash Kromo3D/render-s09/noite.sh` (fora do git; pula os quadros prontos). Falta o fim das `vidas` e toda a `ilha`. Depois: montar (`montar.py`, ainda não testado), conferir o vídeo inteiro e mandar a prévia.
- Lentidão medida: 1,3 s por quadro no lago, uns 2 s na praça e na padaria, 3,7 s nas `vidas`, com a placa a uns 15%. Dividir por boneco baixou a memória, mas **não** a demora: o peso está no cenário das `vidas`. A investigar.
- Próximo: tarefa 004 (S10), só depois da prévia do S09.
- Os renders do canal rodam de madrugada, enquanto o usuário dorme (umas 8 h) [usuário, 16/12/2026].

## O PC
RTX 5060 Ti (16 GB), 15,8 GB de RAM, Blender 5.3.1 fora do PATH, ffmpeg no PATH. Python com pacotes: `C:\Users\Pichau\AppData\Local\kromo3d-venv\Scripts\python.exe` (dividido com o
projeto Recriando-videos: não trocar versões sem avisar). O outro projeto também renderiza neste PC: nunca fechar um Blender que não foi aberto por esta sessão.
