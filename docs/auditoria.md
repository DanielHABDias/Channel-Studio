# Migração do acervo
Base [af5c436](https://github.com/DanielHABDias/DiazVerso-Plugin/tree/af5c436d82e7bd346466bf5c714c1acebb606be0/historico). Os 91 arquivos podem ser recuperados nessa revisão. O índice abaixo registra o destino funcional ou a retirada por vínculo com o fluxo antigo. Os modelos de roteiro longo e curto viraram campos de pauta, sem exigir documento ou schema de produção. Exemplos com identidade fixa ficam apenas na revisão anterior.
- edicao — Direção, movimento, som, poses e ritmo em edicao-av, motion-design, design-de-som e guia local. Receitas e nomes de cenas fixas descontinuados.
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
| Origem relativa ao pacote anterior | Decisão |
|---|---|
| README.md | Registro anterior na base |
| docs/pendencias.md | Registro anterior na base |
| schemas/estado-producao-v1.schema.json | Contrato antigo retirado, consultar base |
| skills/continuar/guia.md | Fluxos do CLAUDE.md |
| skills/criar-short/guia.md | Fluxos do CLAUDE.md |
| skills/criar-video/guia.md | Fluxos do CLAUDE.md |
| skills/{canal}/guia.md | Contexto e formatos do canal |
| skills/{canal}/references/formatos-editoriais.md | Contexto e formatos do canal |
| skills/edicao/guia.md | Síntese em edicao acima |
| skills/edicao/references/cenas-de-destaque.md | Síntese em edicao acima |
| skills/edicao/references/cenas-narrativas.md | Síntese em edicao acima |
| skills/edicao/references/direcao-audiovisual.md | Síntese em edicao acima |
| skills/edicao/references/estilos-reels.md | Síntese em edicao acima |
| skills/edicao/references/extras.md | Síntese em edicao acima |
| skills/edicao/references/linguagem.md | Síntese em edicao acima |
| skills/edicao/references/montagens-2d.md | Síntese em edicao acima |
| skills/edicao/references/musica.md | Síntese em edicao acima |
| skills/edicao/references/narracao.md | Síntese em edicao acima |
| skills/edicao/references/padrao-de-edicao.md | Síntese em edicao acima |
| skills/edicao/references/padrao-visual.md | Síntese em edicao acima |
| skills/edicao/references/poses.md | Síntese em edicao acima |
| skills/edicao/references/receitas.md | Síntese em edicao acima |
| skills/edicao/references/regras-do-kit.md | Síntese em edicao acima |
| skills/edicao/references/som.md | Síntese em edicao acima |
| skills/edicao/references/transicoes-e-movimento.md | Síntese em edicao acima |
| skills/edicao/scripts/build_motion_sfx.mjs | [Adaptado](../plugins/channel-studio/skills/design-de-som/scripts/build_motion_sfx.mjs) |
| skills/embalagem/examples/thumbnail-brief.example.json | Contrato antigo retirado, consultar base |
| skills/embalagem/guia.md | Síntese em embalagem acima |
| skills/embalagem/references/angulos-de-titulo.md | Síntese em embalagem acima |
| skills/embalagem/references/conferencia-da-arte.md | Síntese em embalagem acima |
| skills/embalagem/references/modelos-de-thumbnail.md | Síntese em embalagem acima |
| skills/embalagem/scripts/review_thumbnail.py | Contrato antigo retirado, consultar base |
| skills/embalagem/scripts/validate_thumbnail_brief.py | Contrato antigo retirado, consultar base |
| skills/midia/guia.md | Síntese em midia acima |
| skills/midia/references/baixar-midia.md | Síntese em midia acima |
| skills/midia/references/imagens-e-direitos.md | Síntese em midia acima |
| skills/midia/references/manifest-and-timing.md | Síntese em midia acima |
| skills/midia/references/sourcing-and-routing.md | Síntese em midia acima |
| skills/pesquisa/guia.md | Síntese em pesquisa acima |
| skills/pesquisa/references/acesso-web.md | Síntese em pesquisa acima |
| skills/pesquisa/references/pautas-comparativas.md | Síntese em pesquisa acima |
| skills/posts/guia.md | Fluxos do CLAUDE.md |
| skills/producao/guia.md | Síntese em producao acima |
| skills/producao/references/descricao.md | Síntese em producao acima |
| skills/producao/references/deteccao-idempotente.md | Síntese em producao acima |
| skills/producao/references/drive.md | Síntese em producao acima |
| skills/producao/references/estrutura.md | Síntese em producao acima |
| skills/producao/references/modo-manual.md | Síntese em producao acima |
| skills/producao/references/performance.md | Síntese em producao acima |
| skills/producao/scripts/affiliate_selection.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/analyze_metrics.py | [Adaptado](../plugins/channel-studio/skills/analise-de-desempenho/scripts/analyze_metrics.py) |
| skills/producao/scripts/approval_gate.py | [Adaptado](../plugins/channel-studio/skills/publicacao-multiplataforma/scripts/approval_gate.py) |
| skills/producao/scripts/build_publication_kit.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/capability_fallback.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/discover_structure.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/promotion.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/resume.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/sheets_batch.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/upsert_production.py | Contrato antigo retirado, consultar base |
| skills/producao/scripts/validate_sheet_schema.py | Contrato antigo retirado, consultar base |
| skills/revisao/examples/short-remotion-props.example.json | Contrato antigo retirado, consultar base |
| skills/revisao/guia.md | Síntese em revisao acima |
| skills/revisao/references/aprovacao.md | Síntese em revisao acima |
| skills/revisao/references/cara-de-ia.md | Síntese em revisao acima |
| skills/revisao/references/edicao.md | Síntese em revisao acima |
| skills/revisao/references/embalagem.md | Síntese em revisao acima |
| skills/revisao/references/estrutura.md | Síntese em revisao acima |
| skills/revisao/references/fatos.md | Síntese em revisao acima |
| skills/revisao/references/qa.md | Síntese em revisao acima |
| skills/revisao/references/voz.md | Síntese em revisao acima |
| skills/revisao/scripts/correction_loop.py | Contrato antigo retirado, consultar base |
| skills/revisao/scripts/extract_review_frames.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/extract_review_frames.py) |
| skills/revisao/scripts/review_audio.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/review_audio.py) |
| skills/revisao/scripts/review_pacing.py | [Adaptado](../plugins/channel-studio/skills/revisao-de-roteiro/scripts/review_pacing.py) |
| skills/revisao/scripts/review_rights.py | [Adaptado](../plugins/channel-studio/skills/revisao-de-publicacao/scripts/review_rights.py) |
| skills/revisao/scripts/review_technical.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/review_technical.py) |
| skills/revisao/scripts/review_visual.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/review_visual.py) |
| skills/revisao/scripts/test_variedade.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/test_variedade.py) |
| skills/revisao/scripts/validate_composition.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/validate_composition.py) |
| skills/revisao/scripts/variedade.py | [Adaptado](../plugins/channel-studio/skills/revisao-audiovisual/scripts/variedade.py) |
| skills/roteiro/guia.md | Síntese em roteiro acima |
| skills/roteiro/references/escrita.md | Síntese em roteiro acima |
| skills/roteiro/references/google-doc.md | Síntese em roteiro acima |
| skills/roteiro/scripts/build_requests.py | Contrato antigo retirado, consultar base |
| skills/shorts/guia.md | Síntese em shorts acima |
| skills/shorts/references/preset-vertical-v1.json | Contrato antigo retirado, consultar base |
| skills/shorts/scripts/captions.py | [Adaptado](../plugins/channel-studio/skills/shorts/scripts/captions.py) |
| skills/shorts/scripts/check_preset.py | Contrato antigo retirado, consultar base |
| skills/shorts/scripts/review_short.py | Contrato antigo retirado, consultar base |
| templates/roteiro-longo-v1.json | Contrato antigo retirado, consultar base |
| templates/roteiro-short-v1.json | Contrato antigo retirado, consultar base |


**Atualização 3.14.0:** as antigas integrações específicas anime/PS2 foram retiradas da produção ativa. Fichas de arte anteriores foram preservadas historicamente, e as técnicas gerais 2D/3D permanecem. A nova adaptação Roblox-like consta no [levantamento editorial e de animação](fontes-roteiro-narracao.md).

**Atualização 3.14.1:** após nova autorização do criador, o acervo histórico de quatro PNGs anime/PS2 do DiazAnimations foi retirado do pacote ativo. A identidade e o contrato de modelo 3D reutilizável foram atualizados; ativos de demais canais permanecem fora desse escopo. Nova prancha visual do Nox aprovada e incluída no pacote; não há rig funcional aprovado.
