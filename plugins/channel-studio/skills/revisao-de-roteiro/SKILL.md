---
name: revisao-de-roteiro
description: "Avaliar a narrativa, gancho, progressão e retenção conforme o tipo de roteiro antes da produção."
---

# Avaliar a narrativa antes da produção

Aplique o [escopo](../../ESCOPO.md) ao pedido. Identifique o tipo predominante e consulte somente o guia correspondente no [roteiro](../roteiro/SKILL.md). Em híbridos, avalie cada bloco pela função que cumpre.

Abra [packaging](../packaging/SKILL.md) e [revisão e evidência](../packaging/references/revisao-e-evidencia.md). Confira a expectativa do par título-capa contra o início, a progressão e a entrega. Registre a expectativa após o gancho e onde recebe resposta. Marque por trecho repetição, salto lógico, pausa ausente e perda de tensão. Priorize cortes pelo efeito na compreensão, preserve a voz e devolva dúvidas factuais ao checador.

- História: identifique protagonista, risco e urgência; examine os ciclos de curiosidade, virada coerente e novo gancho. Sinalize exposição excessiva, conflito sem consequência, surpresa arbitrária e promessa não paga. Em série, confira a entrega local e a continuidade; alternativas A/B são opcionais e devem ter relação com a escolha narrativa.
- Lista/ranking: confira critério declarado, progressão, valor distinto de cada item e posição justificada.
- Informativo: confira tese, encadeamento de perguntas e respostas sustentadas por evidência.
- Técnico: confira nível, contexto, sequência de dependências, clareza dos passos e resultado prometido; encaminhe dúvidas técnicas sem afirmar execução inexistente.

Ferramentas locais opcionais para entradas compatíveis — [review_pacing.py](scripts/review_pacing.py). Confira o contrato e os argumentos no script antes de usar. Não converta o projeto inteiro para uma checagem.

Leia sem imagens, depois apenas com imagens se disponíveis. Identifique o que cada camada acrescenta. Corte falsas oposições, fechos vazios e relatos pessoais sem confirmação. Entregue achados localizados, efeito sobre retenção/compreensão e correção sugerida; não imponha fórmulas ou métricas não demonstradas.

No helper de ritmo, passe `min_ctas`, `preferred_short_seconds` e `mode` somente segundo o briefing vigente; sem esses campos, não invente mínimo do canal nem duração ideal. O instante de CTA é editorial, não percentual fixo do vídeo.
