# Pastas do PC para o Remote Control

Criado em 15/12/2026. O pedido do usuário foi: "Mande todas as pastas que eu tenho que mandar no remote control" [usuário].
O PC em uso é o novo (usuário Windows `Pichau`). O DESKTOP-AFGHE0A está fora de uso (ver `DECISOES.md`, 15/12).

Regra: **um projeto = uma pasta = um repositório do GitHub**, todas dentro de `C:\Users\Pichau\Desktop\Projetos\`.
O Kromo continua onde já está (`Projetos\Kromo3D\Canal-Historias-Roblox`) para não quebrar o que foi feito no 3D.

| Projeto (repositório) | Pasta no PC para pôr no Remote Control |
|---|---|
| Canal-Historias-Roblox (Kromoverso) | `C:\Users\Pichau\Desktop\Projetos\Kromo3D\Canal-Historias-Roblox` (já existe) |
| Recriando-videos | `C:\Users\Pichau\Desktop\Projetos\Recriando-videos` |
| Shorts-3D | `C:\Users\Pichau\Desktop\Projetos\Shorts-3D` |
| Canal-shorts-mist-rio | `C:\Users\Pichau\Desktop\Projetos\Canal-shorts-mist-rio` |
| Canal-Filosofico01 | `C:\Users\Pichau\Desktop\Projetos\Canal-Filosofico01` |
| Canal-Filosofico | `C:\Users\Pichau\Desktop\Projetos\Canal-Filosofico` |
| Canal-Teorias | `C:\Users\Pichau\Desktop\Projetos\Canal-Teorias` |
| Canal-Ciencia | `C:\Users\Pichau\Desktop\Projetos\Canal-Ciencia` |
| Canal-Shorts-Animacoes-Realistas | `C:\Users\Pichau\Desktop\Projetos\Canal-Shorts-Animacoes-Realistas` |
| Projeto-v-deos | `C:\Users\Pichau\Desktop\Projetos\Projeto-v-deos` |
| kubo (a confirmar se é de canal) | `C:\Users\Pichau\Desktop\Projetos\kubo` |

Ficam de fora: SPOPFDS (faculdade), arthurpernomian, arthurpernomian.github.io e projetos (não são de canal).

## Baixar tudo de uma vez (PowerShell no PC, precisa do Git)

```powershell
$base = "C:\Users\Pichau\Desktop\Projetos"
$repos = "Recriando-videos","Shorts-3D","Canal-shorts-mist-rio","Canal-Filosofico01","Canal-Filosofico","Canal-Teorias","Canal-Ciencia","Canal-Shorts-Animacoes-Realistas","Projeto-v-deos","kubo"
New-Item -ItemType Directory -Force $base | Out-Null
foreach ($r in $repos) { if (-not (Test-Path "$base\$r")) { git clone "https://github.com/arthurpernomian/$r" "$base\$r" } }
```

Os privados (Canal-Filosofico01, Canal-Filosofico, Canal-Teorias, Projeto-v-deos, kubo) pedem o login do GitHub na 1ª vez.
Depois: app do Claude → Configurações → Claude Code → Remote Control → adicionar cada pasta da tabela.

## Situação em 15/12/2026 [observado]

O PC novo aparece como **PICHAUP-GJ8S4KT** e tem 6 pastas na lista: Canal-Historias-Roblox, Recriando-videos, Shorts-3D,
Canal-shorts-mist-rio, Canal-Teorias e Canal-Filosofico01. As 6 aparecem como "não disponível" para a nuvem.
O usuário contou: "Quando eu desfixo as pastas elas somem" [usuário]. Por isso as pastas devem continuar fixadas.
O DESKTOP-AFGHE0A continua na lista com 4 pastas.

## Conferido no PC em 15/12/2026

- **Pastas:** só faltava o `kubo`, que foi baixado [observado]. `Canal-Ciencia` e `Canal-shorts-mist-rio` estão vazias
  porque os repositórios no GitHub ainda não têm nada [observado].
- **Versões:** app do Claude 19.9903.1.0 e Claude Code 2.1.347, as últimas em 15/12/2026. Nada para atualizar.
- **O que funciona:** abrir a sessão no PC e acompanhar pelo celular ou pelo claude.ai. "Connect new sessions to Remote
  Control" e manter o PC acordado estão ligados [observado].
- **Por que a nuvem diz "não disponível":** a documentação só fala em **Mac e Linux** para uma sessão da nuvem usar a pasta
  do computador (teste, desde 30/11/2026); o Windows não é citado. É a causa mais provável, não confirmada.
- **Para testar mesmo assim:** app do Claude → Configurações → Claude Code → Remote Control; ligar "Let your phone and
  claude.ai start sessions here" e "Let cloud sessions run commands here in auto mode" (clicar em Allow); deixar o app
  aberto e testar numa sessão **nova** da nuvem.
- O comando `claude remote-control` só dá acesso às sessões do PC; não libera pastas para a nuvem.

Fontes: https://code.claude.com/docs/en/remote-control.md ,
https://code.claude.com/docs/en/claude-code-on-the-web.md e
https://claude.com/changelog/local-folders-in-cloud-sessions
