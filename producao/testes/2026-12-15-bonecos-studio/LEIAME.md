# Os 4 bonecos no Roblox Studio (15/12/2026): 1ª versão, sem avaliação do usuário

Corpo R15 "Blocky com Mãos", cabeça clássica e roupas 3D do catálogo, só vestidas em NPC: nada foi comprado.
Refazer: com um lugar aberto no Studio, rodar `montar_bonecos.luau` pelo `execute_luau` (modo Edit). Cria
`Workspace.Bonecos_S04`. Os itens do script foram conferidos contra os bonecos montados; o arquivo em si não foi rodado inteiro.
O lugar (Place1) não estava salvo: o primeiro salvamento só o usuário faz (Ctrl+S).

## Diferente do pedido [observado]

- **Todos:** é R15 (a base definitiva parece R6); mangas muito largas e quadradas; rosto padrão, sem expressão.
- **Kromo:** boné quase de frente, não de lado; verde escuro; o capuz e a mochila mal aparecem; a sola branca não aparece.
- **Nina:** faltam sardas, meias listradas e joelheiras; a aba do boné aparece de um lado.
- **Seu Gervásio:** polo com 2 etiquetas borradas e calça azul mais clara, no lugar do macacão; botina quase preta.
- **Professora:** moletom roxo fechado, no lugar do casaco aberto com blusa clara; saia até o chão.

## Próximo

1. Ouvir o usuário e trocar as peças acima (busca: `AvatarEditorService:SearchCatalog`, funciona no modo Edit).
2. Exportar cada boneco ("Export Selection", .obj) e levar ao Blender: ainda não testado.
