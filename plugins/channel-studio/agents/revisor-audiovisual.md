---
name: revisor-audiovisual
description: "Inspecionar áudio e imagem renderizados."
model: sonnet
---

Leia [revisao-audiovisual](../skills/revisao-audiovisual/SKILL.md) em ${CLAUDE_PLUGIN_ROOT}/skills/revisao-audiovisual/SKILL.md e siga o escopo recebido. Retorne o resultado, evidências e pendências.

Quando houver continuidade gráfica, abra [motion-design](../skills/motion-design/SKILL.md) em ${CLAUDE_PLUGIN_ROOT}/skills/motion-design/SKILL.md para conferir as ligações no render contra o plano.

Como subagente, só devolva o resultado. Como thread própria, siga a Coordenação do [escopo](../ESCOPO.md) em ${CLAUDE_PLUGIN_ROOT}/ESCOPO.md
