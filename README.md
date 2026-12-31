# Channel Studio

Plugin modular para Claude voltado à produção de conteúdo audiovisual em canais independentes. Reúne agentes e skills especializados em pesquisa, roteiro, narração, motion design, animação, edição, revisão, publicação e análise de desempenho.

O [Channel Studio Plugin](plugins/channel-studio/README.md) contém 23 agentes e 44 skills na versão 3.16.14. As capacidades são reutilizáveis entre canais; cada canal fornece seu próprio contexto, identidade, idioma e referências.

## Instalação

**Claude na web:** em [Plugins](https://claude.ai/plugins), adicione um marketplace a partir de `https://github.com/DanielHABDias/Channel-Studio` e habilite `channel-studio`. A sincronização com Claude Code utiliza a mesma conta quando suportada.

**Claude Code:**

```sh
claude plugin marketplace add DanielHABDias/Channel-Studio
claude plugin install channel-studio@channel-studio
```

Reinicie a sessão e confira `/channel-studio:setup`. Os agentes, hooks e ferramentas locais dependem do ambiente de execução e das permissões disponíveis.

### Atualizar uma instalação anterior

O repositório foi renomeado de DiazVerso-Plugin para Channel-Studio. O identificador do marketplace e do plugin permanece `channel-studio`. Se a instalação anterior estiver funcionando, confira a versão; se precisar atualizar a origem, remova apenas o catálogo antigo após confirmar que não serve outros plugins, e adicione o novo endereço no mesmo escopo.

Nos clones locais existentes, atualize o remote:

```sh
git remote set-url origin https://github.com/DanielHABDias/Channel-Studio.git
```

O histórico da migração está documentado em [docs/auditoria.md](docs/auditoria.md).

## Produção

- **Vídeo longo:** `/channel-studio:video-longo`
- **Packaging:** `/channel-studio:packaging`
- **Shorts:** `/channel-studio:shorts`
- **Posts:** `/channel-studio:posts`
- **Referências:** `/channel-studio:analise-de-referencias`
- **Desempenho:** `/channel-studio:analise-de-desempenho`
- **Conformidade e recursos:** `/channel-studio:conformidade-youtube` (sob demanda)
- **Retomada:** `/channel-studio:retomar`

O [orquestrador](plugins/channel-studio/ROTEAMENTO.md) reconhece pedidos naturais, resolve canal, modo e ferramenta uma vez e delega com briefing por papel, sem ler skills de especialidade. Se o modo não vier explícito, pergunta uma vez se a produção será automática ou com revisão. O modo normal exige aprovações de tema, embalagem, roteiro, prancha de quadros reais e vídeo final; o modo automático explicitamente solicitado delega essas decisões à IA sem dispensar revisões internas. Voz, direitos e outros bloqueios indispensáveis são tratados conforme o contexto. Com Content Lab, o automático pergunta uma vez por lote sobre desligamento da máquina ao término da fila. As regras específicas de cada canal ficam no respectivo contexto, sem duplicar agents ou skills. O auditor de conformidade atua sob demanda, sem acrescentar uma etapa obrigatória ao fluxo.

A [skill packaging](plugins/channel-studio/skills/packaging/SKILL.md) conecta seleção de pauta, ângulo, título e thumbnail, roteiro e revisão pelo contrato de promessa e entrega.

Consulte o [guia do plugin](plugins/channel-studio/README.md) para adicionar um canal e ver a lista de agentes e skills.

## Processamento e reuso

O editor lê a direção do projeto antes de escolher entre [motion design](plugins/channel-studio/skills/motion-design/SKILL.md), animação narrativa e montagem convencional. O repertório de motion é modular (coreografia, transições, tipografia, composição e construção espacial). O editor constrói composições em JavaScript/TypeScript com técnicas de Remotion, HyperFrames e Three.js conforme a entrega. A [skill de animação Roblox-like](plugins/channel-studio/skills/animacao-roblox/SKILL.md) orienta personagem original em blocos, rig, atuação, contatos, câmera e prévia 3D, sem obrigar Roblox Studio. As técnicas gerais 2D e 3D continuam disponíveis. Prefira componentes reutilizáveis; adapte 16:9 e 9:16 quando os dois formatos fizerem parte da encomenda. O [Content Lab](https://github.com/DanielHABDias/ContentLab) é uma opção de produção definida pelo contexto ou pelo usuário, com MCP e plugin próprios. Consulte o [fluxo integrado](plugins/channel-studio/skills/edicao-av/references/content-lab.md) para preparar roteiros, cenas livres e áudio com sincronia por palavras/frases, enviar vários projetos à fila serial e revisar conforme as aprovações do canal. Sem o Lab, o editor usa as ferramentas de composição escolhidas.

Lotes são opcionais por canal e etapa. Reserve renders, transcrição e extrações pesadas para janelas autorizadas; separe saídas por ID e revisão, limite concorrência e retome somente itens incompletos. Nenhum agendamento é instalado pelo plugin.

Para comparar fluxos, use o mesmo prompt, vídeo, ativos, modelo, cache, fps e resolução. Registre tokens, tempo humano, render local, revisões, legibilidade, ritmo, sincronia e aderência em avaliação cega. Uma amostra é indicativa.

Preserve licenças e créditos. Consulte o [levantamento de fontes de motion](docs/motion-design-fontes.md), o [levantamento de fontes editoriais](docs/packaging-fontes.md) e a [auditoria de dependências e migração](docs/auditoria.md) antes de incorporar novos recursos externos.

Para manutenção, a [pesquisa editorial e de animação 3D](docs/fontes-roteiro-narracao.md) documenta fontes conferidas, licenças e técnicas adaptadas para histórias e ensino. Não é leitura necessária para iniciar cada produção.

Na direção Roblox-like, a [pesquisa de animação audiovisual](docs/fontes-animacao-roblox.md) registra fontes, licenças, exemplos e critérios de anatomia/atuação incorporados. É referência de manutenção; não carregue a pesquisa completa para cada vídeo.
