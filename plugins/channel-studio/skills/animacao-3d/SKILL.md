---
name: animacao-3d
description: "Planejar atuação e câmera 3D."
---

# Planejar atuação e câmera 3D

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Bloqueie volumes em escala coerente, rig e limites articulares. Fixe pés no contato, projete centro de massa e refine aceleração e sobreposição. Teste eixo, lente, luz e sombras com prévia simples antes do render em Blender ou three-js.

## Estética PS2 opcional
Com [Three.js](../three-js/SKILL.md) local, construa módulos originais a partir de volumes simples, normais com arestas marcadas e texturas pequenas pintadas. Defina luz e névoa antes de pré-calcular sombras do cenário. Para atores, recalcule luzes próximas e pose por tempo absoluto. Render interno reduzido com ampliação suave, brilho pontual e névoa por profundidade. Ajuste pela leitura do rosto. Evite ruído e interlace excessivos. HUD só quando pedido.

Use [componentes](scripts/retro.mjs) injetando THREE da instalação do projeto. Configure tamanho CSS de saída separado do buffer interno. A função pose(t) recoloca atores e câmera sem acumular deltas. Pré-calcule eventos e sementes. Ligue ao relógio de [HyperFrames](../hyperframes/SKILL.md) local com seek explícito. Compare o mesmo quadro em ordem inversa e descarte buffers ao encerrar.

Princípios adaptados de [ps2 de Artem Novitckii](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a/skills/ps2), [licença MIT](LICENSE).
