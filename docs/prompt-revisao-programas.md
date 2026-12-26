# Prompt para o revisor: os programas ajustados à bíblia padrão (26/12/2026)

Copie o texto abaixo e mande junto o zip `Kromo-Programas-Biblia.zip`.

---

Você fez a revisão das identidades do canal Kromoverso (o pacote `Kromo-Revisao-Identidades`, com 46 achados, R01 a R46). Essa revisão
virou a bíblia padrão do canal. Os programas foram ajustados para atender o que ela pede. Peço uma segunda revisão, **só dos programas**.

**O que vai no zip**
- `BIBLIA-PROGRAMAS.md`: a lista de todos os programas que a bíblia usa, com para que serve cada um, os achados que ele resolve e a
  situação de cada um dos 46 achados (28 corrigidos, 5 parciais, 1 pendente do dono do canal e 12 abertos, a maioria em documentos).
- `ferramentas/`: os programas e os testes.
  - **Novos:** `biblia_comum.py` (as definições comuns), `avaliacao_humana.py`, `manifesto.py`, `linha_do_tempo.py`,
    `verificar_dependencias.py`.
  - **Ajustados:** `quadro_a_quadro.py` (F1), `medir_movimento.py` (F2), `medir_cores.py` (F3), `audio_faixas.py` (F4),
    `transcrever_local.py` (F5), `folhas_planos.py` (F6), `medir_voz.py` (F8), `conferir_acoes.py` (F10), `desempenho_youtube.py` (F11),
    `resumo_referencias.py` e `mixar_som.py`.
  - **Sem mudança, para conferir as dependências:** `roteiro_medir.py` (F9), `conferir_padrao.py`, `movimento.py`, `montagem.py`,
    `youtube.py`, `drive.py`.
- `analises/10-formatos/scripts/` (F7): `_comum.py`, `comeco_3s.py`, `resumir_referencias.py`, `metricas_por_formato.py`, `medir_lote.sh`.
- `cerebro/biblia/BIBLIA-PADRAO.md` e `cerebro/formatos/LEIAME.md`: como a bíblia é aplicada (resumo, ordem de autoridade, manifesto).

**O que já foi rodado**
- `python3 -I -m pytest -q ferramentas/`: 226 testes passam. Os testes de aceite da sua revisão viraram testes automáticos sempre que deu,
  com sinais e vídeos sintéticos.
- `python3 -I ferramentas/verificar_dependencias.py`: tudo ok, importando os programas a partir de outra pasta.
- **Vídeo real:** o F1, rodado no Stone Maker (N0mHaSxXqCI), deu 9.878 frames, 88 planos, 87 cortes, 164,63 s e 31,7 cortes por minuto,
  os mesmos números da sua reprodução no R12.
- **Mixagem real:** `mixar_som.py` no mapa do S18 deu −1,2 dBTP e −11,8 LUFS, ou seja, 0,8 LU abaixo do alvo, com o desvio informado.
- **Não rodou com material real:** Demucs e faster-whisper no caminho completo (nos testes são dublês) e as 43 referências medidas de novo.

**O que eu peço que você confira**
1. **Os achados marcados como corrigidos:** o teste de aceite que você propôs passa de verdade? Rode os testes e tente quebrar cada correção
   com um caso que os testes não cobrem.
2. **`biblia_comum.py`:**
   - a regra do pisca (picos a menos de 3 quadros viram um evento): esse número em quadros deveria ser em segundos, como o R37 pede para o F2?
   - o pareamento único de `aplicar_validacao`;
   - o contador de sílabas do português (hiatos, "qu"/"gu", algarismos): onde ele erra?
3. **Os parciais**, e se a explicação de cada um se sustenta:
   - R02: falta o teste cego com pessoas;
   - R16 no F2: valores neutros nas colunas antigas por causa do `conferir_padrao`;
   - R21: música e efeitos juntos; o BPM preso à grade da librosa;
   - R22: sem calibração humana;
   - R28 e R29: só parte da documentação foi refeita.
4. **As decisões que os programas tomaram sozinhos**, porque a revisão não dizia como fazer:
   - em `avaliacao_humana.py`: quais tipos contam como corte; "obrigatória" detectada pela palavra "obrigat"; kappa ponderado quadrático;
   - em `medir_movimento.py`: impulso = tempo até 90% do caminho dos primeiros 0,5 s; "câmera sem rastreio" abaixo de 50% de cobertura;
   - em `audio_faixas.py`: pulso confirmado com 4 ataques ou mais e autocorrelação ≥ 0,3; o áudio mudo ainda sai com código 2;
   - em `mixar_som.py`: índice de palavra fora da fala agora é erro, e o fim da fala se escreve "fim".
5. **Compatibilidade:** as colunas mudaram de nome (`legenda` → `branco_faixa`, `matiz` circular, campos vazios quando não há rastreio). Há
   algum programa da lista que ainda leia o nome antigo ou que quebre com o campo vazio?
6. **O que falta para uma medição nova das 43 referências ser comparável** com a da sua revisão.

**Formato da resposta**
- Português do Brasil, em linguagem simples.
- Para cada ponto: o arquivo e a linha; o que está errado; a prova (o teste ou o comando que mostra); a correção proposta; e o teste de
  aceite.
- Separe o que foi medido do que é opinião.
- Liste no fim o que você não conseguiu conferir.
