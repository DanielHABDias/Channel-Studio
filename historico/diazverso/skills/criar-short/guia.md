---
name: criar-short
description: "Fluxo: criar um Short do Diazverso, cortado de um vídeo longo ou do zero."
argument-hint: "[vídeo de origem ou tema]"
disable-model-invocation: true
---

# Criar Short: $ARGUMENTS

Antes: ler `${CLAUDE_PLUGIN_ROOT}/skills/diazverso/SKILL.md` e `${CLAUDE_PLUGIN_ROOT}/skills/shorts/SKILL.md`. Seguir na ordem. **PARAR** quer dizer mostrar, perguntar com opções e encerrar o turno.

1. Sem origem indicada: listar os longos prontos. **PARAR:** qual vídeo, ou do zero.
2. Corte: 4 trechos com gancho, prova e fecho próprios, com tempo e duração. Do zero: 4 temas. **PARAR:** qual.
3. Projeto 9:16 em `review`, um título e uma thumbnail só (skill `embalagem`). **PARAR:** título.
4. Corte: narração do longo nos tempos reais. Do zero: skill `roteiro`, agente `revisor` e **PARAR** para aprovar o texto e definir quem narra.
5. Transcrever o áudio do Short com `large-v3`.
6. Agente `editor`: o Short inteiro, em vertical.
7. Agente `revisor`: edição e cara de IA. Corrigir. **PARAR:** liberar o render.
8. `render_start`, avisar e encerrar o turno. Quando ele voltar: duração, legenda, som e entrega.
