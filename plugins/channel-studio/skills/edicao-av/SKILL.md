---
name: edicao-av
description: "Construir e renderizar cenas originais."
---

# Construir e renderizar cenas originais

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Defina a duração pela ação ou pela narração aprovada e marque evidência visual, entrada, duração e saída por trecho. Use apenas as técnicas necessárias, como motion-design, animacao-2d, animacao-3d, remotion, hyperframes, three-js ou animacao-roblox. Implemente composição editável JS/TS ou nativa, sem exigir presets. Renderize localmente primeiro o trecho crítico, depois o corte aprovado. Entregue fonte, parâmetros, arquivo real e log.

Faça cortes por ação, olhar ou forma comum. Preserve o eixo de tela e use áudio antecipado ou prolongado para ligar planos. Em montagens, fixe um ponto de leitura, varie escala e reserve pausa após informação difícil. Para revelações use [motion design](../motion-design/SKILL.md) e para estética retrô consulte [animação 3D](../animacao-3d/SKILL.md).

## Ligações entre beats
1. Para cada passagem registre tempo, ideia que muda, âncora de saída, estado de chegada e motivo da transição. Se a informação precisa de pausa, determine primeiro o tempo de leitura.
2. Conforme a direção do canal, use [motion design](../motion-design/SKILL.md) para transformar uma forma, acompanhar um objeto, aproximar a câmera, casar silhuetas ou mudar o tema pelo fundo. Preserve posição, velocidade e direção na troca de coordenadas. Em narrativa cinematográfica escolha o corte pelo gesto, olhar ou reação.
3. Calcule posição, opacidade, câmera e preenchimento a partir do quadro absoluto e FPS. Fixe sementes e recursos. Compare o mesmo quadro acessado diretamente e em sequência. Evite somar deltas ou usar o relógio da máquina.
4. Encaixe a passagem na duração do argumento. Se competir com voz, prova ou legenda, simplifique ou corte. Entregue ao revisor o mapa de passagens com os timecodes do render.
