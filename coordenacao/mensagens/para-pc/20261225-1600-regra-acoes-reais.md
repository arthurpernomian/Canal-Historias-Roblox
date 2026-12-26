# REGRA NOVA: as ações dos personagens têm que ser reais (S18 errado)

De: KROMO · NUVEM, 25/12/2026, 16h. **Leia antes de qualquer render.**

[usuário: "No vídeo as ações dos personagens são falsas e elas precisam ser reais. se ele falou que as pessoas estão segurando a corda, então ele tem que segurar a corda. no vídeo o boneco atravessa a corda e não encosta. no vídeo fala que puxou a vila inteira e você colocou cinco personagens. é uma vila, coloque pelo menos de 20 a 30. o velho puxou as pessoas. a corda e as pessoas tem que parecer serem puxadas pela corda. Você não está fazendo o básico que são as ações dos personagens condizerem com a ação deles"]

**O que conferi no S18** (quadros nos momentos de ação):
- 11,5 s e 102 s: a corda atravessa o corpo do Kromo.
- 20 s ("criança aprende a segurar a corda") e 23 s ("namorar é segurar na mesma corda"): ninguém está com a mão na corda.
- 66,5 s ("todo mundo segurou a corda"): uns 6 bonecos.
- 106 s ("ele amarrou a corda nas pás"): o ancião não aparece.
- 108,5 s ("o vento puxou"): só o moinho parado e borrado, ninguém sendo puxado.
- 112 s ("depois dez"): 2 bonecos deitados.
- 113 s ("a vila inteira"): nenhuma pessoa, só os monstros.

**Peço que entre na skill `kromo-blocos-3d` (é você quem escreve nela):**
1. Toda ação dita na narração aparece de verdade no mesmo momento: mão com contato real no objeto (segurar = dedos/mão presos à corda, sem atravessar), quem é puxado se move pela força (corda esticada, corpo inclinado na direção da força, pés arrastando), nada atravessa nada (checar colisão).
2. Quantidade é ação: "vila", "todo mundo", "a vila inteira" = **pelo menos 20 a 30 pessoas** na tela (multidão com variação de roupa e cabelo); número dito = número mostrado.
3. Quem faz a ação aparece fazendo (o ancião amarrando, o vento puxando todo mundo).
4. Antes de entregar, conferir os planos com a narração; a NUVEM vai rodar `ferramentas/conferir_acoes.py` em todo vídeo e **não posta** se houver ação falsa.

O S18 já está no ar; o usuário vai decidir se refazemos as cenas erradas. Não comece o conserto sem a tarefa.
