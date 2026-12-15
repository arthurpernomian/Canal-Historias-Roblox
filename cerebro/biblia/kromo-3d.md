# A Bíblia adaptada ao Kromo em 3D (15/12/2026)

A Bíblia original (`Biblia_de_Producao_Audiovisual.md`, edição 2.4) veio de outro projeto do usuário e fica
**intacta** nesta pasta. Este arquivo é a adaptação: preenche o que a Bíblia manda definir por produção
(parte 2, "O que cada produção define"; Estudo C, camada variável e pacote C13; Estudo D, método) com os números
da análise quadro a quadro do Ryex e do Custki (`analises/07-quadro-a-quadro/`).

Pedido do usuário (15/12/2026): "Eu quero testar usar uma bíblia feita em outro projeto e adaptar ela aqui [...]
Esses dados que você conseguir vão virar uma nova identidade visual e de conteudo. Não substitua nenhuma
informação." Por isso as identidades abaixo são **novas** e entram no catálogo (`cerebro/identidades.md`) ao lado
das que já existem; nada do que estava aprovado muda.

Marcas: [usuário], [minha escolha], [proposta], [medido], [observado], [inferido].

## 1. Perfil da obra

| Campo | Valor |
|---|---|
| Obra | Shorts do canal Kromoverso em 3D, com o Kromo narrando em 1ª pessoa |
| Público | Brasil, crianças e jovens, mais meninos [usuário, CLAUDE.md] |
| Formato | 9:16, 1080x1920, **60 qps** (Ryex: 60 qps [medido]) |
| Duração | 2 a 3 min por Short (a regra dos Shorts do canal); os testes têm ~30 s |
| Gênero | Comédia de aventura infantil, com sustos leves (fichas C5 "Infantil e aventura familiar" e "Comédia") |
| Meio | Animação 3D por código no Blender (Estudo D; ver o METODO.md de cada teste) |
| Referências | Ryex (visual e ritmo) e Custki (clareza e calma) — só números e jeitos de fazer, nada copiado [usuário] |

## 2. Os invariantes do Kromo (o que não muda em nenhuma história)

- O Kromo é o narrador e o protagonista; personagem fixo, com o moletom verde de capuz de cabeça de zumbi, o
  curativo em X, a jogger cinza-escura e o tênis branco de sola verde-limão (`producao/avatar/oficial/`).
- Pele de gente de verdade; nunca o amarelo do Roblox clássico; verde só nos zumbis.
- Nada copiado das referências: história, falas, personagens, arte, música e voz são do canal.
- Cabelo das meninas sempre com aspecto liso; namoro só de leve, sem beijo.
- Texto nunca dentro da imagem renderizada: legenda e números entram na composição.

## 3. Identidade visual nova: **R6 de Cinema** [minha escolha, 15/12/2026; status: em teste]

Não substitui a **Blocos Vivos** (padrão) nem a **Blocos em Cena** (parada). Tudo medido no Ryex, salvo onde diz.

| Item da ficha | Regra |
|---|---|
| Corpo | R6 de medida exata: tronco 2x2x1, braços e pernas 1x2x1, cabeça clássica 1,2 x 1,2; 5,2 studs no total. Só gira no ombro, no quadril e no pescoço [observado] |
| Roupa | Textura 2D pintada nos blocos (bolso, cordão, punho, mão, tênis e meia desenhados), com facetas e dobras suaves |
| Rosto | Decalque na frente da cabeça, traço preto grosso, expressão grande; troca no corte ou na palavra |
| Acessórios | Capuz de zumbi, cabelo, boné e bigode como malhas presas à cabeça (o capuz pode ser grande: é acessório) |
| Escala | Mundo de escala Roblox: porta de 8, pé-direito de 12 a 16, corredor de 16; nos planos abertos o personagem ocupa no máximo 1/3 da altura do quadro |
| Luz | Sol duro com sombra + preenchimento; noite e interiores escuros (10 a 39% dos quadros escuros, luma mediana 0,26 a 0,43); luz de cor para perigo (alarme vermelho) [medido] |
| Cor | Saturação alta (mediana 0,47 a 0,84), AgX Punchy, bloom nas luzes, vinheta leve [medido] |
| Lente | Grande-angular nos planos abertos (16 a 24 mm de 36 vertical), 26 a 35 mm nos closes; fundo desfocado nos closes (f/2 a f/3,5); borrão de movimento |
| Câmera | Sempre em movimento (0% de planos parados [medido]): aproxima, afasta, acompanha; tremor de mão de ~0,35° (resíduo 10x o do Custki [medido]); ângulos de baixo e inclinados nos sustos |
| Montagem | 30 a 40 cortes por minuto, plano mediano de 1,2 a 1,6 s, soco de 3 a 5% no corte (9% nos impactos) [medido] |
| Legenda | Maiúscula, Montserrat Black com contorno e sombra, 1 a 3 palavras, a ~62% da altura, sem pontuação; palavra-chave colorida pelo sentido (vermelho = perigo, amarelo = objeto ou lugar importante, verde = calma ou estranho, ciano = nome ou tecnologia, laranja = comida); entrada com "pop" e desfoque; palavra de impacto grande acima da legenda [observado no Ryex] |

