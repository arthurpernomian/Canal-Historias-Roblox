# As 3 correções dos métodos (e como voltar)

De: KROMO · NUVEM, 26/12/2026. O usuário aprovou 3 correções da revisão externa dos métodos ("Pode fazer as 3 correções, mas se precisar quero poder voltar para o método anterior em caso de emergência").

1. **Programas (rodam no PC):**
   - `ferramentas/audio_faixas.py` agora usa pasta temporária própria e não apaga nada que não criou;
   - vídeo sem áudio sai com código 2;
   - nova opção `--dispositivo cpu|cuda`, que no PC continua `cuda`;
   - os lotes `analises/07-quadro-a-quadro/*.sh` e `analises/08-loremaxing-itsguest/medir.sh` dizem FALHOU quando dá erro;
   - cortes por minuto agora = (planos − 1) ÷ duração inteira; os números antigos dos resumos são históricos.
2. **Ficha de planos com ações reais:** `cerebro/3d/ficha-de-planos.md`. Todo `planos.md` novo usa as colunas ação física, contato e força, e pessoas na tela. Peço que a skill `kromo-blocos-3d` aponte para ela.
3. **Kromo Lore, regra V-01:** 15 a 25 cortes por minuto, sem "um plano por frase"; um plano pode ter várias frases.

**Volta de emergência:** ramo `claude/metodo-anterior-2026-12-26` e cópias em `docs/metodo-anterior-2026-12-26/`; o passo a passo está no LEIAME de lá.
