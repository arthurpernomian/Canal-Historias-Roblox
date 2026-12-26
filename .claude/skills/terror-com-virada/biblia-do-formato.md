# Bíblia do formato: terror com virada

Preenchida em 26/12/2026 a partir da revisão das identidades (`docs/recebidos/revisao-identidades-2026-12-26/Revisao.md`, "O que preencher
e como preservar"), da Bíblia 2.4 (`cerebro/biblia/Biblia_de_Producao_Audiovisual.md`, que fica intacta) e da análise
`analises/10-formatos/terror-com-virada.md`. Marcas: [usuário] regra; [medido] referência; [proposta] espera o ok; **pendente** espera o
usuário.

Esta Bíblia **não repete** as regras gerais: ela aponta para elas (V = `identidade-visual.md`, C = `identidade-de-conteudo.md`,
S = `identidade-sonora.md`) e só escreve o que é deste formato.

## 1. O perfil (Bíblia 2.4, parte 2: os 19 campos)

| Bloco | Campo | Valor neste formato |
|---|---|---|
| Público e limites | Público e idioma | Brasil, 8 a 16 anos, mais meninos; português do Brasil falado, simples [usuário]. Não é "conteúdo para crianças" no YouTube [usuário]. |
| | Gênero e tom | Terror de mistério com virada; medo moderado, com piada seca curta a cada 30–60 s (9 de 16) [medido]. |
| | Objetivo emocional | Começo: aflição ("o Kromo é o próximo"). Meio: suspeita (a pista). Fim: surpresa e alívio ou arrepio. |
| | Limites de intensidade | Aceito: virar estátua de pedra, ser "levado" fora da tela, monstro grande que segue regras. Passa do limite: sangue, ferida, corpo machucado, grito de susto com tela preta, monstro nojento [usuário + medido]. |
| | Classificação e sensibilidades | Sem violência explícita; nenhum castigo ligado a cor de pele, corpo ou deficiência; pais e adultos podem errar, sem crueldade gráfica. |
| Dramaturgia | Identidade e ponto de vista | O Kromo narra em 1ª pessoa, do começo ao fim (16 de 16 têm narrador criança em 1ª pessoa) [medido]. |
| | Curva por cena | A tabela 3 do `SKILL.md`: aflição → costume → caso anterior → escada → ponto mais baixo → virada → eco. |
| | Premissa e pergunta | Logline: "Em [lugar], se [ação comum], [castigo]; hoje é a vez do Kromo". Pergunta: "como ele vai escapar?" (e, no fundo, "o que essa regra é de verdade?"). |
| | Personagens | O Kromo (esperto, com medo, não desiste); a âncora de afeto (Ana, irmão, avô); o caso anterior com nome; o monstro (segue regras). |
| | Regras do mundo | A regra é física e visível; vale para todos; tem uma brecha lógica que a própria regra permite. O que **nunca** acontece: a virada vir do nada (a pista sempre antes de 50%). |
| | Série e continuidade | Fixo: o Kromo, a voz Killua, a legenda, o padrão B. Varia: o lugar, a regra, o monstro, a abertura da 1ª frase. |
| Forma | Linguagem visual e sonora | V inteira; neste formato: noite azul no medo e luz quente no alívio, estátua de pedra, monstro caprichado. S inteira; fundo Numbers ou 7 Weeks C. |
| | Meio e recursos | 3D no Blender com os bonecos de blocos (skill `kromo-blocos-3d`), PC com RTX 5060 Ti; voz na ElevenLabs; mixagem e postagem na NUVEM. |
| | Formato e duração | Vertical 1080x1920, 60 qps; 140 a 160 s (o formato medido: 134 a 170 s em 15 de 16). |
| | Funções das referências | Baseplate: abertura com regra e reação, planos de detalhe do monstro. KirbyFloats e Volze: câmera que viaja, escala. Zennik: gigantes. Custki: português, perseguição. Nada de história ou fala. |
| Entrega | Orçamento e prazo | Sem gastar Robux nem dinheiro [usuário]; créditos da ElevenLabs só para a narração. Onde caprichar: o monstro e a abertura. Onde simplificar: cenários repetidos. |
| | Direitos e licenças | Música do canal (`cerebro/musicas-3d.md`, Burning Memory proibida); efeitos do Mixkit; modelos do Sketchfab CC BY com crédito; Poly Haven CC0. Registro por entrega no manifesto (R05). |
| | Embalagem e distribuição | Título com "| Animação Roblox", até 90 caracteres, testando 3 a 6 palavras em maiúsculas; horários de `cerebro/postagem.md`. A capa mostra a regra, não um spoiler da virada. |
| | Critério de pronto | Passou toda a rotina "Antes de entregar" do `SKILL.md`, incluindo o teste do gênero e a conferência das ações. |

## 2. Os controles (Bíblia C4: 15 controles; o prefixo "Bíblia C4" separa estes dos IDs do catálogo)

| Controle | Escolha neste formato | Cena de referência | Sinal de excesso |
|---|---|---|---|
| Bíblia C4 V-01 · Ritmo de montagem | médio: 17 a 26 cortes por minuto [usuário, 26/12/2026]; corte no fim da frase por padrão | a escada: um degrau por plano | plano com menos de 1 s fora da sequência do monstro |
| Bíblia C4 V-02 · Densidade de informação | baixa: uma regra, um castigo, uma pista | o caso anterior mostra o castigo uma vez, claro | duas regras ou duas pistas novas na mesma frase |
| Bíblia C4 V-03 · Intensidade emocional | média | o ponto mais baixo: Kromo sozinho, todos contra | choro sem alívio por mais de 15 s |
| Bíblia C4 V-04 · Clareza x ambiguidade | claro no fim; o mistério fica no meio | a virada explica a pista em 1 frase | virada que precisa de 2 frases para entender |
| Bíblia C4 V-05 · Proporção de humor | baixa: 1 piada seca a cada 30–60 s | um costume absurdo do lugar | piada na virada ou no castigo |
| Bíblia C4 V-06 · Realismo e física (aparência em V, comportamento em C) | aparência: blocos com acabamento de render; comportamento: físico real (contato, peso, força) | a estátua de pedra com a expressão congelada | boneco que atravessa objeto, corda que não estica |
| Bíblia C4 V-07 · Movimento de câmera | sempre andando, aproximação lenta; ≤ 25% planos parados | monstro atrás, Kromo na frente, câmera subindo | tremida ou chicote fora de impacto |
| Bíblia C4 V-08 · Paleta e contraste | cor viva, saturação 0,45–0,65; noite azul, não preta | noite azul com lanterna quente | névoa cinza na cena toda (saturação perto de 0,30) |
| Bíblia C4 V-09 · Presença da música | contínua e baixa (padrão B) | Numbers por baixo da fala | música que cobre palavra |
| Bíblia C4 V-10 · Faixa dinâmica do som | comprimida (−11 LUFS), picos ≤ −1 dBTP | efeito na palavra do castigo | silêncio longo "de terror" (o formato não tem pausa longa) |
| Bíblia C4 V-11 · Complexidade narrativa | linear, um protagonista | | flashback dentro de flashback |
| Bíblia C4 V-12 · Linguagem verbal | frases curtas, vocabulário de criança | "Ninguém nunca voltou." | palavra difícil sem imagem que explique |
| Bíblia C4 V-13 · Violência, susto e perigo | simbólico: transformação e "ser levado" | virar pedra | sangue, ferida, susto de volume |
| Bíblia C4 V-14 · Duração e ponto de corte | 140–160 s; corta na última frase, sem tela calada | última palavra a 0,1–2,5 s do fim | final com mais de 3 s sem fala |
| Bíblia C4 V-15 · Texto na tela | só a legenda, uma palavra por vez; texto dentro do mundo só se for a regra (placa, recibo) | a placa da regra | grafismo por cima da imagem |

## 3. A ficha do gênero (Bíblia C5, ajustada para este formato)

| Aspecto | Neste formato |
|---|---|
| Promessa | Medo controlado e a virada que muda tudo. |
| Motor | A regra que castiga e a pergunta "como o Kromo escapa?". |
| Estrutura e ritmo | O molde de 9 passos (`SKILL.md`, tabela 3); escada de 3; ondas de tensão com piada curta para respirar. |
| Imagem | Regra e reação no mesmo frame; monstro em escala; detalhes do monstro em planos curtos; câmera que se aproxima. **Diferente da Bíblia:** o formato mostra o monstro cedo (8 de 16 até 18%) em vez de esconder; vale escolher um dos dois jeitos. |
| Som | Fala contínua do 1º ao último frame; música baixa; efeitos presos às palavras. **Diferente da Bíblia:** sem silêncio longo. |
| Atuação | Rosto exagerado (V, parte 2) e corpo com ação física real nos momentos-chave; reação que troca quando a emoção troca. |
| Limites | Transformação, nunca ferida; monstro que assusta sem nojo. |
| Recompensa | A virada que confirma a pista; a última frase que ecoa o começo. |
| Erro típico | Virada sem pista; monstro feio demais ([hipótese]: o S15 v1 ficou perto de 50% de retenção, mas mudou várias coisas ao mesmo tempo, então não prova a causa, revisão R10); pausas longas; "Nesta cidade" em todo vídeo. |
| Teste decisivo | Sem o susto final, a cena anterior já dá aflição? E uma pessoa de fora explica a regra, o perigo e a virada depois de ver uma vez, sem legenda? |

**Os 40 invariantes da Bíblia (C3)** continuam valendo inteiros; os mais ligados a este formato: I-05 (a vitória usa algo preparado antes:
a pista) e I-14 (o mundo tem regras que não se quebram por conveniência).

## 4. Exemplos e contraexemplos

- **Abertura certa** (inventada): frame 1, a padeira vira estátua de pedra enquanto o Kromo, no balcão, abre a boca em "O"; a voz: "No meu
  bairro, quem fala mentira vira pedra. E eu acabei de mentir."
- **Abertura errada:** vista da cidade com música e a regra só falada aos 3 s (a regra não está na imagem e o Kromo não reage).
- **Virada certa:** a pista (o monstro só pega quem está sozinho) foi dita aos 30 s; aos 130 s o Kromo segura a mão da Ana e o monstro para.
- **Virada errada:** o monstro "decide ir embora" sem pista nenhuma.
