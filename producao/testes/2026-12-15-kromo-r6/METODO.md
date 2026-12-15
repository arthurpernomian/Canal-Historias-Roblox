# Método do teste "Kromo R6" (Estudo D da Bíblia)

Decidido em 15/12/2026, antes do primeiro render, a partir das medições de `analises/07-quadro-a-quadro/`.
O pedido: refazer o teste 3D do Kromo, que o usuário não aprovou ("O boneco está muito grande, não consegui ouvir
nada de audio. O boneco não está no padrão exato do jogo roblox"), usando a Bíblia de produção adaptada
(`cerebro/biblia/kromo-3d.md`). "Apenas a execução final vem na resolução boa para economizar tempo."

## O trecho

O Short S04 ("preso no armário"), de "Então a gente se escondeu no armário da frente" até "Ninguém voltava até
segunda" (0:39 a 0:59 no roteiro; 48,2 a 76,0 s na narração gravada). 29 s de vídeo, com a **voz já gravada**
(nenhum crédito gasto). Personagens: Kromo, Nina, Seu Gervásio e uma professora (com a pizza).

## Tabela D2: sinal medido → capacidade → caminho

| Sinal medido no Ryex (a referência visual deste teste) | Capacidade exigida | Caminho escolhido | Por quê |
|---|---|---|---|
| Câmera sempre em movimento, com paralaxe (0% de planos parados; panorâmica de 7 a 32% por s; voo de drone visto em tira de quadros) | Geometria real e câmera 3D com trajetória | **3D no Blender**, câmera por plano com trajetória | 2,5D não tem paralaxe |
| Personagens R6 de blocos, com sombra que acompanha a forma | Modelo 3D com juntas (R6) | R6 por código (`r6.py`): 6 blocos nas medidas exatas | Os blocos do R6 são formas simples: código dá a medida exata, que era o problema |
| Rosto em decalque com troca de expressão no corte | Expressão controlada por quadro | Decalque projetado na cabeça, com a expressão animável (`expr`) | É assim no Roblox |
| Roupa em textura 2D (estampa, dobras) | Textura por face do bloco | Texturas pintadas por código (Pillow) com UV por face | Igual à "Shirt"/"Pants" clássica |
| Luz de sol dura + interiores escuros + luz de cor (alarme vermelho) | Luz e sombra reais, luz animada | Eevee com sombras e raios, luzes com energia por quadro | — |
| Fundo desfocado nos closes, borrão de movimento | Profundidade de campo e borrão | Câmera com f-stop por plano; borrão de movimento ligado | — |
| Mundo muito maior que o personagem | Escala do mundo medida | Escala Roblox: personagem 5,2; corredor 16 x 13; porta 8; sala de 12 x 12 | Era o "boneco muito grande" |
| Legenda com tempo de palavra e palavra-chave colorida | Texto na composição, na linha do tempo das palavras | Legenda ASS queimada pelo ffmpeg, com o tempo de cada palavra do alinhamento da ElevenLabs | Texto nunca vai dentro do render |
| Cortes a ~35 por minuto, soco de 2 a 5,6% no corte | Montagem por plano | 16 planos em 29 s (33 por minuto), soco de 4% (9% no "clec") | — |
| Volume final −10,3 a −11,9 LUFS, música alta e efeitos frequentes | Mixagem em faixas | Voz + música + efeitos no ffmpeg, normalizado em −12 LUFS | Era o "não consegui ouvir nada" |

**Roblox Studio**: não foi preciso. O usuário autorizou ("Se precisar conecte ao roblox studio"), mas o Studio não
está instalado, pediria o login do usuário e não renderiza vídeo sozinho (precisaria gravar a tela). O Blender cobre
todos os sinais da tabela, com controle quadro a quadro e sem gastar nada. Fica como caminho se o usuário quiser os
acessórios e mapas reais do Roblox.

## Ordem (D3)

1. Levantamento: feito (`analises/07-quadro-a-quadro/`).
2. Este registro.
3. Câmera primeiro: 16 planos com posição, alvo, lente, f-stop e soco por plano (`planos()` em `cena_s04_armario.py`);
   tremor de mão de 0,35° (Ryex: resíduo 10 vezes o do Custki).
4. Escala do mundo pelas medidas do R6.
5. Cenário, depois luz.
6. Personagens nas trilhas (`KROMO`, `NINA`, `GER`, `PROF`), com passo do R6 (braço e perna opostos, sem balanço
   do tronco) e a linha do tempo das expressões casada com as palavras.
7. Composição: render + legenda + áudio (`montar.py`).
8. Prova: 16 quadros soltos na prévia (540x960), lado a lado com as folhas do Ryex; correções; depois a prévia
   inteira em vídeo (30 qps).
9. Vídeo inteiro em 1080x1920 a 60 qps só depois da prévia.

## Erros achados na prova e corrigidos (15/12/2026)

- Plano 5 todo preto: a câmera estava dentro da perna da Nina (ela olha para +X; o tronco ocupa y de 0,2 a 2,2).
- Plano 12 preto: a câmera estava dentro de um armário de aluno (parede x = −8 a −6,2).
- Plano 1 borrado: a câmera olhava para trás (giro de 180°) e o ângulo pulava de +180° para −180° entre quadros;
  o borrão de movimento via uma volta inteira. Corrigido com `make_compatible` (o ângulo fica contínuo).
- Fresta (planos 9 e 10): com a porta a 10° não se via nada; passou a 25°. A luz da fresta, posta na fresta,
  queimava a borda da porta; passou para dentro do armário, apontada para os rostos.
- Rostos escuros nos closes do armário: luz de rosto e luz de teto rebatida.

## Critério para passar

Frame congelado (enquadramento), recorte (material e rosto), tira de quadros (movimento sem saltos) e vídeo rodando
(ritmo, voz e efeitos no lugar). Quem aprova é o usuário.
