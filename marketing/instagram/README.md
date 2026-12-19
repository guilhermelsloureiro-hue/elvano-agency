# Instagram da ELVANO

Tudo que vai para o Instagram é gerado por código a partir de um calendário. O trabalho é dividido
em partes. Cada parte tem uma pasta e um responsável, e uma não precisa mexer na outra.

| Parte | Pasta | Quem cuida | O que faz |
|---|---|---|---|
| **Marca** | `marca/` | Design | Cores, fontes, cabeçalho, rodapé, ícones e o mockup de computador + celular. Mudou aqui, muda em tudo. |
| **Posts** | `posts/` | Design de feed | Modelos de post: `unico`, `carrossel`, `modelo_site`, `data`. |
| **Reels** | `reels/` | Vídeo | Modelos de Reels animados: `site`, `dica`, `antes_depois`, e o gravador que gera o MP4. |
| **Calendário** | `calendario/` | Conteúdo | O que sai em cada dia: modelo, textos da arte, legenda e hashtags. Não tem código. |
| **Publicação** | `semanas/` | Quem posta | Pastas prontas por dia, com imagens ou vídeo e `LEGENDA.txt`. Não editar à mão. |

`perfil-inicial/` guarda o kit de abertura do perfil: os 9 primeiros posts, os destaques e o anúncio.

## Controle na planilha
Tudo é acompanhado na planilha **ELVANO – Prospecção**:
- **Painel:** o resumo de tudo.
- **Instagram – calendário:** uma linha por dia, com a prévia, a legenda, a situação e o link do post. O Guilherme aprova mudando a Situação para Aprovado.
- **Clientes – funil:** todos os possíveis clientes e a etapa de cada um.
- **Melhorias:** o que melhorar e a prioridade.
- **Acessos e permissões:** o que o Claude pode e não pode fazer.

Rotina automática:
- **10h47:** o post do dia vai para aprovação.
- **12h03 e 17h03:** publica o post do dia, se a Situação estiver como Aprovado.

Quando um calendário novo for criado, as linhas dele também entram na aba Instagram – calendário.

## Ritmo
- **Reels:** segunda, quarta e sexta.
- **Posts:** terça, quinta, sábado e domingo. Pode ser post único ou carrossel.

## Gerar uma quinzena
De dentro de `marketing/instagram`:

```bash
node marca/capas.cjs                       # prints dos sites de exemplo (só quando os exemplos mudarem)
python3 gerar.py calendario/2026-12-21_a_2027-01-03.json
python3 gerar.py calendario/... --so posts           # só os posts (rápido)
python3 gerar.py calendario/... --dia 2026-12-23     # um dia só
```

Cada Reels leva uns 2 minutos para gerar, e cada post leva alguns segundos.

## Regras de publicação (definidas pelo Guilherme)
- **No máximo 1 publicação por dia** no Instagram, para não parecer spam.
- **Tudo é publicado só depois do "aprovado" do Guilherme**, às 12h.
- **A mídia da ELVANO é só o Instagram orgânico e o site.** A ELVANO não usa Google Ads. Nunca criar, aprovar ou impulsionar anúncios (Meta, Instagram ou Google) sem o Guilherme saber e pedir.
- **O Meta Ads é cuidado pelo Guilherme.** O Claude dá suporte: ajuda a montar campanhas, artes e textos e a ler os resultados, mas só quando ele pede.
- **3 dias antes de o calendário acabar**, avisar o Guilherme e trazer ideias para as próximas 2 semanas. O calendário novo só é montado depois que ele aprovar as ideias.

## Regras de conteúdo
- **Nunca colocar preço dos serviços da ELVANO.** A chamada é sempre para a prévia ou para o WhatsApp.
- **Sem números inventados**, sem depoimentos falsos e sem promessa de resultado.
- **Os sites de exemplo são "modelos de site" ou "projeto conceito".** Nunca apresentar como clientes.
- **Saúde (dentista e clínicas):** falar só do site, nada sobre o tratamento.
- **Meta Ads e Google Ads:** a ELVANO cria só as artes. Só no marketplace a ELVANO faz anúncios e gestão.
- **Serviços que existem hoje:** Site Novo, Reformulação de Site, Manutenção Mensal, Loja no Marketplace e Design para Instagram e Anúncios.
