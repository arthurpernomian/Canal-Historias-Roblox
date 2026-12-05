# Tutorial: ligar o Google Cloud aos canais (para eu postar sozinho)

Feito em 05/12/2026, com as páginas oficiais do Google conferidas nesse dia
(lista no fim). São uns 15 minutos, uma vez só. Dá para fazer no computador
(no celular a tela do Google Cloud fica apertada).

**Resumo:** um projeto do Google Cloud serve para **todos os seus canais**.
Cada canal só precisa de uma autorização própria (a parte 5, uns 2 minutos
por canal).

---

## Parte 1. O projeto

1. Abra **console.cloud.google.com** com a sua conta Google (a mesma dos canais).
2. No alto da tela, clique no seletor de projeto e depois em **New project**
   (Novo projeto).
3. Nome: `postagem-canais`. Clique em **Create**. Espere uns segundos e
   confira se o projeto novo está selecionado no alto da tela.

## Parte 2. Ligar a API do YouTube

1. Menu (☰) → **APIs & Services** → **Library** (Biblioteca).
2. Busque **YouTube Data API v3**, abra e clique em **Enable** (Ativar).

## Parte 3. A tela de autorização (Google Auth Platform)

1. Menu (☰) → **Google Auth Platform** → **Branding** → **Get started**.
2. Preencha:
   - **App name:** `Postagem dos canais`
   - **User support email:** o seu e-mail → **Next**
   - **Audience:** escolha **External** (não escolha "Personal": ela não deixa
     mudar depois e talvez não funcione com vários canais) → **Next**
   - **Contact information:** o seu e-mail → **Next**
   - Marque "I agree to the Google API Services: User Data Policy" →
     **Continue** → **Create**.
3. **Data Access** → **Add or remove scopes**. Marque estas três (se não
   aparecerem na tabela, cole as linhas inteiras em **Manually add scopes** e
   clique em **Add to table**), depois **Update** e **Save**:
   - `https://www.googleapis.com/auth/youtube.upload`
   - `https://www.googleapis.com/auth/youtube.force-ssl`
   - `https://www.googleapis.com/auth/yt-analytics.readonly`

   A primeira sobe os vídeos. A segunda troca a thumbnail, as legendas e as
   playlists. A terceira só lê as estatísticas (visualizações, retenção),
   para melhorar os próximos vídeos; precisa da YouTube Analytics API ligada.
   Não marque mais nada [usuário, 05/12/2026].
4. Antes de publicar, o Google pede, em **Branding**: a **página inicial**
   `https://arthurpernomian.github.io/`, a **política de privacidade**
   `https://arthurpernomian.github.io/privacidade.html` (o campo dos Termos de
   Serviço fica vazio) e, em **Domínios autorizados**, `arthurpernomian.github.io`
   (sem `https://`). As duas páginas estão no repositório público
   `arthurpernomian/arthurpernomian.github.io` (GitHub Pages, branch `main`),
   criado pelo usuário em 05/12/2026. Salve.
5. **Audience** (em português, **Público-alvo**) → no quadro "Status da
   publicação", **Publish app** (**Publicar app**) → **Confirm**. O app passa de "Testing" para
   **"In production"**. **Este passo é importante:** em "Testing", a
   autorização vence a cada 7 dias. Como o app é só seu, ele não precisa da
   verificação do Google. Na hora de autorizar, vai aparecer um aviso "app não
   verificado", e isso é normal.

## Parte 4. A chave do programa (o "cliente")

1. **Google Auth Platform** → **Clients** → **Create client**.
2. **Application type:** **Web application**. **Name:** `postagem`.
3. Em **Authorized redirect URIs**, clique em **Add URI** e cole:
   `https://developers.google.com/oauthplayground`
4. Clique em **Create**. Vão aparecer o **Client ID** e o **Client secret**.
   **Copie os dois agora para um lugar seguro** (um bloco de notas do
   celular serve), porque o Google mostra o secret só desta vez. Não mande
   os dois no chat.

