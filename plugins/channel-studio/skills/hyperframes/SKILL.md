---
name: hyperframes
description: "Montar cena HTML com HyperFrames."
---

# Montar cena HTML com HyperFrames

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Confira exemplos e CLI da versão instalada. Defina contêiner, dimensões, intervalos e trilhas. Sincronize CSS e timeline ao relógio do renderizador, aguarde fontes e mídia local. Valide busca aleatória, prévia e exportação do mesmo intervalo.

Para o [módulo retrô](../animacao-3d/scripts/retro.mjs), inicialize stage após carregar recursos locais. Se a integração emitir hf-seek com detail.time em segundos, conecte bindSeek(window, render), desenhe o instante inicial e remova o listener ao desmontar. Caso contrário, encaminhe o tempo absoluto do adaptador instalado diretamente a render(t).
