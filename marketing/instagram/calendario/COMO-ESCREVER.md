# Como escrever um calendário

Cada arquivo `.json` cobre um período, de preferência duas semanas. Para começar um período novo,
copie o último arquivo, troque as datas e reescreva os textos.

## Campos de cada item
- `data`: AAAA-MM-DD.
- `tipo`: `reel` ou `post`.
- `modelo`: qual modelo usar (veja abaixo).
- `id`: nome curto, sem espaço. Serve para identificar o item.
- `dados`: os textos que aparecem na arte.
- `legenda`: o texto do Instagram. Use `\n` para pular linha.
- `hashtags`: hashtags do tema. As hashtags das cidades (`hashtags_base`) entram sozinhas no fim. Para um post sem hashtags (Natal, por exemplo), use `""`.

Em qualquer título, `<i>palavra</i>` (nos posts) ou `*palavra*` (nos Reels) deixa a palavra dourada e em itálico.

## Modelos de post
| Modelo | Campos em `dados` |
|---|---|
| `unico` | `etiqueta`, `eyebrow`, `titulo`, `sub`, `cta` (opcional), `segmento` (opcional: mostra um site de exemplo) |
| `carrossel` | `etiqueta`, `capa{eyebrow,titulo,sub}`, `slides[{icone,titulo,texto}]`, `final{titulo,sub,cta}` |
| `modelo_site` | `segmento`, `titulo`, `sub` |
| `data` | `etiqueta`, `icone`, `eyebrow`, `titulo`, `sub` |

## Modelos de Reels
| Modelo | Campos em `dados` | Duração |
|---|---|---|
| `site` | `segmento`, `nome_segmento`, `eyebrow`, `gancho` | ~17 s |
| `dica` | `eyebrow`, `gancho`, `dicas[{titulo,texto}]` (de 2 a 4) | ~16 s com 3 dicas |
| `antes_depois` | `gancho`, `antes_titulo`, `antes_texto`, `antes_url`, `depois_titulo`, `segmento` | ~15 s |

Todos os Reels aceitam `cta_eyebrow`, `cta_titulo`, `cta_sub` e `cta_botao` para trocar a tela final.

**Segmentos com site de exemplo:** `pizzaria`, `unhas`, `odontologia` e `empresa`.

**Ícones:** `msg`, `layers`, `eye`, `user`, `phone`, `check`, `x`, `search`, `pin`, `clock`, `star`, `image`, `smartphone`, `sparkle`, `gift`, `calendar` e `store`.
