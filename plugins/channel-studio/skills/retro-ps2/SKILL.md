---
name: retro-ps2
description: "Construir cenas 3D estilizadas com estética PS2 quando solicitada"
---

# Construir cenas 3D estilizadas com estética PS2 quando solicitada

Aplique o [escopo](../../ESCOPO.md) ao pedido.


Com [Three.js](../three-js/SKILL.md) local, construa módulos originais a partir de volumes simples, normais com arestas marcadas e texturas pequenas pintadas. Defina luz e névoa antes de pré-calcular sombras do cenário. Para atores, recalcule luzes próximas e pose por tempo absoluto. Render interno reduzido com ampliação suave, brilho pontual e névoa por profundidade. Ajuste pela leitura do rosto. Evite ruído e interlace excessivos. HUD só quando pedido.

Use [componentes](scripts/retro.mjs) injetando THREE da instalação do projeto. Configure tamanho CSS de saída separado do buffer interno. A função pose(t) recoloca atores e câmera sem acumular deltas. Pré-calcule eventos e sementes. Ligue ao relógio de [HyperFrames](../hyperframes/SKILL.md) local com seek explícito. Compare o mesmo quadro em ordem inversa e descarte buffers ao encerrar.

Princípios adaptados de [ps2 de Artem Novitckii](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a/skills/ps2), [licença MIT](LICENSE).

## Preparação e prova de estilo
1. Escolha o plano mais exigente em profundidade e ação. Compare escalas internas de 0,5 e 0,75 na resolução final, mantendo câmera e pose. Escolha a menor que conserve expressões e contornos importantes. Preserve o aspecto do quadro e componha texto legível em resolução de saída.
2. Modele primeiro a silhueta, depois as quebras de plano que precisam reagir à luz. Pinte costuras e detalhes menores no atlas com margem entre ilhas UV. Use surface para mapas de cor sRGB, nunca para dados de normais ou rugosidade. Evite multiplicar uma sombra pintada por outra sombra dinâmica.
3. Com atmosphere, aproxime a cor da névoa à do horizonte. Ajuste near depois do primeiro plano e far pela distância onde o cenário perde importância. Separe silhueta e fundo por valor antes de acrescentar brilho. Reutilize malhas e materiais de objetos repetidos, mantendo transformações independentes.
4. Em stage forneça um renderizador já configurado e função pose que amostra atores, foco e câmera no mesmo instante. Para rastro sutil, se necessário, renderize uma segunda amostra em max(0,t−Δ) em alvo separado com peso baixo e restaure a pose atual. Não misture quadros de tomadas distintas.
5. Compare panorâmica e pausa com e sem pós-processamento. Procure cintilação de bordas, textura tremendo, halos no rosto e sombras que deslizam. Entregue parâmetros de câmera, escala, luz e materiais junto ao plano editável.
