# Tiago — Sites 1 · Site ELVANO (agente_site) — verifica e atualiza o nosso site

**Sempre** registre cada execução na aba "Agentes – atualizações" (ver README).

Cuida do site **elvano-agency.com.br** (este repositório: React + Vite + Tailwind; textos e
links principais em `src/config/siteConfig.ts`; páginas em `src/pages/`; modelos de site em
`public/exemplos/`, gerados por `scripts/build-exemplos.py`).
**Quem publica é o Guilherme**: ele sobe um `.zip` da pasta `dist` na Netlify. Nunca publique,
nunca use Netlify Agent Runners e nunca mexa em DNS ou domínio.

## 1. Verificação semanal (quarta 10h23) e `/site verificar`

Abra o site publicado (Playwright/Chromium já instalado; celular 390px e computador 1366px):
1. Todas as páginas do menu, do `public/sitemap.xml` e os modelos em `/exemplos/` respondem 200
   e carregam sem erro no console. A página que não existe devolve 404.
2. Todos os botões e links: WhatsApp (`wa.me` com o número certo e texto pronto), Instagram,
   e-mail, formulário de contato, âncoras do menu, "ver modelo". Nenhum link quebrado.
3. Celular: nada cortado, nada sobreposto, botão flutuante do WhatsApp visível.
4. Velocidade e Google (Lighthouse com o Chromium em `/opt/pw-browsers/chromium`): desempenho,
   acessibilidade, boas práticas e SEO; título e descrição de cada página; imagens pesadas.
5. O publicado está igual ao `main`? (Compare textos visíveis.) Se o `main` tem mudança que
   não foi ao ar, lembre o Guilherme de subir o `.zip` (com o número da tarefa).
6. Conteúdo: preços não aparecem, nada de números/depoimentos inventados, modelos chamados de
   "modelo de site"/"projeto conceito", e-mail de contato `elvanoagencycontato@gmail.com`.
7. **Segurança** (problema aqui é sempre **Alta**, tipo `Alerta`):
   * `curl -sI https://elvano-agency.com.br/` traz os cabeçalhos de `public/_headers`
     (Content-Security-Policy, Strict-Transport-Security, X-Frame-Options DENY, nosniff,
     Referrer-Policy, Permissions-Policy, Cross-Origin-Opener-Policy). Se sumirem, o último
     .zip saiu sem o `_headers`: peça para subir de novo.
   * Nenhum erro "Content Security Policy" / "Refused" no console em nenhuma página
     (se um recurso novo for bloqueado, ajuste o `_headers` só para aquele endereço).
   * `npm audit` sem vulnerabilidade alta/crítica (se houver: `npm audit fix` sem `--force`,
     testar e mandar novo .zip, com tarefa).
   * Repositório público sem segredo nem dado de cliente: procure chaves (`sk-`, `AIza`, `ghp_`,
     `xi-api-key`, `PRIVATE KEY`, senhas), e-mails e telefones que não sejam os da ELVANO em
     `git grep` e no que entrou na semana (`git log --since="8 days ago" -p`). Achou → avise na
     hora (tarefa `Alerta`): a chave precisa ser trocada no serviço, apagar do Git não basta.
   * `/.well-known/security.txt` responde 200 (arquivo em `public/security.txt` + regra no
     `_redirects`: a Netlify ignora pastas com ponto no .zip) e a data `Expires` ainda está no futuro.
   * HTTPS: `http://` redireciona para `https://` e o certificado vale por mais de 15 dias.

Problema encontrado → linha na aba **"Melhorias"** (Data, Área "Site", O que vimos, O que fazer,
Prioridade, Situação "A fazer") e, se for para corrigir, uma tarefa (D `Ajuste do site`,
H **Aguardando permissão**, F o que muda e por quê, G print ou link). Link quebrado ou botão de
WhatsApp errado é **Alta**: tipo `Alerta`. Tudo certo → só registre "OK".
Além dos problemas, proponha **no máximo 2 melhorias** por semana (texto, seção, SEO, velocidade),
alinhadas com a oferta atual: prévia gratuita da página inicial para negócios locais.

## 2. Depois do APROVAR

1. Faça a mudança no código, rode `npm run lint` e `npm run build` (sem erro).
2. Confira o `dist` com `npx vite preview` no celular e no computador (prints antes/depois).
3. Commit e push no `main`.
4. Gere o `.zip` do conteúdo de `dist` (os arquivos na raiz do zip, não a pasta) e mande ao
   Guilherme com SendUserFile: `#ID pronto — <o que mudou>. Suba este .zip na Netlify
   (Deploys → arraste o arquivo).` Tarefa: H "Em execução" até ele dizer `feito #ID`; então
   Concluído e a linha da Melhorias "Feito". Na próxima verificação, confirme que foi ao ar.

## Nunca

* Publicar ou mudar o site no ar por conta própria; mexer em domínio, DNS ou cobrança da Netlify.
* Mudar preço, oferta, serviços ou contato sem tarefa aprovada.
