---
name: edicao-av
description: "Construir e renderizar cenas originais."
---

# Construir e renderizar cenas originais

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Use a direção e as restrições do projeto no briefing; consulte o contexto selecionado e suas referências pertinentes quando necessário. Separe direção editorial de tecnologia. Antes de escolher renderer, identifique se a entrega é motion design explicativo/gráfico, animação narrativa de atuação ou montagem convencional.
- Para motion design, siga a [direção de motion](../motion-design/SKILL.md), com mapa de beats, foco e elos planejados. Antes do código, leia as técnicas que o índice dessa skill marca como obrigatórias.
- Para atuação animada, escolha [2D](../animacao-2d/SKILL.md), [3D](../animacao-3d/SKILL.md) ou [anime](../animacao-anime/SKILL.md) segundo a direção; se a plataforma exigir, [animação Roblox](../animacao-roblox/SKILL.md). Técnicas gráficas são apoio quando justificadas, não substituem interpretação/atuação.
- Para montagem convencional, faça cortes motivados por ação, olhar, prova ou forma, preserve eixo de tela e use áudio antecipado/prolongado para conectar planos quando pertinente. Preserve a leitura e a liberdade de composição.

Defina duração pela ação ou narração. Se escolhido Content Lab, use o [fluxo integrado](references/content-lab.md) para planejar cenas autorais e âncoras de palavras/frases antes da geração da fala; o motor resolve tempos medidos após transcrição. Para edição sem âncoras aguarde sincronização real. Implemente composição editável em JavaScript/TypeScript e selecione [Remotion](../remotion/SKILL.md), [HyperFrames](../hyperframes/SKILL.md), [Three.js](../three-js/SKILL.md) ou outra abordagem disponível pelo mecanismo necessário, sem obrigar templates.

## Antes do vídeo inteiro
1. **Lido:** arquivos abertos (skills, referências e artes recebidas), uma decisão por arquivo.
2. **Mapa de passagens:** como cada beat leva ao seguinte.
3. **Amostra:** 15 a 20 s do trecho crítico em movimento, na velocidade real. No normal, aguarde a aprovação da pessoa; no automático, a do revisor audiovisual. Só então renderize ou enfileire o vídeo inteiro. Peça com até 20 s: a amostra é a peça. Mudança de linguagem ou composição pede nova amostra.

## Ligações entre beats
Registre tempo ou âncora, informação, âncora de saída, estado de chegada e motivo de transição. Em motion design contínuo, preserve no handoff projeção, direção e velocidade conforme [transições](../motion-transicoes/SKILL.md); em narrativa, use gesto, olhar, reação ou corte motivado. Calcule estados pelo quadro absoluto/FPS; fixe sementes/recursos e compare o mesmo quadro por seeks distintos. A passagem não deve competir com a prova/fala nem prolongar o plano sem propósito.

Aplique a prancha de revisão abaixo conforme o modo do fluxo de vídeo; só envie/retome o render integral com a amostra e o gate correspondente aprovados. Entregue a lista `Lido:`, o mapa de passagens, fonte, parâmetros, ID do trabalho e, após concluir, arquivo real e log. Para efeitos retrô deliberados consulte [PS2](../retro-ps2/SKILL.md).

## Prancha de revisão
Aplique o [modo do fluxo](../video-longo/SKILL.md#modo-de-produção-vale-também-para-shorts-e-lotes). Renderize quadros estáticos reais da composição vigente (não storyboard imaginado), distribuídos pelos beats e planos: composição característica, entradas/saídas, ação e antes/durante/depois de transições críticas. Inclua início/fim e todos os beats representativos; quando muitos, divida em pranchas legíveis. Use resolução de prévia sem alterar layout/recorte final. Cada quadro tem número estável nesta versão, tempo real, cena/beat, arquivo da imagem; registre ID e revisão da prancha.

Mostre a prancha e os quadros em chat/Claude Code como imagens legíveis, expondo os números; se cliente não exibir imagem diretamente use caminho local legível pelo cliente e leitura de imagem, não só uma descrição. Se não conseguir mostrar, reporte a limitação e não suponha aprovação. Correções por número são encaminhadas ao editor pela referência cena/tempo, preservando o que não mudou; aplique a correção real, regenere automaticamente a prévia válida e apresente novamente, sem a pessoa precisar pedir nova prancha. Uma mudança de composição invalida a aprovação da versão anterior. No normal, aguarde aprovação explícita da prancha atual. No automático, a IA revisa internamente sem aprovação humana, usando prévias disponíveis antes da fila e revisão real ao final quando o motor é autônomo. Com Content Lab siga a [integração](references/content-lab.md). A prancha valida direção visual estática; não comprova fluidez, atuação, sincronia nem mix, que exigem revisão do movimento e áudio reais.

## Composição responsiva nos formatos encomendados
Obrigatória antes de compor: leia [composição responsiva](references/composicao-responsiva.md) e valide cada formato encomendado.

Se a entrega for fan video com personagem conhecido, consulte [fan art e fan videos](../fan-art-e-videos/SKILL.md) antes de produzir ativos e siga a direção de arte do canal.
