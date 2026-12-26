---
name: motion-design
description: "Projetar movimento editorial."
---

# Projetar movimento editorial

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Associe cada verbo a uma mudança visual. Em JS/TS calcule u = Math.max(0,Math.min(1,(frame-inicio)/duracao)) com duração positiva e use u*u*(3-2*u) para suavizar entrada e saída. Escalone planos, mantenha leitura estável e corte no acento. Revise primeiro, meio e último frame e a transição em movimento.

Use desenho progressivo quando o traço explica origem ou percurso. No SVG, meça getTotalLength(), aplique [revelação](scripts/motion.mjs) ao stroke e faça o preenchimento entrar após o contorno. Para morphing alinhe sentido, ponto inicial e número de vértices, reamostre antes de interpolar. Para topologias incompatíveis use máscara. Preserve a âncora durante a transformação. Teste tempos fora de ordem, texto e contraste.

Para manter continuidade, escolha um elemento comum entre os dois estados e use sua forma, posição ou cor para ligar os planos. Amplie a superfície até cobrir o quadro e revele o destino sem salto de luminância. Sincronize a mudança ao novo conceito e dê tempo de leitura. Prefira corte direto ou imobilidade quando a transformação distrair.
