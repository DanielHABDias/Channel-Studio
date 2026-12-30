# Levantamento editorial: packaging, pauta, título, capa e roteiro

## Escopo e método

As dez fontes foram selecionadas pela pertinência ao trabalho editorial, e não só pela popularidade. A árvore de cada repositório foi inventariada, fixando o commit abaixo. Foram selecionadas as skills diretamente pertinentes e referências textuais em seus diretórios, exemplos escritos, guias, licenças e alguns arquivos de dados/configuração necessários para interpretar as abordagens. Catálogos gerais tiveram seleção por finalidade; não se extraiu o catálogo de competências alheias a vídeo, narrativa, texto e audiência.

**Cobertura verificada:** 581 arquivos de texto, 519 blobs únicos, 62 duplicados exatos; 514 documentos de skill/referência (excluídos licenças e arquivos auxiliares), 175 entradas SKILL.md e 133 blobs únicos desse tipo. São 3.837.176 caracteres lidos e classificados programaticamente, incluindo duplicados. Integridade de cada conteúdo conferida com o SHA-1 do blob Git: nenhum item selecionado faltante ou divergente. A [planilha de inventário](packaging-inventario.tsv) contém caminho, commit, tipo, hash, tamanho, incidência lexical dos temas e origem de duplicata. Incidência lexical é índice de leitura, não evidência de qualidade, eficácia ou volume de aprendizado. A síntese técnica foi baseada em leitura semântica detalhada dos materiais diretamente aplicáveis, incluindo referências e padrões específicos; não se alega leitura crítica linha a linha de toda a coleção de exemplos, configurações e variantes.

Nenhum script de terceiros foi instalado ou executado; nenhuma imagem, gravação ou mídia foi importada. Todos os projetos têm arquivo LICENSE MIT no commit auditado. Licença de código não garante direitos sobre referências, obras, exemplos, conteúdo de criadores ou ferramentas externas. Foram reaproveitados princípios e técnicas, em orientação autoral, sem copiar arquivos, textos ou regras proprietárias; material de terceiros exigiria verificação e retenção de seus avisos específicos. Nenhum serviço externo, chave, MCP ou provedor é necessário para a nova skill.

## Matriz de cobertura