## Parte 5. Autorizar cada canal (repita para cada canal)

1. Abra **developers.google.com/oauthplayground**.
2. Clique na engrenagem ⚙ (no canto de cima, à direita) → marque **Use your
   own OAuth credentials** → cole o **Client ID** e o **Client secret** →
   feche a janelinha.
3. À esquerda, no campo "Input your own scopes", cole:
   `https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.force-ssl https://www.googleapis.com/auth/yt-analytics.readonly`
   e clique em **Authorize APIs**.
4. Escolha a sua conta e **escolha o canal** (por exemplo, Kromoverso). No
   aviso "app não verificado", clique em **Avançado** e depois em **Acessar
   Postagem dos canais**. Depois clique em **Continuar** e **Permitir**.
5. De volta ao Playground, clique em **Exchange authorization code for
   tokens**. Copie o **Refresh token** (começa com `1//`). Ele é a
   autorização daquele canal e não vence sozinho. Só para de funcionar se
   ficar 6 meses sem uso ou se você tirar o acesso.

## Parte 6. Guardar as chaves no ambiente da nuvem (você mesmo faz)

As chaves não vão para o chat nem para o repositório. Você mesmo as coloca no
ambiente:

1. No título desta sessão, abra o menu do ambiente
   **"Canal-Hist-rias-Stickerman"** → **Edit** → **Environment variables**.
2. Adicione (uma por linha):
   ```
   YT_CLIENT_ID=o Client ID
   YT_CLIENT_SECRET=o Client secret
   YT_TOKEN_KROMOVERSO=o Refresh token do Kromoverso
   ```
   Para outro canal, adicione mais uma linha `YT_TOKEN_NOMEDOCANAL=...`.
3. Salve e me avise. Elas passam a valer na **próxima sessão**.
   Antes de postar, eu confiro com o YouTube qual canal cada chave abre.

Atenção: essas variáveis ficam visíveis para quem usa este ambiente. Como ele
é pessoal, só você usa.

## Parte 7. Uma vez por canal, no YouTube Studio

- **Verificar o canal pelo celular:** Studio → Configurações → Canal →
  **Qualificação para recursos**. Sem isso o YouTube não aceita vídeo com mais
  de 15 minutos nem thumbnail personalizada.
- **Conteúdo para crianças:** Studio → Configurações → Canal →
  Configurações avançadas → **"Não, este canal não é para crianças"**. Igual
  ao Custki, que tem comentários ligados em todos os vídeos [observado].

---

## O que mudou em 2026 (muito tutorial antigo está errado)

- **Desde 02/11/2026**, um projeto sem auditoria já consegue subir vídeo
  público, não listado ou agendado. Antes, o vídeo ficava travado em privado.
  A auditoria só é necessária para ter mais cota.
- **A cota é do projeto**, dividida entre todos os canais:
  - até 100 envios de vídeo por dia;
  - 10.000 unidades por dia para o resto (thumbnail = 50, legenda = 400,
    mudar título = 50).

  Isso dá folga para vários canais com 3 vídeos por semana e Shorts.
- O "Client secret" só aparece uma vez. Um cliente que fica 6 meses sem uso é
  apagado.

## As fontes (conferidas em 05/12/2026)

- Cota e custos: developers.google.com/youtube/v3/determine_quota_cost e
  developers.google.com/youtube/v3/revision_history
- Fim do "travado em privado": developers.google.com/youtube/v3/guides/quota_and_compliance_audits
- Os 7 dias do modo Testing: developers.google.com/identity/protocols/oauth2
- Tipos de público (External, Personal): support.google.com/cloud/answer/13464323
- O segredo que só aparece uma vez: support.google.com/cloud/answer/15549257
- Tela de consentimento e cliente: developers.google.com/workspace/guides/configure-oauth-consent
  e developers.google.com/workspace/guides/create-credentials
- Verificação do canal: support.google.com/youtube/answer/171664
