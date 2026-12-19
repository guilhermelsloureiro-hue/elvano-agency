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

## Regras de conteúdo
- **Nunca colocar preço dos serviços da ELVANO.** A chamada é sempre para a prévia ou para o WhatsApp.
- **Sem números inventados**, sem depoimentos falsos e sem promessa de resultado.
- **Os sites de exemplo são "modelos de site" ou "projeto conceito".** Nunca apresentar como clientes.
- **Saúde (dentista e clínicas):** falar só do site, nada sobre o tratamento.
- **Meta Ads e Google Ads:** a ELVANO cria só as artes. Só no marketplace a ELVANO faz anúncios e gestão.
- **Serviços que existem hoje:** Site Novo, Reformulação de Site, Manutenção Mensal, Loja no Marketplace e Design para Instagram e Anúncios.
