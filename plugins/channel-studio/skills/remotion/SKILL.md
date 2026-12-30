---
name: remotion
description: "Compor em React e Remotion."
---

# Compor em React e Remotion

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Leia versões e licença do projeto. Defina Composition com fps, dimensões e duração em frames. Use Sequence e useCurrentFrame com tempos locais, interpolate com extremos limitados e fontes carregadas. Compare stills nas fronteiras e renderize com CLI local fixando props e versão.

Se a entrega exigir duas proporções, registre duas Composition com IDs distintos e o mesmo componente React; caso contrário, registre só a proporção pedida. Leia width, height e fps com useVideoConfig() e passe-os ao [layout compartilhado](../edicao-av/SKILL.md). Mantenha props de conteúdo comuns e overrides editoriais separados. Ao mudar fps, converta segundos em frames e valide a duração de cada Sequence.
