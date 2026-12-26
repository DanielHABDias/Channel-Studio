---
name: continuar
description: "Retoma um vídeo ou Short do Diazverso de onde parou."
argument-hint: "[VD_0000, SH_0000 ou nome]"
disable-model-invocation: true
---

# Continuar: $ARGUMENTS

1. Ler `${CLAUDE_PLUGIN_ROOT}/skills/diazverso/SKILL.md`. Depois `project_list` e `project_get`. Um projeto aberto só: usar esse. Mais de um: perguntar.
2. Render em andamento: um `job_status`. Ainda rodando, avisar e encerrar.
3. Dizer em até 6 linhas: ID, título, etapa, o que falta (`missing`) e pedido de mudança pendente.
4. Seguir o fluxo de `${CLAUDE_PLUGIN_ROOT}/skills/criar-video/SKILL.md` (longo) ou `${CLAUDE_PLUGIN_ROOT}/skills/criar-short/SKILL.md` (Short) **a partir da etapa atual**:

| Etapa no app | Longo | Short |
| --- | --- | --- |
| `brief` | 2 | 2 |
| `packaging` | 4 | 3 |
| `script` | 5 | 4 |
| `media` | 7 | 4 |
| `narration` | 8 | 5 |
| `edit` | 9, ou 10 se já houver beats aprovados | 6 |
| `review` | 13 | 8 |

Não refazer o que já está aprovado.
