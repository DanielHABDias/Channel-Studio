---
name: video-longo
description: "Criar um vídeo do tema à entrega, com decisões humanas e retomada de áudio."
argument-hint: "[canal e tema ou objetivo]"
---

# Da hipótese de clique à entrega

Aplique o [escopo](../../ESCOPO.md) ao pedido recebido em $ARGUMENTS. Se faltar algum dado, use o contexto confirmado e esclareça apenas lacunas que impeçam avançar.

Use o [índice de especialistas](../../README.md) para abrir apenas as técnicas necessárias. Use a ficha de [packaging](../packaging/SKILL.md) da pauta à versão final; cada especialista acrescenta seu delta. Os nomes indicam responsabilidades. Ajuste a sequência ao material aprovado. Cada etapa é feita pelo agente dela (Coordenação do escopo).

## Pontos de intervenção
Execute só o escopo pedido. Antes de cada pausa confira a escolha, a versão e a evidência no projeto. Pule decisões já resolvidas. Apresente a entrega e peça apenas a decisão indicada. Pare até receber resposta. Não trate silêncio como aprovação. As etapas automáticas avançam sem confirmação por agente.

1. **PAUSA DO USUÁRIO — escolher tema.** Se o usuário já escolheu a pauta, prossiga. Senão, estrategista-de-temas apresenta opções de tema e recorte com pergunta, público, evidência e oportunidade. Aguarde a seleção.
2. **PAUSA DO USUÁRIO — aprovar embalagem conjunta.** Antes de escrever, especialista-em-titulos e especialista-em-thumbnails apresentam título e proposta visual juntos, com a promessa, a contribuição distinta de cada superfície e a prova esperada. Preserve variantes aprovadas. Acione diretor-de-identidade-visual só para criar ou alterar o guia.
3. **ETAPA AUTOMÁTICA — pesquisar, escrever e revisar.** pesquisador reúne fontes, roteirista desenvolve o texto, checador-de-fatos verifica afirmações e revisor-de-roteiro avalia a narrativa. Corrija automaticamente os achados e confira a mesma versão. **PAUSA DO USUÁRIO** — Entregue o roteiro revisado para aprovação antes da produção.
4. **ETAPA AUTOMÁTICA — aplicar a voz do contexto.** Use a decisão do canal ou do pedido. Se o modo estiver indefinido, **PAUSA DO USUÁRIO** para defini-lo. O diretor-de-narracao aplica [narração](../narracao/SKILL.md).
   - **PAUSA DO USUÁRIO** — Voz humana sem tomada válida — entregue roteiro aprovado e direção de gravação. Avise “Agora preciso da sua gravação desta versão. Envie o áudio para eu retomar pela sincronização.” Pause. Ao receber, confira versão, integridade e duração, transcreva e sincronize. Não volte à pauta.
   - Sintética — use o provedor e a configuração já autorizados sem reconfirmar por vídeo, desde que compatíveis com o destino. Se faltar acesso ou autorização, informe o bloqueio específico. Se escolhido Content Lab, planeje a síntese em blocos e a sincronização por fala junto à edição conforme [integração](../edicao-av/references/content-lab.md), sem esperar a voz pronta para planejar.
   - Sem locução ou com áudio válido reutilizável — prossiga sem solicitar nova gravação.
5. **ETAPA AUTOMÁTICA — produção e revisão.** especialista-em-midia, designer-de-audio-e-musica e editor-audiovisual trabalham em paralelo quando independentes. Com Content Lab prepare metadados pelos especialistas antes da fila, importe mídias autorizadas, registre código livre e submeta uma cadeia por projeto conforme [integração](../edicao-av/references/content-lab.md); se necessário, use etapas do MCP. Sem essa escolha, integre áudio, cenas e legendas, gere prévia e render. Com o corte real, especialista-em-descricoes e especialista-em-tags conferem metadados e capítulos. revisor-audiovisual confere o arquivo e revisor-de-publicacao cruza promessa, pacote e destino. Corrija e reteste só falhas e dependências atingidas. Consulte consultor-audiovisual apenas se útil.
6. **PAUSA DO USUÁRIO — aprovação final.** Apresente o vídeo revisado, versão, embalagem e metadados. Após aprovação, gestor-de-publicacao reúne a [entrega](../publicacao-multiplataforma/SKILL.md). Aprovar o vídeo não autoriza publicar ou agendar.

## Retomada e exceções
Em lote, coordene todos os projetos com os especialistas, registre aprovação por versão e escolha review/autonomous no Content Lab sem suprimir pausas requeridas pelo estúdio. Envie os projetos prontos em ordem; a fila global executa cada um sem a IA aguardando. Registre etapa, versão, decisão, jobId se houver e evidência por item. Se a pesquisa mudar materialmente a promessa, reabra a embalagem. Se a correção alterar o roteiro aprovado, reabra o texto. Preserve as demais decisões válidas. Para bloqueio técnico tente primeiro uma recuperação autorizada. Só interrompa se faltar uma ação humana indispensável. Nunca avance com revisão bloqueada.

Na retomada, o [seletor de etapa](scripts/etapa.mjs) recebe estados verificados da versão atual. Use true apenas com evidência e, em entregas parciais, limite o fluxo às etapas aplicáveis. Para Content Lab, use `ferramentaEdicao:content-lab`, disponibilidade e compatibilidade verificadas, `planoPronto` e estado/nextAction reais do job em `pipelineEstado` e `pipelineProximaAcao`. Marque render/áudio somente após verificar arquivos; revisão requer retomada explícita. O seletor não concede permissões.

## Histórias animadas
Use o mesmo fluxo para uma história original. Na pauta defina desejo, obstáculo e consequência. Na embalagem apresente o dilema sem revelar o desfecho. Na revisão confira a lógica das escolhas, os direitos e os fatos reais citados. Antes do acabamento, teste o ritmo internamente com storyboard e animatic usando áudio guia.

O editor-audiovisual mantém atuação, câmera e montagem na mesma linha do tempo. Abra [edição](../edicao-av/SKILL.md) e apenas a técnica pertinente. Se o canal optar por uma história em 3D, siga [animação 3D](../animacao-3d/SKILL.md), valide primeiro um plano com os elementos originais do projeto, depois produza os demais planos e revise o corte com o som final. Para vertical, aplique o recorte de [shorts](../shorts/SKILL.md) na composição.
