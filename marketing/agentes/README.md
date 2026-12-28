# Agentes da ELVANO

> **PAUSA DE FESTAS (23/12/2026 a 04/01/2027), pedida pelo Guilherme:** nenhuma abordagem
> nova a negócios (WhatsApp, ligação, Direct de prospecção) até 05/01/2027. O Bruno está pausado
> e volta em 05/01; leads em aguardo voltam no resumo das 08h52 de 05/01. Instagram (posts,
> stories e respostas a comentários de quem nos procurou) continua normal, sempre com aprovação.
> Remover este aviso em 05/01.

Onze agentes em quatro áreas (Instagram 4, Sites 4, Prospecção 1, Gestão 2), cada um com nome e função (lista completa também na aba **"Agentes – equipe"**). **A planilha "ELVANO – Prospecção"**
(ID `1v5vVLIykHbH2Q8h2xlnT5QOqACMfnj5zu8u69PEK-XY`) **é o único lugar de controle**:
nenhum agente cria outra planilha, documento ou controle paralelo. Duas abas são dos agentes:

* **"Agentes – tarefas"** — o "banco de estado": cada tarefa tem um ID (#100, #101…) e um status.
* **"Agentes – atualizações"** — o diário: **toda execução de todo agente registra uma linha**,
  mesmo quando não houve nada a fazer (ver "Registro obrigatório" abaixo).

O "Painel" mostra os contadores, a última atualização de cada agente e o guia de comandos.

O Guilherme fala com os agentes **por este chat do Claude Code** (é aqui que chegam os
resumos e os pedidos de permissão). O WhatsApp continua manual: os agentes preparam as
mensagens com link pronto e **ele mesmo envia**.

**Instagram — 4 agentes** (o antigo agente do Instagram dividido em 3 + o Meta Ads separado)

| Agente | Código | O que faz | Quando roda |
|---|---|---|---|
| **Helena** — Instagram 1 · Estrategista | `agente_estrategista` | Pesquisa o que está bombando, verifica os posts, equilibra Crescimento x Leads, escolhe dia e hora, orienta o 2 e o 3, entrega o plano do dia e publica no horário aprovado | 08h17 + publicação no horário aprovado |
| **Lucas** — Instagram 2 · Alcance | `agente_alcance` | Posts de crescimento e reconhecimento da marca | seg. e qui. 09h23 |
| **Marina** — Instagram 3 · Conversão | `agente_conversao` | Posts que trazem leads + respostas a comentários com palavra-chave | todo dia 09h47 (conteúdo seg. e qui.) |
| **Rafael** — Instagram 4 · Meta Ads | `agente_meta` | Parte paga: analisa e planeja as campanhas, sem mexer no Gerenciador (começa 20/01) | sob pedido + 12/01 |

**Sites — 4 agentes** (1 cuida do site da ELVANO + 3 para sites de clientes)

| Agente | Código | O que faz | Quando roda |
|---|---|---|---|
| **Tiago** — Sites 1 · Site ELVANO | `agente_site` | Verifica o nosso site (páginas, botões, WhatsApp, celular, velocidade, Google), propõe e aplica melhorias aprovadas e entrega o .zip para o Guilherme subir | quarta 10h23 + `/site` |
| **Júlia** — Sites 2 · Ideias | `agente_ideias` | Entende o cliente, pesquisa referências e monta o briefing | `/cliente` |
| **Clara** — Sites 3 · Design | `agente_design` | Cria o visual (cores, fontes, layout, celular e computador) com prévia | depois do briefing aprovado |
| **Diego** — Sites 4 · Desenvolvimento | `agente_dev` | Constrói o site funcionando (botões, WhatsApp, formulário, mapa, downloads), testa e entrega o .zip | depois do design aprovado |

Projetos de clientes: aba **"Sites – projetos"** (uma linha por projeto, com a etapa) e pasta
`projetos-clientes/<slug>/` (sem dados pessoais: o repositório é público).

**Prospecção — 1 agente**

| Agente | Código | O que faz | Quando roda |
|---|---|---|---|
| **Bruno** — Prospecção · Leads da região | `agente_prospeccao` | Encontra negócios da região e prepara a abordagem por WhatsApp (o Guilherme envia) | seg. a sex. 07h37 |

**Gestão — 2 agentes** (cuidam de todos os outros)

| Agente | Código | O que faz | Quando roda |
|---|---|---|---|
| **Sofia** — Gestão 1 · Executivo | `agente_executivo` | Interface com o Guilherme: resumos, pedidos de aprovação com número, lê APROVAR / RECUSAR / EDITAR | 08h52 e 18h52 + sempre que ele escrever |
| **Otávio** — Gestão 2 · Auditor | `agente_auditor` | Confere se tudo rodou e saiu no horário, cobra atrasos, roda de novo o que falhou, escala alertas | 14h41, 17h41 e 21h41 |

Nas mensagens ao Guilherme, cada agente aparece pelo nome humano e a função
(ex.: "Helena (Estrategista) preparou o plano de hoje"); nas abas, use o código.

Ordem de um dia: 07h37 Prospecção → 08h17 Estrategista (plano do dia) → 08h52 Executivo
(resumo + pedidos com número) → 09h23 Alcance / 09h47 Conversão → publicação no horário
aprovado → 14h41 / 17h41 / 21h41 Auditor → 18h52 Executivo.

Instruções de cada agente: `agente_<nome>.md` nesta pasta. As tarefas agendadas leem
esses arquivos a cada execução, então mudar o arquivo muda o comportamento do agente.

## Aba "Agentes – tarefas"

| Coluna | Conteúdo |
|---|---|
| A ID | Número sequencial a partir de 100 (próximo = maior ID + 1) |
| B Criada em | dd/mm/aaaa hh:mm (horário de Brasília) |
| C Agente | agente_executivo, agente_auditor, agente_estrategista, agente_alcance, agente_conversao, agente_meta, agente_site, agente_ideias, agente_design, agente_dev, agente_prospeccao |
| D Tipo | Ex.: Plano do dia, Post novo, Ajuste de post, Resposta a comentário, Lead, Campanha, Pedido manual, **Alerta** |
| E Título | Uma linha |
| F Detalhe / o que precisa de você | O texto que será aprovado (mensagem, legenda, plano) ou a pergunta |
| G Prévia / link | Link da prévia, da imagem ou do WhatsApp com texto pronto |
| H Status | Pendente · Aguardando permissão · Aprovado · Em execução · Concluído · Recusado · Falhou · Cancelado |
| I Prazo | dd/mm/aaaa (opcional) |
| J Decidido em | Quando o Guilherme aprovou ou recusou |
| K Concluído em | Quando terminou |
| L Cobranças | Quantas vezes o auditor cobrou |
| M Observações | Histórico curto: "Pedido enviado 22/12 18:52", erros, motivo da recusa, versões |

## Registro obrigatório (todos os agentes, toda execução)

Ao terminar, acrescente **uma linha** na aba "Agentes – atualizações" (depois da última preenchida):

| A Data e hora | B Agente | C O que fez | D Resultado | E Tarefas (#ID) | F Detalhe / links |
|---|---|---|---|---|---|
| dd/mm/aaaa hh:mm (Brasília) | agente_… | 1–2 frases | OK · Nada a fazer · Precisa de você · Alerta · Falhou | #IDs envolvidos | links, erros |

Vale também quando o Guilherme dá um comando no chat (APROVAR, EDITAR, /leads…): registre
o que foi feito. Se a execução falhar no meio, registre "Falhou" com o erro.

### Caminho de uma tarefa

```
Pendente ──► Em execução ──► Concluído
   │                 └──► Falhou ──► (auditor tenta de novo) ──► Aprovado/Pendente
   └──► Aguardando permissão ──► Aprovado ──► Em execução ──► Concluído
                 │      ▲
                 │      └── EDITAR #ID (volta a esperar aprovação com o texto novo)
                 └──► Recusado
```

* Toda ação **externa ou crítica** (publicar, mandar mensagem a um lead, mexer em anúncio,
  gastar créditos) nasce como **Aguardando permissão**. Nada pula essa etapa.
* Trabalho interno (pesquisar, gerar rascunho, montar relatório) pode nascer **Pendente**.
* Os posts e stories diários ficam nas abas "Instagram – calendário" (com as colunas
  N **Objetivo** = Crescimento/Leads e O **Horário**) e "Instagram – stories"; só saem com
  Aprovado. As tendências e orientações do Estrategista ficam na aba "Instagram – estratégia".

## Regras fixas do Guilherme (valem para todos os agentes)

1. Ele aprova tudo antes de ir ao ar. Sem resposta = não faz.
2. No máximo **um post no feed por dia**; os 2 stories do dia só depois do post.
3. A ELVANO não usa Google Ads. **Nunca criar, ativar, aprovar ou impulsionar anúncios**
   (Meta ou Google) sem ele saber e mandar. Meta Ads é com ele; os agentes dão suporte.
4. Tudo registrado **nesta planilha** (tarefas + atualizações); ele acompanha por lá e por este chat.
5. Nada de e-mail de prospecção. WhatsApp é enviado por ele mesmo.
6. Conteúdo: nunca citar preços da ELVANO; nada de números, avaliações ou promessas
   inventadas; marcas de demonstração são "modelo de site"/"projeto conceito", nunca
   clientes; negócios de saúde: falar só do site; anúncios Meta/Google: a ELVANO só faz a
   arte (anúncio + gestão só em marketplace).
   Região (decisão de 27/12): em posts, legendas, hashtags, site e anúncios falar do
   **estado de São Paulo** (#saopaulo #sp), nunca listar cidades. A prospecção do Bruno
   continua buscando negócios por região; só a comunicação da ELVANO fala do estado.
   Créditos da ElevenLabs (decisão de 28/12): plano Creator dividido com outro projeto do
   Guilherme. A ELVANO usa **no máximo 50.000 créditos por ciclo** (até a renovação de ~28/01).
   Conferir o saldo antes de gerar, anotar o gasto na tarefa e nunca gerar vídeo sem o OK do custo.
   Frutas (decisão de 28/12, #126): **no máximo 1 episódio por semana**, com humor de dono de
   negócio (nada infantil). O resto da grade é profissional: modelos de site, bastidores, antes
   e depois, slides, vídeos realistas. O perfil não pode parecer de desenho animado.
7. Nunca pedir chaves ou senhas no chat (credenciais só pelo formulário seguro).
8. Se uma ação pedir aprovação e for interrompida, parar e avisar.
9. Nunca usar Netlify Agent Runners; o site é publicado por ele (upload do .zip).
