---
name: edicao-av
description: "Construir e renderizar cenas originais."
---

# Construir e renderizar cenas originais

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Defina a duração pela ação ou pela narração aprovada e marque evidência visual, entrada, duração e saída por trecho. Se escolhido Content Lab, use o [fluxo integrado](references/content-lab.md) para planejar cenas autorais e âncoras de palavras/frases antes da geração da fala; o motor resolve tempos medidos após a transcrição. Para edição sem âncoras, aguarde sincronização real. Use apenas as técnicas necessárias, como motion-design, animacao-2d, [animacao-anime](../animacao-anime/SKILL.md) se a direção pedir anime, animacao-3d, remotion, hyperframes, three-js ou animacao-roblox. Implemente composição editável em JavaScript ou TypeScript, sem exigir presets. Valide primeiro o trecho crítico quando necessário; envie o corte pronto para a fila escolhida. Entregue fonte, parâmetros, ID do trabalho e, após concluir, arquivo real e log.

Faça cortes por ação, olhar ou forma comum. Preserve o eixo de tela e use áudio antecipado ou prolongado para ligar planos. Em montagens, fixe um ponto de leitura, varie escala e reserve pausa após informação difícil. Para revelações use [motion design](../motion-design/SKILL.md) e para estética retrô consulte [animação 3D](../animacao-3d/SKILL.md).

## Ligações entre beats
1. Para cada passagem registre tempo, ideia que muda, âncora de saída, estado de chegada e motivo da transição. Se a informação precisa de pausa, determine primeiro o tempo de leitura.
2. Conforme a direção do canal, use [motion design](../motion-design/SKILL.md) para transformar uma forma, acompanhar um objeto, aproximar a câmera, casar silhuetas ou mudar o tema pelo fundo. Preserve posição, velocidade e direção na troca de coordenadas. Em narrativa cinematográfica escolha o corte pelo gesto, olhar ou reação.
3. Calcule posição, opacidade, câmera e preenchimento a partir do quadro absoluto e FPS. Fixe sementes e recursos. Compare o mesmo quadro acessado diretamente e em sequência. Evite somar deltas ou usar o relógio da máquina.
4. Encaixe a passagem na duração do argumento. Se competir com voz, prova ou legenda, simplifique ou corte. Entregue ao revisor o mapa de passagens com os timecodes do render.

## Uma composição, dois enquadramentos
Separe conteúdo e marcas de tempo da disposição espacial. Cada beat recebe width, height, fps, frame, limites da interface por destino, texto localizado e foco da mídia. Derive tudo do quadro de saída. Reutilize componentes e IDs em 16:9 e 9:16. O [módulo de layout](scripts/layout.mjs) fornece retângulos em pixels com margens fracionárias e uma região opcional de legendas. Passe valores medidos na plataforma, sem assumir uma margem universal.

- Organize prova e explicação lado a lado no horizontal e em pilha no vertical quando fizer sentido. Preserve a hierarquia e a ordem de leitura. Se o conteúdo não couber, distribua a demonstração em etapas. Não recorte o centro do master.
- Dimensione tipografia e espaçamento pelo lado curto. Meça linhas com a fonte carregada e o texto real. Quebre por sentido, preserve palavras-chave e pagine ao atingir o limite de leitura. Em código, mantenha indentação e destaque somente o trecho necessário.
- Para fotos e vídeos, transforme a caixa do assunto junto com a mídia. Use contain para conteúdo indivisível. Só use cover se a área importante continuar visível durante toda a ação. Recalcule âncoras e trajetórias após mudar o layout.
- Confira prévias nos dois formatos em entrada, maior ocupação, transições e saída. Compare o mesmo tempo narrativo. Corrija o componente e repita as duas verificações. Exporte apenas as variantes solicitadas.

Se a entrega for fan video com personagem conhecido, consulte [fan art e fan videos](../fan-art-e-videos/SKILL.md) antes de produzir ativos e siga a direção de arte do canal.
