# Identidade visual do Kromo (3D)

Criada em 26/12/2026. [usuário, 26/12/2026]:
- "A identidade visual quase não muda."
- "Identidade visual é somente aquilo que mexe na estética, cor, luz, sombra, detalhes dos personagens, como eles são feitos, estilo e
  outros que eu não sei citar agora."

**O que NÃO entra aqui:** câmera, cortes, ritmo, transição, movimento e atuação dos personagens, ordem da história. Tudo isso é conteúdo, em
`cerebro/identidade-de-conteudo.md`.

**O que muda pouco:** esta identidade vale para todo vídeo, de qualquer tipo de história. O que muda de uma história para outra é o
conteúdo.

**Antes de 26/12:** as identidades visuais do catálogo (Mundo Grande, Cenas Leves, R6 de Cinema, Blocos em Cena) continuam guardadas em
`cerebro/identidades.md`. A Mundo Grande e a Kromo Lore ficam sem mudança, por pedido do usuário de 25/12. Algumas linhas delas misturam câmera
e cortes; isso fica como está, para não mexer no que foi guardado.

---

## 1. Os personagens: como são feitos
- **Corpo de blocos clássico** para todos (aprovado em 16/12/2026), com textura leve nas roupas e volume no cabelo.
  - Receita: skill `kromo-blocos-3d` e biblioteca `cerebro/biblioteca/kromo-3d/`.
- **O Kromo:**
  - camisa e tênis verdes e calça preta;
  - cabelo metade verde-limão e metade branco, no corte topete para cima;
  - contorno preto forte, só nele.
- **A Ana:** cabelo marrom, corpo fino, rosto próprio no modelo "suave".
- **Pele em tons reais;** verde só nos zumbis; nunca o amarelo do Roblox clássico.
- **Cabelo:** meninas e mulheres sempre com aspecto de cabelo liso.

## 2. O rosto: o desenho das expressões
O formato de cada elemento do rosto faz a expressão. Ela vem do desenho, não de detalhe pequeno. Referência medida nos frames do Baseplate
(`analises/08-baseplate/identidade.md`).
- **Boca:**
  - um "O" preto grande para grito e choque;
  - um arco para baixo para choro e tristeza;
  - uma onda para medo;
  - um sorriso largo e aberto para alegria.
- **Lágrimas:** duas faixas azuis escorrendo do olho até o queixo.
- **Sobrancelhas:** bem inclinadas; para cima no meio no medo e na tristeza, para baixo na raiva.
- **Olhos:** pontos pequenos no choque, grandes e com brilho na alegria e no susto.
- **Proibida para sempre:** a boca de anime vermelha em V com um dentinho só [usuário, 16/12/2026].
- **A biblioteca de expressões:** pedida ao PC em 26/12, com pelo menos 16 expressões nomeadas, para o usuário aprovar.

## 3. Monstros e criaturas
- **O monstro é o personagem mais caprichado do vídeo:** modelo detalhado (Sketchfab, com crédito) e um detalhe estranho e memorável.
- **Assusta sem ser nojento:**
  - o S15 com o monstro "muito feio" ficou perto de 50% de retenção e foi trocado;
  - nada de sangue;
  - o medo moderado agrada mais que o forte (pesquisa de 26/12).

## 4. Cor, luz e sombra
- **Cor viva:** a saturação dos vídeos que foram bem fica entre 0,45 e 0,65 (S11 0,48; S15 0,63) [medido em 26/12]; nos 7 vídeos do Baseplate a faixa observada é 0,44 a 0,69, com mediana 0,50 [medido; correção do achado R36 da revisão, que apontou o 0,44 a 0,50 como faixa cortada].
- **Nada de cena inteira em névoa cinza:** a névoa deixou o S18 em 0,30, e aumentar a cor no filtro não resolve. Na névoa, usar luz colorida
  (lanterna quente, céu de pôr do sol, noite azul) para manter cor na imagem.
- **Luz:** HDRI do Poly Haven mais a luz principal e a de preenchimento da skill `kromo-blocos-3d`; sombras suaves; rosto sempre bem
  iluminado.

## 5. Cenários e materiais
- **Modelos e texturas reais:** Sketchfab (CC BY, com crédito) e Poly Haven (CC0), com materiais de verdade (madeira, pedra, chão, portas).
- **Cenário sem texto em placas,** a não ser quando o objeto é a própria regra (um recibo, uma placa da regra).
- **Estilo da cidade:** casas e ruas de jogo de blocos, bem acabadas; o mesmo jeito em todos os vídeos.

## 6. A aparência da legenda (só o visual; quando ela entra é conteúdo)
- Letra grossa (Montserrat Black), branca com contorno preto, palavras-chave em destaque de cor, no meio da tela.

## 7. Ferramentas
Blender, Sketchfab e Poly Haven (regra de 15/12/2026); skill `kromo-blocos-3d`.
