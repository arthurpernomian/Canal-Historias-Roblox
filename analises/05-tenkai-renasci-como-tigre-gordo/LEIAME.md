# Tenkai: "Renasci como um Tigre Gordo"

- **Título:** "Renasci como um Tigre Gordo: Tenho 100 dias pra me tornar a
  Besta Rei no apocalipse."
- **Link:** https://www.youtube.com/watch?v=Mbu_XuXF5wo
- **Canal:** Tenkai (@tenkaimanhwa). **Duração:** 24:37. **Visualizações:**
  1,2 milhão (dados de `referencias/dados/tenkai-videos-longos.csv`).
  **Data:** 03/04/2026 (aproximada).
- **Arquivo:** pasta de referências do Google Drive do usuário (03/12/2026).
  60 quadros por segundo.
- **Estilo:** anime pintado, com legenda amarela de uma palavra por vez, como
  a nossa [observado nos quadros]. Parece animação gerada por IA [chute].

## O que foi feito

- 03/12/2026: a medição quadro a quadro do movimento e das cores, para a
  biblioteca (`cerebro/biblioteca/movimento.md`). Arquivos em `movimento/`.
- 05/12/2026: `transcricao.txt` (transcrição local com faster-whisper, sem
  gastar créditos) e `retencao.md` (decupagem quadro a quadro do 1º minuto e
  de 3 trechos de 30 s, mapa de loops, blocos, re-ganchos, placar de
  progresso, o mecanismo e regras práticas para o nosso canal). Com um
  detector de cortes que ignora clarões: 28 cortes por minuto (não 59).
  Sem o gráfico de partes mais repetidas e sem comentários novos (o YouTube
  bloqueou o `yt-dlp`).

## O que ele mostrou

- **Cortes: a medida não é confiável nas cenas de ação.** O fogo piscando, os
  clarões e o tremor de câmera fazem o detector ver um corte a cada 2 ou 3
  quadros (deu 59 cortes por minuto no vídeo todo). [observado nos quadros]
  Nas partes calmas, de 29 a 48 cortes por minuto. [medido, por trecho]
- Soco no corte em 12% dos planos; a câmera anda para os lados (pan mediano de
  3% da largura por segundo). [medido; os planos falsos atrapalham]
- Personagens: 20% parados, 11% troca seca, 12% mexendo boa parte do plano,
  57% pequenos movimentos. [medido, com a mesma ressalva]

Para medir este vídeo direito, o detector de cortes precisa aprender a ignorar
clarões e tremores (ainda não feito).
