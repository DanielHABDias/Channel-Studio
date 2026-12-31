---
name: publicacao-multiplataforma
description: "Empacotar entregas finais autorizadas."
argument-hint: "[versão, destino e ação]"
disable-model-invocation: true
---

# Empacotar entregas finais autorizadas

Aplique o [escopo](../../ESCOPO.md) ao pedido recebido em $ARGUMENTS. Se faltar algum dado, use o contexto confirmado e esclareça apenas lacunas que impeçam avançar.

gestor-de-publicacao verifica a [revisão de publicação](../revisao-de-publicacao/SKILL.md) da mesma versão. Invocar o comando por si só não autoriza envio. Se o canal prevê entrega manual, encerre no pacote.

Associe fingerprint do pacote vigente, vídeo, capa, legendas quando devidas, créditos e metadados por destino. Kit no normal exige decisão humana da versão corrente; no automático, basta QA interno dessa mesma versão, sem simular aprovação humana. Nenhum dos dois é autorização de publicar. Confira requisitos atuais, checksums e revisão. Devolva campos ausentes ao responsável. Gere índice e pare na entrega por padrão. Para ação autorizada confirme conta, visibilidade, fuso, horário e duplicatas, registrando recibo real.

## Adaptar a entrega por destino

Use a mesma mídia aprovada quando fizer sentido. Para cada conta, formato e idioma, confira a voz editorial do canal e prepare campos próprios a partir da base comum. Mostre a prévia final já com as sobrescritas. Valide os limites atuais no destino e devolva ao editor qualquer excesso.

- **YouTube e Shorts.** Separe título, descrição e tags internas de busca. Hashtags visíveis fazem parte do texto. Prepare títulos e descrições localizados quando disponíveis e identifique separadamente as variantes de teste, capas e complementos que exigem finalização manual.
- **Instagram Reels e TikTok.** Abra a caption com um gancho que funcione junto ao primeiro quadro. Reutilize o título do YouTube apenas quando servir ao contexto. Escolha hashtags ligadas ao assunto, ao público e à plataforma.
- **Facebook Reels.** Adapte a abertura e o contexto para a página de destino. Mesmo com o mesmo vídeo usado no Instagram, revise a descrição, o horário e o recibo de cada conta separadamente.

Descubra quais recursos a ferramenta disponível oferece para o formato e a conta. Deixe as seleções sem suporte em uma lista de finalização manual. Não acrescente hashtags genéricas por obrigação nem prometa alcance por usar `#viral` ou `#shorts`.
