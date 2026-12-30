# Channel Studio Plugin
No Claude Code, peça uma entrega específica ou use /channel-studio:setup e /channel-studio:analise-de-referencias. Para coordenação, abra o [índice de roteamento](ROTEAMENTO.md); para especialistas, aplique o [escopo](ESCOPO.md).

## Adicionar um canal
Crie canais/<id>/<id>_contexto.md com um identificador curto em minúsculas. Registre público, idioma, voz se houver, direção visual, formatos e limites de publicação. Acrescente identidade e referências apenas quando úteis. Indique o ID ao chamar uma skill. Não é necessário alterar o plugin ou cadastrar agentes.

## Fluxos
- [`/channel-studio:video-longo`](skills/video-longo/SKILL.md) canal e tema ou objetivo
- [`/channel-studio:packaging`](skills/packaging/SKILL.md) canal e ideia ou vídeo
- [`/channel-studio:shorts`](skills/shorts/SKILL.md) canal e trecho ou ideia
- [`/channel-studio:posts`](skills/posts/SKILL.md) canal, rede e objetivo
- [`/channel-studio:analise-de-referencias`](skills/analise-de-referencias/SKILL.md) fonte e pergunta
- [`/channel-studio:analise-de-desempenho`](skills/analise-de-desempenho/SKILL.md) canal, período e dados
- [`/channel-studio:publicacao-multiplataforma`](skills/publicacao-multiplataforma/SKILL.md) versão, destino e ação
- [`/channel-studio:retomar`](skills/retomar/SKILL.md) canal e projeto

## Packaging editorial
A skill [packaging](skills/packaging/SKILL.md) reúne tema, ângulo, título, capa, hook e payoff em um contrato compartilhado entre especialistas. Abra só as referências pertinentes; o canal define identidade, formatos e variantes. O [fluxo de vídeo](skills/video-longo/SKILL.md) define o modo normal com aprovações e o automático explícito; ambos mantêm revisões internas.

## Produção com Content Lab
A ferramenta de produção é definida pelo contexto do canal ou pelo pedido, uma vez por projeto ou lote. Consulte [integração](skills/edicao-av/references/content-lab.md) quando escolher Content Lab: MCP ativo, narração sintética em blocos, edição ancorada por fala, fila serial e retomada por ID. Os agentes do estúdio definem a criação e a revisão; o Lab executa o processamento.

## Especialistas e entradas
- [estrategista-de-temas](agents/estrategista-de-temas.md) → [estrategia-de-temas](skills/estrategia-de-temas/SKILL.md)
- [pesquisador](agents/pesquisador.md) → [pesquisa](skills/pesquisa/SKILL.md)
- [roteirista](agents/roteirista.md) → [roteiro](skills/roteiro/SKILL.md)
- [checador-de-fatos](agents/checador-de-fatos.md) → [checagem-de-fatos](skills/checagem-de-fatos/SKILL.md)
- [revisor-de-roteiro](agents/revisor-de-roteiro.md) → [revisao-de-roteiro](skills/revisao-de-roteiro/SKILL.md)
- [diretor-de-identidade-visual](agents/diretor-de-identidade-visual.md) → [identidade-visual](skills/identidade-visual/SKILL.md)
- [especialista-em-titulos](agents/especialista-em-titulos.md) → [titulos](skills/titulos/SKILL.md)
- [especialista-em-thumbnails](agents/especialista-em-thumbnails.md) → [thumbnails](skills/thumbnails/SKILL.md)
- [especialista-em-descricoes](agents/especialista-em-descricoes.md) → [descricoes](skills/descricoes/SKILL.md)
- [especialista-em-tags](agents/especialista-em-tags.md) → [tags-e-hashtags](skills/tags-e-hashtags/SKILL.md)
- [especialista-em-midia](agents/especialista-em-midia.md) → [pesquisa-de-midia](skills/pesquisa-de-midia/SKILL.md)
- [diretor-de-narracao](agents/diretor-de-narracao.md) → [narracao](skills/narracao/SKILL.md)
- [designer-de-audio-e-musica](agents/designer-de-audio-e-musica.md) → [design-de-som](skills/design-de-som/SKILL.md)
- [editor-audiovisual](agents/editor-audiovisual.md) → [edicao-av](skills/edicao-av/SKILL.md), [motion design](skills/motion-design/SKILL.md), [animação 2D](skills/animacao-2d/SKILL.md), [3D](skills/animacao-3d/SKILL.md) e [Roblox-like](skills/animacao-roblox/SKILL.md), com leitura obrigatória conforme o tipo de edição
- [especialista-em-shorts](agents/especialista-em-shorts.md) → [shorts](skills/shorts/SKILL.md)
- [especialista-em-posts](agents/especialista-em-posts.md) → [posts](skills/posts/SKILL.md)
- [revisor-audiovisual](agents/revisor-audiovisual.md) → [revisao-audiovisual](skills/revisao-audiovisual/SKILL.md)
- [revisor-de-publicacao](agents/revisor-de-publicacao.md) → [revisao-de-publicacao](skills/revisao-de-publicacao/SKILL.md)
- [gestor-de-publicacao](agents/gestor-de-publicacao.md) → [publicacao-multiplataforma](skills/publicacao-multiplataforma/SKILL.md)
- [analista-de-desempenho](agents/analista-de-desempenho.md) → [analise-de-desempenho](skills/analise-de-desempenho/SKILL.md)
- [consultor-audiovisual](agents/consultor-audiovisual.md) → [consultoria-audiovisual](skills/consultoria-audiovisual/SKILL.md)
- [analista-de-referencias](agents/analista-de-referencias.md) → [analise-de-referencias](skills/analise-de-referencias/SKILL.md)
- [auditor-de-conformidade](agents/auditor-de-conformidade.md) → [conformidade-youtube](skills/conformidade-youtube/SKILL.md) (sob demanda)

## Direção de motion design
Para motion gráfico/editorial, [motion-design](skills/motion-design/SKILL.md) é a porta de entrada. Selecione só o necessário dentre [coreografia](skills/motion-coreografia/SKILL.md), [transições](skills/motion-transicoes/SKILL.md), [tipografia cinética](skills/motion-tipografia/SKILL.md), [composição e câmera](skills/motion-composicao/SKILL.md), [construção espacial](skills/motion-espacial/SKILL.md) ou [diagramas animados](skills/diagramas-animados/SKILL.md). Contexto decide a gramática; renderer é decisão independente. Para animação narrativa, o editor escolhe 2D, 3D ou anime segundo o projeto.

## Auditoria opcional
Use `/channel-studio:conformidade-youtube <id> prevenção` ou `/channel-studio:conformidade-youtube <id> recurso YPP` com aviso sem dados pessoais. Para preservar evidências basta o [manifesto opcional](skills/conformidade-youtube/references/processo.md). Nenhuma etapa adicional na produção.

## Criação de fã
- [Fan art e fan videos](skills/fan-art-e-videos/SKILL.md) sob demanda para capas, imagens, What Ifs e histórias com personagens conhecidos.
