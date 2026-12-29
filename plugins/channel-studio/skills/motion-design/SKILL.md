---
name: motion-design
description: "Projetar movimento editorial."
---

# Projetar movimento editorial

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Associe cada verbo a uma mudança visual. Em JS/TS calcule u = Math.max(0,Math.min(1,(frame-inicio)/duracao)) com duração positiva e use u*u*(3-2*u) para suavizar entrada e saída. Escalone planos, mantenha leitura estável e corte no acento. Revise primeiro, meio e último frame e a transição em movimento.

Use desenho progressivo quando o traço explica origem ou percurso. No SVG, meça getTotalLength(), aplique [revelação](scripts/motion.mjs) ao stroke e faça o preenchimento entrar após o contorno. Para morphing alinhe sentido, ponto inicial e número de vértices, reamostre antes de interpolar. Para topologias incompatíveis use máscara. Preserve a âncora durante a transformação. Teste tempos fora de ordem, texto e contraste.

Para manter continuidade, escolha um elemento comum entre os dois estados e use sua forma, posição ou cor para ligar os planos. Amplie a superfície até cobrir o quadro e revele o destino sem salto de luminância. Sincronize a mudança ao novo conceito e dê tempo de leitura. Prefira corte direto ou imobilidade quando a transformação distrair.

## Construção de cenas vivas
- Planeje por beat: informação nova, elemento de foco e estado inicial/final. Crie a composição pela hierarquia, silhueta, contraste de cor e tamanho, espaço negativo e direção do olhar; não transforme roteiro em slides.
- Quando o conceito nasce de uma forma, desenhe o contorno, revele preenchimento e dê vida por movimento, escala ou transformação coerente. Traços simultâneos comunicam conjunto; progressivos mostram percurso; escalone somente se a ordem acrescentar informação. Use [revealGroup](scripts/motion.mjs) para iniciar traços juntos ou em sequência.
- Distribua primeiro plano, foco e fundo em profundidades distintas. Use sombra e parallax proporcionais; câmera acompanha o ponto de interesse com deslocamento suave, não zoom constante. [cameraPoint](scripts/motion.mjs) converte coordenadas do mundo em tela com influência da profundidade.
- Conecte estados por forma, trajetória ou cor compartilhada; preserve escala, posição e velocidade no encontro. Use match cut, transformação, máscara, aproximação ou abertura conforme a relação narrativa. Cores salientam mudanças de significado, não apenas ornamentam. Sincronize acentos com o áudio real e dê tempo de leitura.
- Separe layout de timing. Mantenha movimento determinístico por quadro, confira começo/meio/fim e continuidade quando acessar tempos fora de ordem. Os helpers são opcionais; crie código próprio quando o conceito pedir.
