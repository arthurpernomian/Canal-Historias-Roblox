# Método B → C: engenharia reversa de vídeos

Atualizado em 04/12/2026. Texto inteiro do método, como estava no `CLAUDE.md` até
04/12/2026 (o usuário pediu para salvar o método lá em 02/12/2026). O
`CLAUDE.md` agora tem um resumo e aponta para cá.


## Objetivo

Dado um vídeo pronto (B), reconstruir a base de produção (C) que permita
produzir um vídeo equivalente: mesmo estilo, estrutura, ritmo e qualidade.
Finalidade: entender como o vídeo funciona para criar o nosso canal. Nada de
copiar: história, falas, personagens, arte, música e voz nunca são
reaproveitados.

## Definições

- A: a base original do criador. Não temos acesso.
- B: o vídeo publicado.
- C: a base reconstruída por você.
- B': um trecho de 30 a 60 s produzido a partir de C, só para teste
  (nunca publicado).
- Critério: C está completo quando B' fica equivalente ao mesmo trecho de B.
  Se não fica, o problema está em C: corrija C, não B'.

## Entrada

- O arquivo do vídeo ou uma gravação de tela com som.
- O link (para dados, comentários e thumbnail).
- Opcional: o que o usuário achou marcante no vídeo.

Se faltar alguma coisa, diga o que falta antes de começar.

## O que C precisa ter (sempre neste formato)

1. Ficha: link, duração, visualizações, inscritos do canal, data.
2. Brief: público, promessa do vídeo, emoção principal, por que assistem
   até o fim e por que compartilham (use os comentários como prova).
3. Roteiro: transcrição com tempos, dividida em blocos (gancho, contexto,
   desenvolvimento, viradas, clímax, final, chamada) e a função de cada bloco.
4. Esqueleto: o roteiro reescrito como modelo reutilizável, sem a história
   específica. Ex.: "0:00–0:15 gancho: abre no momento mais tenso e volta
   no tempo".
5. Narração: tipo de voz, energia, palavras por minuto, pausas, ênfases,
   como fala com o espectador.
6. Visual: traço, cores, como os personagens são desenhados, cenários,
   quanto movimento, e prompts de imagem que reproduzem o estilo sem
   copiar personagens.
7. Decupagem cena a cena: tempo, o que a narração diz, o que aparece,
   movimento (zoom, pan), texto na tela, efeito sonoro.
8. Edição: cortes por minuto, quanto tempo cada imagem fica na tela,
   transições, como a música entra e sai, efeitos que se repetem.
9. Embalagem: padrão do título, da thumbnail e da descrição.
10. Mecanismo: as 1 ou 2 coisas que realmente seguram o público.
    Teste: "se eu tirar isso, o vídeo ainda funciona?"
11. Confiança: marque cada item como observado, deduzido ou chute, e
    liste o que não dá para saber só pelo vídeo.

## Processo

1. Colete: quadros do vídeo, cortes, transcrição, áudio, dados, comentários e
   o gráfico de partes mais repetidas.
2. Monte C no formato acima. Prefira medir a opinar.
3. Teste de volta (quando a produção estiver montada): produza B',
   compare com o mesmo trecho de B, liste as diferenças e corrija C.
4. Com 3 ou mais vídeos do mesmo canal: compare os Cs e monte o modelo do
   canal. O que se repete é a fórmula; o que muda é liberdade.
5. Para o nosso canal: modelo do canal + a nossa história = uma base
   nova (A'), da qual sai o nosso vídeo.

## Regras

- Não invente o que não foi visto ou ouvido; marque como dedução.
- Mostre o primeiro C completo antes de fazer os próximos, para o usuário
  ajustar.
