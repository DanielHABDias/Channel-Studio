# Channel Studio

Plugin modular para Claude voltado à produção de conteúdo audiovisual em canais independentes. Reúne agentes e skills especializados em pesquisa, roteiro, narração, motion design, animação, edição, revisão, publicação e análise de desempenho.

O [Channel Studio Plugin](plugins/channel-studio/README.md) contém 23 agentes e 40 skills na versão 3.6.10. As capacidades são reutilizáveis entre canais; cada canal fornece seu próprio contexto, identidade, idioma e referências.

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
- **Shorts:** `/channel-studio:shorts`
- **Posts:** `/channel-studio:posts`
- **Referências:** `/channel-studio:analise-de-referencias`
- **Desempenho:** `/channel-studio:analise-de-desempenho`
- **Conformidade e recursos:** `/channel-studio:conformidade-youtube` (sob demanda)
- **Retomada:** `/channel-studio:retomar`

O orquestrador seleciona o canal e os especialistas pertinentes. As pausas de aprovação distinguem decisões criativas das etapas automáticas: tema, embalagem, roteiro, gravação humana quando aplicável e vídeo final. As regras específicas de cada canal ficam no respectivo contexto, sem duplicar agents ou skills. O auditor de conformidade atua sob demanda, sem acrescentar uma etapa obrigatória ao fluxo.

Consulte o [guia do plugin](plugins/channel-studio/README.md) para adicionar um canal e ver a lista de agentes e skills.

## Processamento e reuso

O editor constrói composições em JavaScript/TypeScript com técnicas de Remotion, HyperFrames e Three.js conforme a entrega. A [skill anime](plugins/channel-studio/skills/animacao-anime/SKILL.md) descreve animação por cels em código e cenários 2D/2.5D, independente da [skill PS2](plugins/channel-studio/skills/retro-ps2/SKILL.md). Prefira componentes reutilizáveis e composições responsivas em 16:9 e 9:16. Ferramentas locais de processamento, como o [Content Lab](https://github.com/DanielHABDias/ContentLab), podem ser usadas quando disponíveis, sem tornar o plugin dependente delas.

Lotes são opcionais por canal e etapa. Reserve renders, transcrição e extrações pesadas para janelas autorizadas; separe saídas por ID e revisão, limite concorrência e retome somente itens incompletos. Nenhum agendamento é instalado pelo plugin.

Para comparar fluxos, use o mesmo prompt, vídeo, ativos, modelo, cache, fps e resolução. Registre tokens, tempo humano, render local, revisões, legibilidade, ritmo, sincronia e aderência em avaliação cega. Uma amostra é indicativa.

Preserve licenças e créditos. Consulte a [auditoria de dependências e migração](docs/auditoria.md) antes de incorporar novos recursos externos.
