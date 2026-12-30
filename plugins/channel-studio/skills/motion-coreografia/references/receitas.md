# Receitas determinísticas de coreografia

Os parâmetros dependem do material, escala, duração da fala e intenção; não são uma grade fixa de edição.

## Curvas e trajetória
- Progresso local `u=clamp((t-start)/duration,0,1)`; entrada cubic-out `1-(1-u)^3`, saída cubic-in `u^3`, deslocamento entre repousos Hermite `u*u*(3-2*u)`. Em movimento que passa de um beat a outro use tangentes comuns, não extremos sempre zerados. Escolha curvas pela velocidade desejada em cada ponto.
- Para Bézier cúbica, avalie P(u) pelos quatro pontos de controle. Para velocidade uniforme reamostre por comprimento de arco e encontre o parâmetro por distância; variar parâmetro de curva linearmente não garante velocidade constante. Alinhe orientação por atan2 da tangente; estabilize quando o deslocamento tende a zero.
- Mola física amortecida: use solução analítica/seekable da ferramenta, massa, rigidez, amortecimento e tempo que permita estabilizar. Envelope decrescente com seno pode simular retorno de um objeto leve; normalize os extremos, não introduza salto final. Fique sem oscilação quando não pertence ao material.
- Antecipação oposta à trajetória, avanço, contato, acomodação e repouso. Partes secundárias ligadas à ação podem acomodar depois (sombra, etiqueta, detalhes flexíveis); mantenha objetos rígidos unidos, não oculte a degradação com blur.

## Choreograph / stagger / ação reativa
- Distribua atraso pelo total disponível: `start[i]=start+span*i/max(1,n-1)`, com `span+duration` dentro do beat. Ordene por leitura ou distância ao centro da propagação. Evite cascata de centenas de posições com atraso fixo.
- Expansão de grupo: cada peça tem destino estável, offset inicial `origin-dest` animado até zero. Preserve layout, não force reflow a cada quadro. Quando entrada desloca objeto já visível, derive paredes de contato e deslocamento do mesmo progresso no eixo de ação.
- Pressão: compressão no contato, retorno e resposta; cursor/ator e alvo compartilham confirmação quando pertinente. O efeito não começa antes da causa. Ripple só se ajuda a leitura, amortecimento sem oscilações em elementos vizinhos.
- Ambiência: seno limitado por tempo para respiração, textura ou luz. Intensidade inferior à figura focal. Distinga loop decorativo de progresso real.
- Multiplicação e agrupamento: distribua instâncias por ID e semente. Se representam dados, preserve quantidade e proporção ou declare escala ilustrativa. Faça as peças reagirem a causa/movimento, não entrar como uma lista de tiles.

## Relógio e som
Use unidades consistentes. A música com batidas medidas tem offset do primeiro pulso; transforme cada posição absoluta em frames por arredondamento sem acumular erro. Locução usa tempos reais. Ataque, contato e resolução são eventos diferentes: som pode antecipar a imagem, atingir pico no impacto e continuar sob a chegada. Ajuste efeitos para não competir com palavra/conceito importante.
