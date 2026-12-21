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
| `pov` | `gancho`, `busca`, `resultados[{nome,info}]` (3), `aviso`, `frase_sem`, `frase_com`, `segmento`, `nome_segmento` | ~20 s |
| `bastidores` | `segmento`, `nome_segmento`, `gancho`, `eyebrow` (opcional), `etapas` (4, opcional) | ~19 s |

`pov`: busca no Google digitada no celular, resultados da concorrência e o aviso "não apareceu"; depois o site modelo rolando. Os nomes nos resultados são inventados: diga na legenda que são ilustrativos.
`bastidores`: a página "se monta" (blocos cinza que ganham cor, depois o site real). O vídeo mostra o selo "vídeo acelerado" e não tem relógio: não prometa prazo de entrega.

Reels sem rosto (`pov`, `bastidores`, `antes_depois`) terminam pedindo um comentário: "Comente PRÉVIA ou me chame no WhatsApp." Na legenda, a linha do comentário vem antes das hashtags (e antes de "(História ilustrativa.)" nas histórias).

**Narração (pov, bastidores, antes_depois):** coloque em `dados.narracao` a lista de falas, na ordem:
`{"parte": "G", "texto": "...", "em": 0.3}`. As partes são `G`, `B`, `S`, `C` no `pov`; `G`, `P0` a `P3`, `R`, `C` no
`bastidores`; `G`, `A`, `B`, `C` no `antes_depois` (`C` é a tela final). Os áudios ficam em
`reels/vozes/<id>/01.mp3, 02.mp3...` (narrador Brian, eleven_v4). Cada parte dura o tempo padrão ou o tempo da fala, o que
for maior, e a fala toca 10% mais rápida. O narrador fala como "a ELVANO", nunca como se fosse o Guilherme.

Os Reels `site`, `dica`, `antes_depois`, `pov` e `bastidores` aceitam `cta_eyebrow`, `cta_titulo`, `cta_sub` e `cta_botao` para trocar a tela final.

### Reels `historia` (história animada com suspense)
É um desenho 2D com legenda palavra por palavra, no estilo dos vídeos de história do TikTok. A estrutura de cada episódio é sempre a mesma:
1. **Gancho:** o problema, nos primeiros 3 segundos.
2. **Título de suspense:** por exemplo, "E ninguém sabia por quê".
3. **Descoberta:** um close no celular.
4. **Consequência.**
5. **Solução**, com o serviço da ELVANO.
6. **Final feliz.**
7. **Tela da ELVANO** com a chamada.

Campos em `dados`:
- `episodio`: por exemplo, "Histórias ELVANO · Ep. 1".
- `personagens`: `{NOME: {pele, camisa, calca, cabelo, tipo (coque|longo|curto|careca), avental?, bigode?}}`.
- `cenas`: lista de cenas, cada uma com:
  - `dur`: duração em segundos.
  - `fundo`: `pizzaria`, `confeitaria`, `sala`, `salao`, `oficina`, `estoque` ou `estudio`. Pode vir com `placa` (o texto da fachada) e, na sala, com `noite`.
  - `escuro`: de 0 a 1.
  - `etiqueta`: texto verde no topo.
  - `titulo`: frase grande de suspense.
  - `falas`: as legendas da cena, que se dividem sozinhas no tempo dela.
  - `pessoas`: cada uma com `ref`, `x`, `y`, `esc`, `humor` (feliz|triste|neutro|surpreso), `bracos` (baixo|cima|segura), `celular` e `segura` (pizza|bolo|cartao|chave|caixa).
  - `cheio`: põe clientes na cena.
  - `coracoes`: põe corações na cena.
  - `bolha`: mensagem de WhatsApp, com `{texto, x, y}`.
  - `cartao`: o cartão de visita com QR code.
  - `fone`: o celular, com `{x, y, w, h, atraso, tipo, ...}`. Os tipos são:
    - `busca`: `consulta`, `resultados` e `destaque`, que fica piscando em vermelho.
    - `erro`: `url`, `titulo` e `texto`.
    - `lento`.
    - `lista`: `titulo` e `itens`.
    - `minisite`: `marca`, `cor`, `fundo`, `texto`, `etiqueta`, `titulo`, `sub` e `botao`.
    - `site`: `segmento`, que usa o print de um dos sites de exemplo.
    - `feed`: `estilo` (bagunçado|organizado) e `perfil`.
    - `anuncios`: `itens` com `titulo`, `preco`, `pro` e `destaque`.
  - `fim: true`: indica a última cena, a da ELVANO.
- `fim`: `titulo`, `sub`, `botao` e `obs`. Deixe sempre o aviso "História ilustrativa".

#### Com vozes (formato atual, aprovado em 20/12)
Em vez de `falas`, cada cena leva `linhas`: `[{quem, texto}]`. `quem` é `NARRADOR` ou um personagem. O `texto` vai para a ElevenLabs como está, com a marcação de tom entre colchetes: `[suspenseful]`, `[whispering]`, `[sighs]`, `[surprised]`, `[shocked]`, `[excited]`, `[laughs]`, `[worried]`, `[confused]` e outras.

Cada personagem tem `nome` (o nome que aparece em cima da legenda) e `cor` (a cor da legenda). O `NARRADOR` leva `{nome: "", cor: "#FFFFFF"}`. Cada personagem mantém a mesma voz do começo ao fim, e o narrador da série é sempre o Brian. O campo `dados.vozes` registra a voz usada para cada um.

Os áudios ficam em `reels/vozes/<id do item>/01.mp3, 02.mp3...`, um por fala e na ordem das `linhas`. Ao lado de cada um, `NN.json` guarda os tempos das palavras, como a ElevenLabs devolve. Quando essa pasta existe, o `gerar.py` usa o `reels/vozes.py`, que faz três coisas:
- calcula a duração de cada cena pelo áudio, com respiros curtos e sem buracos (o `dur` da cena é ignorado);
- sincroniza a legenda palavra por palavra, na cor de quem fala, e anima a boca do personagem;
- mixa as vozes no `reels.mp4`.

Nas cenas com `titulo` e na tela final, a voz toca mas a legenda não aparece.

Como gerar as vozes: use o conector da ElevenLabs (`creative_generate_speech`, modelo `eleven_v4`, uma geração por fala, todas no mesmo flow). Depois baixe cada `media[].url` e salve os `words` no `.json`.

Roteiro: de 12 a 13 falas, entre 45 e 60 s. A estrutura é gancho, suspense, descoberta com outro personagem, reação, solução, final feliz com diálogo e a pergunta do narrador na tela final.

Campo antigo `narracao`: só nos episódios sem vozes, com o texto para o "Texto para fala" do Instagram.

Regras: a história é sempre ilustrativa, sem números de resultado e sem promessa de vendas. Cada episódio mostra um problema real que um dos serviços resolve. Voz da ElevenLabs só vai ao ar com plano pago (licença comercial).

**Segmentos com site de exemplo:** `pizzaria`, `unhas`, `odontologia` e `empresa`.

**Ícones:** `msg`, `layers`, `eye`, `user`, `phone`, `check`, `x`, `search`, `pin`, `clock`, `star`, `image`, `smartphone`, `sparkle`, `gift`, `calendar` e `store`.
