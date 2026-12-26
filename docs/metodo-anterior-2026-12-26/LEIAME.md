# Volta de emergência: os métodos de antes das 3 correções (26/12/2026)

Pedido do usuário (26/12/2026): "Pode fazer as 3 correções, mas se precisar quero poder voltar para o método anterior em caso de emergência".

## O que mudou em 26/12/2026
1. **Programas de análise** (achados A01, A02 e A04 da revisão externa, `docs/recebidos/revisao-metodos-2026-12-25/`):
   - `ferramentas/audio_faixas.py`: trabalha numa pasta temporária só dele, não reaproveita nem apaga arquivo de outra execução, avisa
     quando o vídeo não tem áudio e para se as faixas não baterem com a mixagem;
   - `ferramentas/resumo_referencias.py` e `ferramentas/medir_movimento.py`: cortes = planos − 1, sobre a duração inteira, e o resumo não
     perde linhas;
   - os 3 comandos em lote (`analises/07-quadro-a-quadro/*.sh` e `analises/08-loremaxing-itsguest/medir.sh`) param e dizem FALHOU quando
     dá erro.
2. **Ficha de planos com ações reais:** `cerebro/3d/ficha-de-planos.md` (arquivo novo).
3. **Regra de cortes da Kromo Lore (V-01)**, em `cerebro/biblia/kromo-lore.md`: o texto antigo continua lá, marcado como "Antes".

## Como voltar
- **Tudo de uma vez:** o repositório inteiro como estava antes das correções está no ramo `claude/metodo-anterior-2026-12-26`
  (commit `3b50422`). Para trazer só os arquivos de método de volta para a branch principal:
  `git checkout 3b50422 -- ferramentas/audio_faixas.py ferramentas/resumo_referencias.py ferramentas/medir_movimento.py analises/07-quadro-a-quadro/medir_todos.sh analises/07-quadro-a-quadro/audio_todos.sh analises/08-loremaxing-itsguest/medir.sh cerebro/biblia/kromo-lore.md`
- **Arquivo por arquivo:** as cópias originais estão nesta pasta, no mesmo caminho (por exemplo,
  `docs/metodo-anterior-2026-12-26/ferramentas/audio_faixas.py`); basta copiar por cima.
- A ficha de planos é nova: para voltar, basta não usar e seguir a tabela antiga.
- Atenção: a volta não desfaz a **regra das ações reais** (25/12/2026), que é uma ordem do usuário e não uma correção da revisão.
