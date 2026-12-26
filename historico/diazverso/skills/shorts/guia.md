---
name: shorts
description: "Use para criar Shorts Diazverso em 9:16: cortes do vídeo longo que funcionam sozinhos ou, a pedido, um Short do zero."
---

# Shorts

Mesmo nível de edição do longo, só que vertical. Regras de montagem: skill `edicao`. O criador publica.

## Origem do Short

- **Corte do vídeo longo (padrão).** Depois que o vídeo longo está renderizado, os Shorts saem dele: trechos que funcionam sozinhos, adaptados para 9:16, com a mesma narração do criador e o mesmo nível de edição. Tema novo, só a pedido.
- **Short do zero (só a pedido do criador).** Pauta própria, roteiro na [estrutura do Short](../roteiro/references/escrita.md) ("Estrutura do Short") e narração própria, seguindo toda a ordem da produção.

## Corte do vídeo longo

1. Ler a transcrição do longo (`narration_transcript`) e escolher **2 a 4 trechos** que se sustentam sem o resto do vídeo: um gancho próprio (revelação, contradição ou pergunta), uma história ou prova completa e um payoff que responde o gancho. Trecho que depende de algo dito antes fica de fora ou ganha a frase de contexto de outro ponto do longo.
2. Montar cada Short com intervalos reais da narração do longo (início e fim pelos tempos do Whisper, cortando em pausas, nunca no meio de palavra). Pode reordenar: a frase mais forte abre o Short a frio, mesmo que no longo ela venha depois. Registrar no brief do projeto os intervalos usados (`2:45–2:53`, `1:27–2:43`…).
3. Um único título A e uma única thumbnail A vertical no modelo do canal, sem teste A/B. No Content Lab, manter `titleB` vazio e `thumbnailB: null`; na planilha, deixar TÍTULO B e THUMBNAIL B vazios; a tese é a do trecho, sem prometer o que ele não entrega.
4. Projeto 9:16 no Content Lab com a narração cortada, as mesmas mídias do longo e a transcrição refeita sobre o áudio do Short. O plano de motion é refeito para vertical, no mesmo nível do longo (abaixo), não um recorte da tela 16:9.
5. **Fecho com o vídeo completo:** o Short termina na chamada para o canal, com a thumbnail do vídeo longo na tela. A fala é a gravação-padrão do criador ("vai lá no canal…"), importada como mídia do projeto; enquanto ela não existir, usar a frase de CTA da própria narração do longo e avisar o criador que falta gravar a chamada-padrão.

## Edição (os dois casos)

1. Projeto 9:16 no Content Lab, com a [receita de Short](../edicao/references/receitas.md):
   - assunto forte e legível no primeiro segundo, sem logo nem preâmbulo;
   - composição própria para vertical, 1080×1920 a 30 fps; texto entre 12% e 72% da altura, legenda acima da interface (`references/preset-vertical-v1.json`; conferir em prévia real);
   - mídia 16:9 em tela cheia (`cover`, centro), sem miniatura com barras; reenquadrar é exceção registrada;
   - legenda por palavra o tempo todo; Nox quando útil; um trecho com o áudio da obra quando houver fala marcante;
   - termina até 1,00 s depois da última fala, CTA incluída, sem cauda musical. Conferir a duração do MP4.
2. Duração preferida de **pelo menos 60 s** quando o conteúdo sustentar (preferência do criador, não limite da plataforma). Menos que isso é decisão editorial registrada.
3. Fora do Content Lab, a legenda sai de `scripts/captions.py <entrada.json> --srt-output <saida.srt>` com os tempos das palavras (`start_ms`, `end_ms`, `text`; `visual_text_only` só marca intervalos sem fala). Gerar SRT não é aferir sincronia: conferir no render.
4. Conferir prévias de todos os beats e o render inteiro.
5. **Descrição curta:** o título A, "LINK NA BIO!", uma explicação, uma chamada para o canal e as hashtags ([descrição do Short](../producao/references/descricao.md#short)), montada por `../producao/scripts/build_publication_kit.py` com ID `SH_`. No corte, o link na bio é o vídeo longo de origem. **Não declarar render, sincronia, retenção prevista ou publicação sem teste ou ação real.**

## Revisão

Com render e evidências, executar `scripts/review_short.py <entrada.json>` (gancho, duração, payoff, CTA, legenda, áudio, links, margens, direitos e inspeção do render). Ele devolve `REVIEW_REQUIRED`, `EDITORIAL_REVIEW` ou `READY_FOR_CREATOR_APPROVAL`, **nunca aprovação automática**. Sem render real, `render_checked=false`; sem escuta real, `captions=NOT_VERIFIED` e `audio_checked=false`.

## Aceitação

- Gancho antes da explicação, tese cumprida, payoff e CTA curtos.
- No corte, o trecho se entende sem o longo e fecha com a thumbnail dele.
- Margens e legenda conferidas em quadros reais.
