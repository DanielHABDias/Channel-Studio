# Channel Studio

## Entrada do Orquestrador

- Este repositório distribui o plugin `channel-studio` em `plugins/channel-studio/`. Confira o manifesto e o catálogo de agentes, skills e comandos realmente disponíveis na sessão. O Núcleo resolve descoberta, coordenação e contexto; não presuma instalação apenas por encontrar o repositório.
- Use o [escopo](plugins/channel-studio/ESCOPO.md) para descobrir canais e selecionar somente o solicitado. Se houver vários e o pedido não definir um alvo, liste os disponíveis e pergunte qual usar; dispense essa escolha em tarefas técnicas independentes. Cada canal mantém seu `<id>_contexto.md`, referências, ativos e `HANDOFF.md` de produção; leia somente o pacote selecionado e o handoff pertinente ao projeto.
- Consulte a [skill de setup](plugins/channel-studio/skills/setup/SKILL.md) para diagnosticar o ambiente necessário à tarefa quando houver lacunas, mudança de máquina/versão ou falha. Reutilize o que já foi verificado e não instale dependências desnecessárias.

## Coordenação e retomada
O Orquestrador do Núcleo segue plugins/channel-studio/ESCOPO.md. Identifique canal, projeto, versão e entrega. Consulte referências pontuais e <id>_grafo/graph.json apenas se existir e compensar. Gestor de Contexto atualiza incrementalmente. Selecione especialistas pelo [índice](plugins/channel-studio/README.md). Haiku pode auxiliar tarefas simples quando houver ganho. Um escritor por projeto. Consolida o HANDOFF quem conduz a entrega (o Orquestrador no chat comum, a própria thread em Projetos), ao fim, a pedido ou por necessidade crítica, com estado, decisão e próximo passo. Mantenha registros técnicos no projeto.

Em mudanças use branch, preserve ativos e avisos e execute python scripts/validar.py.


## Fluxos do estúdio
Encaminhe pedidos naturais e comandos ao mesmo fluxo pelo índice abaixo. A [seleção do canal](plugins/channel-studio/ESCOPO.md) vem antes das decisões do fluxo. Toda tarefa de verdade, mesmo pontual, é feita pelo agente especializado com a skill dele, nunca o catálogo em bloco. Perguntas simples e operações mecânicas podem ser diretas ou encaminhadas ao Haiku. Se o plugin não estiver instalado, leia a skill vinculada. Para produção ou edição de vídeo, confirme a ferramenta uma vez conforme o [escopo](plugins/channel-studio/ESCOPO.md#aplicação); se o pedido ou contexto escolher Content Lab, os especialistas seguem também [contentlab:operar e a integração](plugins/channel-studio/skills/edicao-av/references/content-lab.md).

| Comando e entrada | Entrega |
| --- | --- |
| [`/channel-studio:video-longo`](plugins/channel-studio/skills/video-longo/SKILL.md) canal e tema ou objetivo | Da hipótese de clique à entrega |
| [`/channel-studio:shorts`](plugins/channel-studio/skills/shorts/SKILL.md) canal e trecho ou ideia | Corte ou original vertical |
| [`/channel-studio:posts`](plugins/channel-studio/skills/posts/SKILL.md) canal, rede e objetivo | Post, Story ou carrossel |
| [`/channel-studio:analise-de-referencias`](plugins/channel-studio/skills/analise-de-referencias/SKILL.md) fonte e pergunta | Estudo de linguagem audiovisual |
| [`/channel-studio:analise-de-desempenho`](plugins/channel-studio/skills/analise-de-desempenho/SKILL.md) canal, período e dados | Comparação de resultados |
| [`/channel-studio:publicacao-multiplataforma`](plugins/channel-studio/skills/publicacao-multiplataforma/SKILL.md) versão, destino e ação | Pacote ou publicação autorizada |
| [`/channel-studio:retomar`](plugins/channel-studio/skills/retomar/SKILL.md) canal e projeto | Continuar da última versão verificada |
