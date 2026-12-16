# Os bonecos do Roblox Studio dentro do Blender (15/12/2026)

A cena do armário do S04 em **plano único, 29 s**, com os 4 bonecos do Studio no lugar dos que eram feitos por código.
Vídeo de prévia (540x960, 30 qps, com voz, música, efeitos e legenda). **O usuário ainda não avaliou.**
Página privada: https://claude.ai/artifact/Q8BNhZmA8EP58gBGAxRYA3 (arquivo `pagina.html`). Cópia do vídeo: `Projetos\Kromo3D\kromo-cartola-previa.mp4` (a anterior: `kromo-bonecos-studio-previa.mp4`).

## O Kromo de cartola (15/12/2026)

"Estou achando o kromo muito genérico. Eu quero ele sem roupas com uma cartola pequena. Arrume o cabelo dele para não
atravessar o chapéu e uma gravata borboleta. A cartola preta e a gravata vermelha" e "Quero a cartola 40% Maior e as pernas
menores. essa proporção" (a `cerebro/biblia/referencias-r6/kromo-novo-ref.jpg`) [usuário].

- `kromo_cartola.py` monta o boneco; `conferir_cartola.py` tira as fotos. Do modelo exportado ficam só as mãos e o cabelo.
- Proporção [medido na imagem]: perna 39% da altura, tronco 35%, cabeça 25%, largura com os braços 55%.
- "Sem roupas" = sem peças 3D de roupa. As cores chapadas do boneco clássico (tronco verde, pernas grafite) são [minha
  escolha]: ele é um menino de uns 11 anos e não fica com o corpo todo na cor da pele.
- A legenda desceu de 62% para 74% da altura, para não tapar o rosto. O `cena.py` pula quadros que já existem: apagar antes
  de refazer um trecho.

## Como rodar

| Arquivo | O quê |
|---|---|
| `bonecos_studio.py` | Importa o boneco exportado, põe esqueleto (15 juntas + 30 ossos dos dedos), dobra cotovelo e joelho e troca a cabeça pela que muda de expressão |
| `esqueletos.json` | Juntas, dedos e medidas lidas do Studio |
| `conferir.py` | Fotos de prova: `blender -b --python conferir.py -- SAIDA` |
| `cena.py` | A cena: `blender -b --python cena.py -- SAIDA [--previa] [--tempos 0.5,3.6] [--quadros 1-300]` |
| `montar.py` | Junta quadros, voz, música, efeitos e legenda: `python montar.py PASTA_QUADROS SAIDA.mp4 --qps 30` |

`blender` = `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`. História, câmera e expressões vêm de
`../2026-12-15-kromo-plano-unico/`; o cenário e o som, de `../2026-12-15-kromo-r6/` (essas pastas não mudaram).

**As malhas ficam fora do git**, em `C:\Users\Pichau\Desktop\Projetos\Kromo3D\bonecos-export\<nome>\`: são peças de
criadores do Roblox e este repositório é público. Outro lugar: variável `KROMO_BONECOS`.

## Como exportar do Studio

1. Abrir `Projetos\Kromo3D\bonecos-s04.rbxlx` no Studio.
2. Pela ponte (`execute_luau`, modo Edit): `Selection:Set({modelo})` e, num `task.delay(1, ...)`,
   `PluginManager():ExportSelection('')`.
3. Abre a janela "Exportar seleção": digitar o caminho `bonecos-export\<nome>\<nome>.obj` e salvar (controle da tela).

O menu Arquivo e o botão direito não abrem pelo controle da tela; este caminho dispensa os dois. Nada foi comprado.

## Ferramentas para recriar

Roblox Studio (bonecos), Blender 5.3.1 com Eevee (cena e render), ffmpeg (montagem).

## Diferente do pedido ou a melhorar [observado]

- O cenário ainda é simples, feito por código: sem modelos do Sketchfab nem texturas e luz (HDRI) do Poly Haven.
- A cabeça usa os rostos desenhados por código (para mudar de expressão), não o rosto exportado do Studio. As sardas da
  Nina são dessa cabeça.
- Corpo R15 (cotovelo e joelho), não R6.
- As diferenças de roupa da lista de `../2026-12-15-bonecos-studio/LEIAME.md` continuam.

## Próximo passo

Ouvir a avaliação do usuário. Depois: cenário com Sketchfab e Poly Haven, ajustes e a versão final (1080x1920, 60 qps).
