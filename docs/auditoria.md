# Migração do acervo
Base [af5c436](https://github.com/DanielHABDias/DiazVerso-Plugin/tree/af5c436d82e7bd346466bf5c714c1acebb606be0/historico). Os 91 arquivos podem ser recuperados nessa revisão. O índice abaixo registra o destino funcional ou a retirada por vínculo com o fluxo antigo. Os modelos de roteiro longo e curto viraram campos de pauta, sem exigir documento ou schema de produção. Exemplos com identidade fixa ficam apenas na revisão anterior. Pendências de escuta e render continuam abertas.
- edicao — Direção, movimento, som, poses e ritmo em edicao-av, motion-design, design-de-som e guia DiazVerso. Receitas e nomes de cenas fixas descontinuados.
- embalagem — Critérios em titulos, thumbnails e guia local. Contratos específicos de Drive e validação de variantes fixas aposentados.
- midia — Pesquisa, aquisição e direitos. Sem rotas específicas de download.
- pesquisa — Estratégia, pesquisa e base datada preservada no canal.
- producao — Retomada idempotente, descrição, aprovação e métricas. Sem conectores de planilha, afiliados ou gravação por IDs fixos.
- revisao — Checagem, revisão de roteiro, revisão audiovisual e de publicação. Correção pontual no fluxo de vídeo.
- roteiro — Estrutura por blocos em roteiro e direção do canal. Removida a geração de documentos externos.
- shorts — Recorte, legendas e revisão vertical em shorts. Sem preset obrigatório.

## Dependências
Apenas a abordagem PS2 de Artem Novitckii foi adaptada. O gerador original importa kit/anim, prevê setup, Three.js e GSAP e combina cenário, efeitos e HUD. Nenhum instalador, HTML, cena, personagem ou mídia foi incorporado. Módulos locais recebem o Three.js do projeto e o tempo do renderizador. Não foi instalada biblioteca de diagramas. CI testa matemática e eventos com objetos simulados, sem validar aparência ou render WebGL.

## Inventário
| Origem dentro de historico | Decisão |
|---|---|
| README.md | Registro anterior na base |
| diazverso/docs/pendencias.md | Registro anterior na base |
| diazverso/schemas/estado-producao-v1.schema.json | Contrato antigo retirado, consultar base |
| diazverso/skills/continuar/guia.md | Fluxos do CLAUDE.md |
| diazverso/skills/criar-short/guia.md | Fluxos do CLAUDE.md |
| diazverso/skills/criar-video/guia.md | Fluxos do CLAUDE.md |
| diazverso/skills/diazverso/guia.md | Contexto e formatos do canal |
| diazverso/skills/diazverso/references/formatos-editoriais.md | Contexto e formatos do canal |
| diazverso/skills/edicao/guia.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/cenas-de-destaque.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/cenas-narrativas.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/direcao-audiovisual.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/estilos-reels.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/extras.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/linguagem.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/montagens-2d.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/musica.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/narracao.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/padrao-de-edicao.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/padrao-visual.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/poses.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/receitas.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/regras-do-kit.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/som.md | Síntese em edicao acima |
| diazverso/skills/edicao/references/transicoes-e-movimento.md | Síntese em edicao acima |
| diazverso/skills/edicao/scripts/build_motion_sfx.mjs | [Adaptado](../plugins/channel-studio/skills/design-de-som/scripts/build_motion_sfx.mjs) |
| diazverso/skills/embalagem/examples/thumbnail-brief.example.json | Contrato antigo retirado, consultar base |
| diazverso/skills/embalagem/guia.md | Síntese em embalagem acima |
| diazverso/skills/embalagem/references/angulos-de-titulo.md | Síntese em embalagem acima |
| diazverso/skills/embalagem/references/conferencia-da-arte.md | Síntese em embalagem acima |
| diazverso/skills/embalagem/references/modelos-de-thumbnail.md | Síntese em embalagem acima |
| diazverso/skills/embalagem/scripts/review_thumbnail.py | Contrato antigo retirado, consultar base |
| diazverso/skills/embalagem/scripts/validate_thumbnail_brief.py | Contrato antigo retirado, consultar base |
| diazverso/skills/midia/guia.md | Síntese em midia acima |
| diazverso/skills/midia/references/baixar-midia.md | Síntese em midia acima |
| diazverso/skills/midia/references/imagens-e-direitos.md | Síntese em midia acima |
| diazverso/skills/midia/references/manifest-and-timing.md | Síntese em midia acima |
| diazverso/skills/midia/references/sourcing-and-routing.md | Síntese em midia acima |
| diazverso/skills/pesquisa/guia.md | Síntese em pesquisa acima |
| diazverso/skills/pesquisa/references/acesso-web.md | Síntese em pesquisa acima |
| diazverso/skills/pesquisa/references/pautas-comparativas.md | Síntese em pesquisa acima |
| diazverso/skills/posts/guia.md | Fluxos do CLAUDE.md |
| diazverso/skills/producao/guia.md | Síntese em producao acima |
| diazverso/skills/producao/references/descricao.md | Síntese em producao acima |
| diazverso/skills/producao/references/deteccao-idempotente.md | Síntese em producao acima |
| diazverso/skills/producao/references/drive.md | Síntese em producao acima |
| diazverso/skills/producao/references/estrutura.md | Síntese em producao acima |
| diazverso/skills/producao/references/modo-manual.md | Síntese em producao acima |
| diazverso/skills/producao/references/performance.md | Síntese em producao acima |
| diazverso/skills/producao/scripts/affiliate_selection.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/analyze_metrics.py | [Adaptado](../plugins/channel-studio/skills/analise-de-desempenho/scripts/analyze_metrics.py) |
| diazverso/skills/producao/scripts/approval_gate.py | [Adaptado](../plugins/channel-studio/skills/publicacao-multiplataforma/scripts/approval_gate.py) |
| diazverso/skills/producao/scripts/build_publication_kit.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/capability_fallback.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/discover_structure.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/promotion.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/resume.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/sheets_batch.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/upsert_production.py | Contrato antigo retirado, consultar base |
| diazverso/skills/producao/scripts/validate_sheet_schema.py | Contrato antigo retirado, consultar base |
| diazverso/skills/revisao/examples/short-remotion-props.example.json | Contrato antigo retirado, consultar base |
| diazverso/skills/revisao/guia.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/aprovacao.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/cara-de-ia.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/edicao.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/embalagem.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/estrutura.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/fatos.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/qa.md | Síntese em revisao acima |
| diazverso/skills/revisao/references/voz.md | Síntese em revisao acima |
| diazverso/skills/revisao/scripts/correction_loop.py | Contrato antigo retirado, consultar base |
| diazverso/skills/revisao/scripts/extract_review_frames.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/extract_review_frames.py) |
| diazverso/skills/revisao/scripts/review_audio.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/review_audio.py) |
| diazverso/skills/revisao/scripts/review_pacing.py | [Adaptado](../plugins/channel-studio/skills/revisao-de-roteiro/scripts/review_pacing.py) |
| diazverso/skills/revisao/scripts/review_rights.py | [Adaptado](../plugins/channel-studio/skills/revisao-de-publicacao/scripts/review_rights.py) |
| diazverso/skills/revisao/scripts/review_technical.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/review_technical.py) |
| diazverso/skills/revisao/scripts/review_visual.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/review_visual.py) |
| diazverso/skills/revisao/scripts/test_variedade.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/test_variedade.py) |
| diazverso/skills/revisao/scripts/validate_composition.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/validate_composition.py) |
| diazverso/skills/revisao/scripts/variedade.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/variedade.py) |
| diazverso/skills/roteiro/guia.md | Síntese em roteiro acima |
| diazverso/skills/roteiro/references/escrita.md | Síntese em roteiro acima |
| diazverso/skills/roteiro/references/google-doc.md | Síntese em roteiro acima |
| diazverso/skills/roteiro/scripts/build_requests.py | Contrato antigo retirado, consultar base |
| diazverso/skills/shorts/guia.md | Síntese em shorts acima |
| diazverso/skills/shorts/references/preset-vertical-v1.json | Contrato antigo retirado, consultar base |
| diazverso/skills/shorts/scripts/captions.py | [Adaptado](../plugins/channel-studio/skills/shorts/scripts/captions.py) |
| diazverso/skills/shorts/scripts/check_preset.py | Contrato antigo retirado, consultar base |
| diazverso/skills/shorts/scripts/review_short.py | Contrato antigo retirado, consultar base |
| diazverso/templates/roteiro-longo-v1.json | Contrato antigo retirado, consultar base |
| diazverso/templates/roteiro-short-v1.json | Contrato antigo retirado, consultar base |
