---
name: hyperframes
description: "Montar cena HTML com HyperFrames."
---

# Montar cena HTML com HyperFrames

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Confira exemplos e CLI da versão instalada. Defina contêiner, dimensões, intervalos e trilhas. Sincronize CSS e timeline ao relógio do renderizador, aguarde fontes e mídia local. Valide busca aleatória, prévia e exportação do mesmo intervalo.

Inicialize o stage após recursos locais carregarem. Quando o adaptador emitir hf-seek com detail.time em segundos, use esse tempo absoluto em render(t), desenhe o instante inicial e remova o listener ao desmontar. Não acumule estado por frame. Se a versão instalada usar outro contrato, valide-o.

Use a mesma árvore HTML com dimensões da composição de saída. Aplique o [layout compartilhado](../edicao-av/SKILL.md) com variáveis CSS e alterne colunas e linhas pelo aspecto do contêiner. Evite depender do viewport do navegador. Após document.fonts.ready, compare scrollWidth e scrollHeight com a caixa disponível e revise overflow antes de capturar.
