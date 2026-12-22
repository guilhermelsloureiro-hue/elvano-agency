# Agentes da ELVANO

Cinco agentes, cada um com uma função. Todos registram o trabalho na mesma planilha
**"ELVANO – Prospecção"** (ID `1v5vVLIykHbH2Q8h2xlnT5QOqACMfnj5zu8u69PEK-XY`), aba **"Agentes – tarefas"**.
Essa aba é o "banco de estado": cada tarefa tem um ID (#100, #101…) e um status.

O Guilherme fala com os agentes **por este chat do Claude Code** (é aqui que chegam os
resumos e os pedidos de permissão). O WhatsApp continua manual: os agentes preparam as
mensagens com link pronto e **ele mesmo envia**.

| Agente | Função | Quando roda | Situação |
|---|---|---|---|
| `agente_executivo` | Único que fala com o Guilherme: resumos, pedidos de permissão com ID, lê APROVAR / RECUSAR / EDITAR | 08h52 e 18h52 + sempre que ele escrever | Ativo |
| `agente_auditor` | Confere se tudo rodou, cobra quem atrasou, roda de novo o que falhou, escala alertas | 14h41 e 17h41 | Ativo |
| `agente_social` | Posts e stories do Instagram: geração, aprovação, publicação, ideias novas | 10h47 (aprovação), 12h03 e 17h03 (publicação) | Ativo (rotina do Instagram) |
| `agente_leads` | Busca negócios da região, qualifica, monta a mensagem de WhatsApp (link pronto) + roteiro de ligação; o Guilherme envia | seg. a sex. 07h37 + `/leads` | Ativo |
| `agente_meta` | Analisa os números do Meta Ads que o Guilherme mandar, sugere ações e planeja campanhas; nunca mexe no Gerenciador | quando pedir (`/meta`) + lembrete às segundas | Ativo |

Instruções de cada agente: `agente_<nome>.md` nesta pasta. As tarefas agendadas leem
esses arquivos a cada execução, então mudar o arquivo muda o comportamento do agente.

## Aba "Agentes – tarefas"

| Coluna | Conteúdo |
|---|---|
| A ID | Número sequencial a partir de 100 (próximo = maior ID + 1) |
| B Criada em | dd/mm/aaaa hh:mm (horário de Brasília) |
| C Agente | agente_social, agente_leads, agente_meta, agente_auditor, agente_executivo |
| D Tipo | Ex.: Post, Lead, Campanha, Ajuste, Pedido manual, **Alerta** |
| E Título | Uma linha |
| F Detalhe / o que precisa de você | O texto que será aprovado (mensagem, legenda, plano) ou a pergunta |
| G Prévia / link | Link da prévia, da imagem ou do WhatsApp com texto pronto |
| H Status | Pendente · Aguardando permissão · Aprovado · Em execução · Concluído · Recusado · Falhou · Cancelado |
| I Prazo | dd/mm/aaaa (opcional) |
| J Decidido em | Quando o Guilherme aprovou ou recusou |
| K Concluído em | Quando terminou |
| L Cobranças | Quantas vezes o auditor cobrou |
| M Observações | Histórico curto: "Pedido enviado 22/12 18:52", erros, motivo da recusa, versões |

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
* Os posts e stories diários continuam nas abas "Instagram – calendário" e
  "Instagram – stories" (mesma regra: só saem com Aprovado).

## Regras fixas do Guilherme (valem para todos os agentes)

1. Ele aprova tudo antes de ir ao ar. Sem resposta = não faz.
2. No máximo **um post no feed por dia**; os 2 stories do dia só depois do post.
3. A ELVANO não usa Google Ads. **Nunca criar, ativar, aprovar ou impulsionar anúncios**
   (Meta ou Google) sem ele saber e mandar. Meta Ads é com ele; os agentes dão suporte.
4. Tudo registrado na planilha; ele acompanha por lá e por este chat.
5. Nada de e-mail de prospecção. WhatsApp é enviado por ele mesmo.
6. Conteúdo: nunca citar preços da ELVANO; nada de números, avaliações ou promessas
   inventadas; marcas de demonstração são "modelo de site"/"projeto conceito", nunca
   clientes; negócios de saúde: falar só do site; anúncios Meta/Google: a ELVANO só faz a
   arte (anúncio + gestão só em marketplace).
7. Nunca pedir chaves ou senhas no chat (credenciais só pelo formulário seguro).
8. Se uma ação pedir aprovação e for interrompida, parar e avisar.
9. Nunca usar Netlify Agent Runners; o site é publicado por ele (upload do .zip).
