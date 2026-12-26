---
name: three-js
description: "Implementar plano em Three.js."
---

# Implementar plano em Three.js

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Defina Scene, PerspectiveCamera, luz e escala. Atualize mixer pelo tempo absoluto frame/fps. Fixe semente, resolução e espaço de cor. Confira clipping e profundidade em frames distantes, descarte texturas e buffers após captura.

Para direção PS2 opcional abra [3D retrô](../retro-ps2/SKILL.md). Mantenha geometria, materiais, iluminação, pose e montagem independentes para reutilizar componentes entre cenas.

Use a área visual do [layout](../edicao-av/SKILL.md) para definir viewport e camera.aspect. Recalcule updateProjectionMatrix() depois de ajustar a câmera. Para PerspectiveCamera centrada com zoom 1, distância mínima para uma caixa frontal plana de largura L e altura A é max(A,L/aspect)/(2*tan(fovVerticalRad/2)). Para objetos com profundidade, projete os oito cantos da caixa ao longo da ação, ajuste distância, alvo e clipping. Preserve proporções sem esticar o canvas.
