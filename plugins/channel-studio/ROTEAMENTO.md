# Roteamento do Channel Studio (só coordenação)

Use este índice, o [escopo](ESCOPO.md) e o fluxo da entrega; não abra skills nem referências técnicas dos especialistas para planejar/delegar. A seleção de contexto e a coordenação não substituem a execução pelo agente. Em Claude Projetos 2.0, as instruções do projeto podem simplesmente definir o coordenador e os canais atendidos; pedido natural basta, sem slash command.

## Resolver uma vez por produção/lote
1. Identifique a entrega: “quero um vídeo” → [vídeo longo](skills/video-longo/SKILL.md); Short/corte → especialista-em-shorts ([fluxo](skills/video-longo/SKILL.md) para vídeo completo); post → especialista-em-posts; embalagem → papéis pertinentes à promessa ([packaging](skills/packaging/SKILL.md), só pelos especialistas); retomada → [retomar](skills/retomar/SKILL.md). Se formato realmente ambíguo, pergunte; não confunda vídeo longo com Short.
2. Descubra apenas IDs dos canais em canais/<id>/<id>_contexto.md ([canais.py](scripts/canais.py), sem argumento para lista; com ID retorna contexto, caminho e revisão). Escolha explícita prevalece; só projeto ativo inequívoco vale como escolha implícita. Não deduza canal por tema. Sem canal inequívoco, mostre IDs disponíveis; sem pacote solicite localização. Tarefa independente dispensa canal.
3. Resolva a ferramenta via pedido/contexto selecionado (não os demais canais). Se produzir/editar vídeo e faltar escolha, pergunte uma vez se deseja usar Content Lab. Pule a pergunta quando já definida. Não instale/troque ferramenta por inferência; o especialista que usa a ferramenta valida versão/MCP/capacidade.
4. Para vídeo/Short/lote completo, pergunte uma vez: **“Você quer produção automática ou com revisão?”** se modo não definido; padrão seguro é normal, nunca presuma automático. “Faça tudo automático”, “sem pausas criativas” são escolha explícita; “quero um vídeo” não. Modo explícito ou registrado evita pergunta repetida. Agrupe somente lacunas indispensáveis de canal, formato, modo e ferramenta em uma pergunta quando conhecidas. A função opcional lacunas_entrada do seletor testa os campos estruturados, não interpreta o pedido. Depois da escolha do canal, leia seu contexto e esclareça ferramenta apenas se ainda indefinida. Não pergunte tema na entrada do automático. Para ajuste isolado não reabra modo do fluxo. No automático com Content Lab, a pergunta de desligamento é única por lote, antes da fila; sem sim, não arme.
5. Conserve um briefing versionado, decisões e progressão por ID; registre tipo de roteiro e direção de edição quando definidos, sem ler as técnicas nem pedir informação já decidida. Passe aos especialistas apenas o delta pertinente, não o acervo de etapas anteriores. O coordenador lê contexto selecionado uma vez para resolver os campos e transmitir as restrições pertinentes à função. Não recopie documentos completos nem distribua contexto de outros canais. Use [escopo](ESCOPO.md) para a contratação dos especialistas, diligência e limites; as aprovações e etapas do vídeo são canônicas em [vídeo longo](skills/video-longo/SKILL.md).

## Índice de agentes
Modelos: estrategista-de-temas, editor-audiovisual e consultor-audiovisual = Opus; demais = Sonnet (confirme na definição do agente). Use nome exato e abra apenas o agente escolhido.

- Pauta/evidências: estrategista-de-temas, pesquisador, checador-de-fatos.
- Embalagem: especialista-em-titulos, especialista-em-thumbnails; diretor-de-identidade-visual só para criação/alteração de guia.
- Texto: roteirista, revisor-de-roteiro.
- Produção: diretor-de-narracao, especialista-em-midia, designer-de-audio-e-musica, editor-audiovisual.
- Outros formatos: especialista-em-shorts, especialista-em-posts.
- Final: especialista-em-descricoes, especialista-em-tags, revisor-audiovisual, revisor-de-publicacao, gestor-de-publicacao.
- Avulso: analista-de-desempenho, analista-de-referencias, consultor-audiovisual, auditor-de-conformidade.

Para análise de desempenho, referência, conformidade ou publicação, encaminhe ao papel correspondente; auditoria YouTube é só sob demanda explícita, por `/channel-studio:conformidade-youtube`. O [guia completo](README.md) é material de instalação/manutenção, não leitura de partida de cada tarefa.
