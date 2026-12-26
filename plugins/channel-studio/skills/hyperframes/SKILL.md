---
name: hyperframes
description: "Montar cena HTML com HyperFrames."
---

# Montar cena HTML com HyperFrames

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Confira exemplos e CLI da versão instalada. Defina contêiner, dimensões, intervalos e trilhas. Sincronize CSS e timeline ao relógio do renderizador, aguarde fontes e mídia local. Valide busca aleatória, prévia e exportação do mesmo intervalo.

Para o [módulo retrô](../retro-ps2/scripts/retro.mjs), inicialize stage após carregar recursos locais. Se a integração emitir hf-seek com detail.time em segundos, conecte bindSeek(window, render), desenhe o instante inicial e remova o listener ao desmontar. Caso contrário, encaminhe o tempo absoluto do adaptador instalado diretamente a render(t).

Use a mesma árvore HTML com dimensões da composição de saída. Aplique o [layout compartilhado](../edicao-av/SKILL.md) com variáveis CSS e alterne colunas e linhas pelo aspecto do contêiner. Evite depender do viewport do navegador. Após document.fonts.ready, compare scrollWidth e scrollHeight com a caixa disponível e revise overflow antes de capturar.