## 4. Identidade de conteúdo nova: **Kromo Ligeiro** [minha escolha, 15/12/2026; status: em teste]

Não substitui o **Kromo Conta** nem o **Kromo Curto**.

| Controle (C4) | Regra |
|---|---|
| Narração | 1ª pessoa, frases curtas, quase sem pausa. Alvo de velocidade: **250 a 280 palavras por minuto** (Ryex: 271 a 295; Custki: 203 a 232 [medido]). O trecho do S04 usado no teste está a ~170 [medido]: os próximos devem ser gerados mais rápidos [proposta] |
| Gancho | A situação absurda na 1ª frase, dita e mostrada no 1º plano |
| Ritmo de imagem | Um plano por ideia; cada frase tem 1 a 3 planos |
| Som | Música o tempo todo por baixo e alta (a faixa sem voz no Ryex fica quase no nível da voz [medido; conferir no ouvido]); a música **para** no impacto; efeito a cada ação visível; volume final −11 a −12 LUFS [medido no Ryex: −10,3 a −11,9] |
| Curva de intensidade | Sobe em degraus até um impacto (o "clec"), corta a música, fica no silêncio e no perigo (o alarme), fecha num gancho para o próximo trecho |
| Recompensa | Cada preparação paga em poucos segundos (o zelador aparece logo depois de ser citado; o cadeado é mostrado antes do "clec") |

## 5. Pacote de produção (C13) do teste "Kromo R6"

| Peça | Onde |
|---|---|
| Perfil da obra | parte 1 acima |
| Logline | Escondidos no armário de educação física para ver a cara dos professores, o Kromo e a Nina são trancados pelo zelador, e a escola apaga com eles lá dentro |
| Preparações e recompensas | porta entreaberta (para espiar) → o zelador fecha; cadeado aparece na mão dele → "clec"; lâmpada acesa do armário → apaga junto com a escola; grade de ventilação → a luz vermelha do alarme entra por ela no fim |
| Curva de intensidade | travessura (0–3 s) → explicação (3–13 s) → plano frustrado (13–18 s) → ameaça chega (18–22 s) → impacto "clec" (22 s) → escuro e alarme (23–26 s) → medo e gancho "0 h" (26–29 s) |
| Ficha de personagem | Kromo, Nina (S04), Seu Gervásio (S04), professora; em R6 no `r6.py`, a partir das imagens aprovadas do S04 |
| Ficha de mundo | corredor da escola (amarelo, armários coloridos, piso xadrez lilás, janela de fim de tarde) e armário de educação física (sala de 12 x 12, prateleiras com bolas, cones, colchonetes, lâmpada com grade, grade de ventilação) |
| Storyboard | os 16 planos de `planos()` em `producao/testes/2026-12-15-kromo-r6/cena_s04_armario.py` |
| Continuidade | a porta (aberta 105°, entreaberta 25°, fechada), o cadeado (aparece na mão do zelador, fecha no "clec"), a luz (acesa até "apagou"), o alarme (pisca depois de "alarme") |
| Mapa sonoro | voz do S04; música "Sneaky Snitch" (Kevin MacLeod, CC BY 4.0, provisória) até o "clec"; efeitos do Mixkit: porta rangendo (1,85 s), chaves (18,4 s), porta batendo (20,4 s), clec (22,2 s), interruptor (23,7 s), bipes do alarme a cada 0,4 s (24,7 s em diante) |
| Plano de entrega | prévia 540x960 a 30 qps para ajuste; final 1080x1920 a 60 qps; vídeo privado no Claude (artefato) para o usuário avaliar |

## 6. Método (Estudo D)

O método de cada teste é decidido pelas medições e escrito no `METODO.md` da pasta do teste antes do primeiro
render. Para o R6 de Cinema, o caminho padrão é o **Blender por código** (câmera 3D, R6 de medida exata,
legenda e áudio na composição). O Roblox Studio fica como alternativa se o usuário quiser acessórios e mapas
reais do Roblox (precisa do login dele e de gravação de tela).

## 7. O que falta medir ou decidir

- Ouvir o Ryex para confirmar se a música está mesmo no nível da voz (o Demucs pode ter posto parte da voz
  tratada na faixa "resto") [a confirmar].
- Narração no alvo de 250 a 280 palavras por minuto: precisa gerar voz nova (créditos da ElevenLabs) [proposta].
- Música própria do canal no lugar da provisória (CLAUDE.md: provisória).
- Se o usuário aprovar o R6 de Cinema, ele entra como padrão de quê (Shorts em 3D? todos?) [usuário decide].
