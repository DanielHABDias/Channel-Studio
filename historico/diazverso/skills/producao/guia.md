---
name: producao
description: "Use para iniciar, retomar ou entregar um vídeo Diazverso no Content Lab, montar o kit de publicação, registrar no Drive e na planilha ou analisar métricas do canal."
---

# Produção

O app é operado pela skill `operar` do plugin do Content Lab. Aqui fica só o que é do canal.

## Conexão

`contentlab_status`. Sem a ferramenta, o plugin `contentlab` não está instalado: avisar e oferecer a instalação. Para diagnóstico, conferir só o necessário e responder o que funciona, o que falta e o próximo passo.

Se o criador preferir seguir sem o app, usar as mesmas regras num editor à escolha dele.

## Conduzir

1. **Fluxo:** uma pergunta, `autonomous` ou `review`. Quem narra se decide na etapa Narração.
2. **Ideia:** tese, público e promessa (`pesquisa`).
3. **Embalagem:** `embalagem`. No Short, `titleB` vazio e `thumbnailB: null`. Descrição e tags pedidas antes do roteiro são provisórias.
4. **Roteiro:** `roteiro`, depois `revisao`. Só `narration.text` chega à voz.
5. **Mídia:** `midia`. Importar também a trilha (`role: "music"`) e o **Nox**: `character_import` com `folder` = `${CLAUDE_PLUGIN_ROOT}/assets/brand/nox` e `rightsConfirmedByUser: true` (o personagem é do criador). Sem ele, o plano sai sem apartes.
6. **Narração:** recomendar a gravação do criador; a voz clonada é a alternativa. Voz lisa é o que mais denuncia IA. Depois de montar o WAV, transcrever com `large-v3`: é obrigatório para aprovar a etapa. Conferir antes de editar:
   - frase repetida com palavras de duração quase zero é alucinação;
   - mais de 2 s de fala sem palavras é buraco: refazer só o trecho;
   - corrigir nomes ("rela" → Hela, "Ed Brock" → Eddie Brock).
7. **Edição:** `edicao`, um capítulo por vez.
8. **Render:** `revisao` antes; `render_start`; encerrar o turno.
9. **Entrega, quando o criador voltar:** conferir o MP4 (`revisao`), aprovar Edição, `chapters_get`, descrição, `deliverable_build` e `project_export`.

## Kit de publicação

- Descrição, capítulos e tags: [descrição](references/descricao.md). Montar com `scripts/build_publication_kit.py <entrada.json>`.
- Afiliados: `scripts/affiliate_selection.py`, só ATIVO, pertinente e verificado nesta produção.
- Antes de chamar de final: `scripts/approval_gate.py <revisao.json>`. São nove gates com evidência e a decisão do criador. Com pendência, entregar kit parcial e a próxima ação.
- O criador publica e agenda. Se ele avisar que agendou, registrar AGENDADO com a data futura; na data, PUBLICADO com a URL real.

## Abrir só quando precisar

- Drive e planilha (IDs, promoção de ideia, atualização): [Drive](references/drive.md)
- Sem Drive: [modo manual](references/modo-manual.md)
- Métricas depois de publicar: [performance](references/performance.md)

Fora do app, `scripts/resume.py` grava e confere um ponto de retomada (esquema em `${CLAUDE_PLUGIN_ROOT}/schemas/estado-producao-v1.schema.json`) e `scripts/capability_fallback.py` classifica o que falta no ambiente. Com o app, o estado é o do projeto.