| Repositório / revisão | Skills selecionadas / total na árvore | Arquivos selecionados | Duplicatas | Licença |
| --- | ---: | ---: | ---: | --- |
| [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill/tree/a2feb2104981a375ffd4f87ee04f4f5344ac43c6) / `a2feb2104981` | 11 / 11 | 15 | 0 | MIT |
| [TubeLabHQ/youtube-research-skills](https://github.com/TubeLabHQ/youtube-research-skills/tree/2fef9082d4371b66fa580da33869351f637a8e1d) / `2fef9082d437` | 14 / 19 | 38 | 0 | MIT |
| [blader/humanizer](https://github.com/blader/humanizer/tree/897c4c2d4ba6af94e842382c0a1df9fea419e121) / `897c4c2d4ba6` | 2 / 2 | 4 | 1 | MIT |
| [blotato/contentskills](https://github.com/blotato/contentskills/tree/5ef364b07825e7f75f6c67888190677d9149180a) / `5ef364b07825` | 13 / 24 | 35 | 0 | MIT |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) / `47035bbd89c1` | 14 / 53 | 78 | 0 | MIT |
| [ericosiu/ai-marketing-skills](https://github.com/ericosiu/ai-marketing-skills/tree/962484b6efbc06c558c60eca53525778ed4a61a7) / `962484b6efbc` | 17 / 58 | 115 | 3 | MIT |
| [hassancs91/claude-youtube-editor](https://github.com/hassancs91/claude-youtube-editor/tree/d490d718a1204114d562919229c772cc787c2fca) / `d490d718a120` | 4 / 9 | 12 | 0 | MIT |
| [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills/tree/db6999368d1aa025b2eda4ffa1cf0ddc28be58fc) / `db6999368d1a` | 80 / 4265 | 106 | 52 | MIT |
| [pedronauck/skills](https://github.com/pedronauck/skills/tree/06478bc1c7648ac01623c728705047a73f412d0e) / `06478bc1c764` | 13 / 92 | 95 | 6 | MIT |
| [vyralcontent/content-skills](https://github.com/vyralcontent/content-skills/tree/349e495d97029a3e6303a7510e3f39c73f36d8fe) / `349e495d9702` | 7 / 7 | 83 | 0 | MIT |


O total na árvore conta caminhos, inclusive cópias em plugins, traduções e empacotamentos; não equivale à quantidade de especialidades distintas. As 80 entradas selecionadas do catálogo pm-claude-skills incluem 40 blobs de skill únicos; foram percorridos os grupos de creator e vídeo, hooks, roteirização, revisão editorial, escrita natural e localização pertinentes, não as milhares de entradas profissionais desconectadas. Dos demais catálogos, ficaram de fora prospecção comercial, infraestrutura, automação de postagem, finanças, ferramentas de vendas e agentes de execução não pertinentes.

## Síntese por fonte e destino canônico

| Fonte | Técnica efetivamente examinada | Incorporação |
| --- | --- | --- |
| blader/humanizer | Proteção de fatos, voz individual, registro, revisão de padrões de prosa apenas quando atrapalham; preservar citações e certeza | roteiro e retenção; checagem comparativa, não detector de IA |
| coreyhaines31/marketingskills | Pesquisa de linguagem e intenção, posicionamento e estratégia, copy e edição, modelos de decisão, hipóteses A/B, análise de concorrentes; interesse ligado a resultado, evidência e clareza | temas e ângulos; título-capa; revisão e evidência; sem transformar narrativa em publicidade |
| Jakeschincariol/youtube-agent-skill | Par integrado, truncamento e repetição, repertório de hooks, confirmação precoce, beats com imagem, payoff, diagnóstico de quedas, razão de outlier frente à mediana | as quatro referências; não adotar teto fixo, pontuação de linter ou limiar de retenção como dogma |
| ericosiu/ai-marketing-skills | Rubrica de embalagem, legibilidade e foco, prova por demonstração, diferentes perguntas por variante, inventário de afirmações e qualidade/revisão de conteúdo | título-capa, temas e ângulos, revisão; sem depender de plano fixo, painéis de score, serviços ou automação |
| TubeLabHQ/youtube-research-skills | Busca por padrões recorrentes de outliers, comparação de formatos, investigação de comentários, adjacência de público, análise de capa e roteiro, abstração de ângulo familiar/novo e validação de hipótese | temas e ângulos e título-capa; métricas só com acesso autorizado e cálculo comparável, sem MCP TubeLab |
| mohitagw15856/pm-claude-skills | Hook por objetivo, estrutura de script longo/curto, combinações de metadados, promessa verificável, criação de capa, leitura por público, corte editorial, adaptação de linguagem, comparação e handoff por tipo | promessa, roteiro/retenção, revisão; sem scripts, serviços pagos ou fórmulas impositivas |
| blotato/contentskills | Brief de voz, ângulo/opinião, escrita/revisão de draft, hooks, coaching, extração de tese e pontos, análise de padrões e retenção em referência | roteiro e retenção; temas; revisão, não engine de vídeo/publicação |
| pedronauck/skills | yt-master e guias temáticos de ideia, título, capa, roteiro, CTR, publicação; redação concisa e pesquisa; diagnóstico dependente de formato, janela e evidência | quatro referências; orientações compatíveis com português, sem copiar scripts auxiliares |
| vyralcontent/content-skills | Ideação de curto, gancho verbal/visual/textual, especificidade, escalada e payoff, valor local, CTA e adequação ao formato | roteiro e retenção; estratégia de temas; sem importar promessas de viralidade, percentuais ou tempos fixos |
| hassancs91/claude-youtube-editor | Calibração com histórico do canal, conceito de capa, hipóteses de título-capa, contraste e tratamento de foco, thumbnail para diferentes ângulos, conferência de roteiro/takes | título-capa, revisão e evidência; sem dependência Nano Banana, paleta obrigatória ou pipeline externo |

Os documentos de projeto não impõem uma estética genérica: a identidade, regras de A/B, ferramenta e geradores existentes de cada canal prevalecem. A referência visual/editorial fornecida pelo responsável originou o princípio de relação inesperada sustentada por explicação e prova. Exemplos concretos da referência ou do responsável não foram transcritos nem convertidos em templates.

## Limites e validação

As fontes descrevem heurísticas editoriais, não evidência experimental de que uma técnica cause visualizações ou retenção. Descartaram-se afirmações universais sobre algoritmos, números de palavras/segundos, contagens rígidas, supremacia de métricas sem contexto, previsões de CTR, prompts de instalação, pontuações opacas e obrigações de plataforma não verificadas. Qualidade editorial não é sinônimo de manipulação, nem detecção de texto sintético. As skills conservam o roteiro e sua prova acima do artifício de clique.

Entrada: [packaging](../plugins/channel-studio/skills/packaging/SKILL.md), com quatro referências de consulta seletiva. Os especialistas existentes compartilham contrato e readaptam suas entradas. O fluxo de vídeo preserva as aprovações já definidas; nenhuma publicação ou produção foi realizada. A validação semântica/visual em vídeo real e desempenho após publicação dependem de teste futuro; o validador estrutural não demonstra melhoria de CTR ou retenção.
