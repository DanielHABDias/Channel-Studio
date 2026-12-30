# Fontes de pesquisa de motion design

Levantamento técnico para o repertório canônico do Channel Studio. A lista abaixo é **auditoria**, não carregamento obrigatório na produção; as skills locais são a orientação operacional.

## Método e cobertura

Foram obtidas árvores Git recursivas fixadas a revisões, com clone filtrado e seleção de documentação textual (skills, referências, guias, estilos, exemplos documentais e manuais). Não houve execução de scripts upstream, obtenção de trilhas, mídias de demonstração ou instalação de dependências. Cada arquivo foi aberto e seu conteúdo integral lido por varredura textual e validado contra o SHA de blob. Duplicatas binárias foram identificadas inclusive entre repositórios; variantes não idênticas continuaram na amostra. A classificação por tema (ocorrências em todo o corpo, não só título) orientou a leitura técnica aprofundada de arquivos diretamente aplicáveis; categorias lexicais são índices de busca, não comprovação de revisão humana linha a linha. A matriz de transferência é decisão editorial, escrita em português e independente de engines.

O [inventário auditável](motion-design-inventario.tsv) guarda uma linha por documento (caminho, revisão, SHA, tipo, tamanho, ocorrências temáticas e duplicata). Nenhum conteúdo upstream foi embutido. O hub iArt declara 19 packs, todos percorridos além dos oito repositórios principais; não contar o hub e seus espelhos como novas técnicas. HyperFrames vendorizado no OpenMontage também tem versões distintas, distinguidas por hash.

**Cobertura:** 2734 documentos selecionados e verificados; 2243 blobs únicos; 491 repetições exatas; 260 SKILL.md (200 conteúdos únicos), 233 STYLE.md e 100 DEMO.md, incluindo modelos de autoria. Nenhum ausente ou SHA divergente. Não inclui arquivos binários, código-fonte completo dos motores, música ou filmes. Excertos textuais e links não são prova de qualidade renderizada.

| Repositório | Revisão | Docs | Únicos locais | SKILL | STYLE | DEMO | Licença declarada |
|---|---|---:|---:|---:|---:|---:|---|
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage/tree/cdf36a075870201b164c1d865c00dbf7243c9ac0) | `cdf36a075` | 1085 | 741 | 141 | 0 | 0 | AGPL-3.0; dependências têm termos próprios |
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion/tree/2383b228dca8497b6d046f7c215ceeb969b79c8a) | `2383b228d` | 16 | 16 | 1 | 0 | 0 | MIT |
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video/tree/be559f988bb6f46134d199ba865d2df65f42a708) | `be559f988` | 156 | 156 | 1 | 133 | 0 | MIT |
| [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423) | `3ee2f065b` | 35 | 35 | 17 | 0 | 0 | MIT |
| [feitangyuan/onetake](https://github.com/feitangyuan/onetake/tree/10ca725efa17697e31fd48394df0921b18509d97) | `10ca725ef` | 25 | 25 | 1 | 0 | 0 | PolyForm Noncommercial 1.0.0 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/9dd7dfd7f4d0064192bbf8950b463722376b0615) | `9dd7dfd7f` | 882 | 871 | 30 | 0 | 0 | Apache-2.0 |
| [iart-ai/ad-video-skills](https://github.com/iart-ai/ad-video-skills/tree/b4375b43d573c0a93257bcfbcdd907ce7d83be1d) | `b4375b43d` | 14 | 12 | 3 | 0 | 0 | MIT |
| [iart-ai/b-roll-skills](https://github.com/iart-ai/b-roll-skills/tree/bcd56742a8a99edaa699a6f7bc5a45922a8ec567) | `bcd56742a` | 6 | 6 | 1 | 0 | 0 | MIT |
| [iart-ai/data-animation-skills](https://github.com/iart-ai/data-animation-skills/tree/49b0d47ab08621292daaf61ef4074f8532b5535f) | `49b0d47ab` | 14 | 12 | 3 | 0 | 0 | MIT |
| [iart-ai/ecommerce-video-skills](https://github.com/iart-ai/ecommerce-video-skills/tree/18bdc66e5bceb440dfeb48a933de5bce1bb33312) | `18bdc66e5` | 16 | 14 | 3 | 0 | 0 | MIT |
| [iart-ai/explainer-video-skills](https://github.com/iart-ai/explainer-video-skills/tree/9daaea4699611882d85b250ac75a9ae28ffc399e) | `9daaea469` | 22 | 18 | 6 | 0 | 0 | MIT |
| [iart-ai/freelance-motion-skills](https://github.com/iart-ai/freelance-motion-skills/tree/fbee875e94fd2c8cbc499b7d259a1d228220516a) | `fbee875e9` | 29 | 25 | 5 | 0 | 0 | MIT |
| [iart-ai/generative-illustration-skills](https://github.com/iart-ai/generative-illustration-skills/tree/0663e9c405ebb3d9f06bdfbe212ab977a096ddd5) | `0663e9c40` | 6 | 6 | 1 | 0 | 0 | MIT |
| [iart-ai/javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/tree/096fc18e7db291ea4e00f124df5da370113156b6) | `096fc18e7` | 13 | 13 | 2 | 0 | 0 | MIT |
| [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills/tree/d87bc83a5f143e6277738d6745b238aae408751d) | `d87bc83a5` | 6 | 6 | 1 | 0 | 0 | MIT |
| [iart-ai/lower-thirds-skills](https://github.com/iart-ai/lower-thirds-skills/tree/58d3623da95a2c97a4890a2d3f6d9d67e040b3d7) | `58d3623da` | 8 | 8 | 1 | 0 | 0 | MIT |
| [iart-ai/manim-skills](https://github.com/iart-ai/manim-skills/tree/94205f2533c999da05ea5061ca1eb14ad7e89179) | `94205f253` | 8 | 8 | 1 | 0 | 0 | MIT |
| [iart-ai/map-animation-skills](https://github.com/iart-ai/map-animation-skills/tree/b612231d0c3b084dca47cc244c6802728d68d4c1) | `b612231d0` | 7 | 7 | 1 | 0 | 0 | MIT |
| [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills/tree/1af52293e16d104cf95e2f56f8b13b73a1e5d476) | `1af52293e` | 37 | 29 | 9 | 0 | 0 | MIT |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills/tree/eaa73411fc299ef205c89ada88f0d74f018378d1) | `eaa73411f` | 45 | 33 | 10 | 0 | 0 | MIT |
| [iart-ai/talking-head-skills](https://github.com/iart-ai/talking-head-skills/tree/eac1f6b01467f6f95d8ab7602310ba0ff67ed91b) | `eac1f6b01` | 5 | 5 | 1 | 0 | 0 | MIT |
| [iart-ai/text-message-video-skills](https://github.com/iart-ai/text-message-video-skills/tree/f19d6d8d0ed470e5e8a32764389f0784563fa319) | `f19d6d8d0` | 7 | 7 | 1 | 0 | 0 | MIT |
| [iart-ai/tiktok-video-skills](https://github.com/iart-ai/tiktok-video-skills/tree/51e1a78c4b9dd268fd2415e83a6db6d1892807e5) | `51e1a78c4` | 16 | 16 | 4 | 0 | 0 | MIT |
| [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills/tree/4aeef54b92e68befcc13c78474921daffb879e81) | `4aeef54b9` | 32 | 24 | 9 | 0 | 0 | MIT |
| [iart-ai/webgl-animation-skills](https://github.com/iart-ai/webgl-animation-skills/tree/e4430a8537dbc7427941ba717a6af4b5e9ca8d32) | `e4430a853` | 13 | 11 | 3 | 0 | 0 | MIT |
| [iart-ai/youtube-video-skills](https://github.com/iart-ai/youtube-video-skills/tree/56115b5b31972e8cd63d9682ec90d7e06d991b86) | `56115b5b3` | 9 | 8 | 2 | 0 | 0 | MIT |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar/tree/439b98af08b04400f8fd8a8dd19cd773c0c96532) | `439b98af0` | 222 | 222 | 2 | 100 | 100 | docs CC BY-NC 4.0 + permissão delimitada; código MIT |

## Temas encontrados na leitura integral por varredura

Documentos únicos com ocorrência de um ou mais termos do domínio, não frequência de técnicas nem indicação de aplicabilidade automática.

| Tema | Arquivos únicos com ocorrência |
|---|---:|
| composicao | 1794 |
| tipografia | 1445 |
| coreografia | 1338 |
| continuidade | 1223 |
| infra | 1154 |
| revisao | 1076 |
| espacial | 726 |
| audio | 668 |
| direcao | 386 |
| animacao_narrativa | 167 |

## Matriz de transferência técnica

Os pontos abaixo foram sintetizados e implementados com instruções autorais. Nenhum guia ou demo foi copiado integralmente. Referências de estilo são meios de descobrir técnicas, não modelos para imitar trabalhos de terceiros.

| Fonte concreta inspecionada | Técnica selecionada | Destino |
|---|---|---|
| [Lemo — Director e Technique](https://github.com/lemomo-ai/lemo-opuscar/tree/439b98af08b04400f8fd8a8dd19cd773c0c96532), estilos assembly-line-diagram, flat-space-explainer, one-line, blueprint, teardown, precise-mechanism, swiss-motion, halftone-dossier, paper-popup, white-model | argumento visual, mundo coerente, câmera projetada, orientação por peça, traço e cor, matéria, teste de leitura e movimentos próprios de cada superfície | motion-design, composição, espacial, transições e revisão |
| [Doorless — explainer-video](https://github.com/doorlessai/explainer-video/tree/be559f988bb6f46134d199ba865d2df65f42a708), exploded-3d, machine-cutaway-3d, tool-stack-blueprint, system-arch-iso, kinetic-data-poster, data e formatos de narração | deslocamentos separados do estado operacional, pivôs e líderes projetados, volume de quadros, arquitetura/conexões, foco sobre ativos concretos e validação por aspecto | motion-espacial, composição, diagramas e revisão |
| [OneTake — SKILL e references](https://github.com/feitangyuan/onetake/tree/10ca725efa17697e31fd48394df0921b18509d97), rhythm, composition, motion-library, 3d, sound, reference-deconstruction | beats cujo efeito causa próximo, movimento/perspectiva ao invés de slides, âncora e velocidade, alteração de escala, ritmo e inspeção da emenda. Sem copiar exemplos, código ou números de regra | motion-design, transições e coreografia |
| [Bang Motion — anti-ppt, explainer, techniques, arquitetura](https://github.com/bangtutorial/bang-motion/tree/2383b228dca8497b6d046f7c215ceeb969b79c8a) | acumulação por significado, collage em universo editorial, figura com ação, câmera para outro espaço, contraste, strokes e números, elementos como evidência | motion-design, composição, tipografia, espacial |
| [iArt Motion Design](https://github.com/iart-ai/motion-design-skills/tree/1af52293e16d104cf95e2f56f8b13b73a1e5d476), animation-principles, motion-art-direction, shot-composition, color-motion, beat-sync-editing, motion-background | easing e massa, relações temporais, hierarquia, planos, luz/cor, ritmo por intenção e cuidado com color management | coreografia, composição e direção |
| [iArt Kinetic Typography](https://github.com/iart-ai/kinetic-typography-skills/tree/d87bc83a5f143e6277738d6745b238aae408751d), [Explainer pack](https://github.com/iart-ai/explainer-video-skills/tree/9daaea4699611882d85b250ac75a9ae28ffc399e), web, data, map, WebGL, illustration, JavaScript | segmentação tipográfica, máscara/weight/path, whiteboard por percurso, iso, hierarquia de dados, partículas e render seekable. Demais packs ajudam eventos de voz, mídia, legendas, proporção, QA e contexto de formatos | tipografia, espacial, coreografia, composição e revisão |
| [HyperFrames — motion-doctrine](https://github.com/heygen-com/hyperframes/blob/9dd7dfd7f4d0064192bbf8950b463722376b0615/.agents/skills/motion-doctrine/SKILL.md), [cut-the-curve](https://github.com/heygen-com/hyperframes/blob/9dd7dfd7f4d0064192bbf8950b463722376b0615/.agents/skills/cut-the-curve/SKILL.md), [seam-craft](https://github.com/heygen-com/hyperframes/blob/9dd7dfd7f4d0064192bbf8950b463722376b0615/.agents/skills/seam-craft/SKILL.md), registry e guides | continuidade de vetor e sinal de escala no corte, curvas aceleradas/desaceleradas, entrada no meio da ação, passagem à frente/recuo, cascata, fundo e visibilidade para evitar flash, ausência de idle wobble, teste em quadro/seek | direção, transições, coreografia, composição e revisão; matemática reimplementada |
| [OpenMontage — skills/INDEX.md](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/skills/INDEX.md), creative/animation-pipeline, hyperframes-animation/rules-index + blueprints-index, Three.js, GSAP, diagrams, pipeline review | repertório atômico de trajetória, contorno, foco, câmera 2.5D/3D, coordenação, visibilidade, dados, montagem e busca fora de ordem. Duplicações vendorizadas não viram nova regra | cinco técnicas, direção e edição/revisão |
| [Emil Kowalski — choreograph, animation-vocabulary, emil-design-eng, improve-animations, apple-design, learn-taste](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423) | ordem/overlap entre elementos, reação no instante certo, estados finais legíveis, eliminação de layout shift e avaliação de gesto/curva. UI interativa não é roteiro de vídeo | coreografia, tipografia, composição e revisão |

## Delimitação de incorporação e direitos

- A composição, fontes, cores, quantidade de planos, ferramentas e código continuam livres. Nenhum motor, template, instalador, chave, telemetria, provedor, perfil de personagem, preset, trilha ou mídia externa entrou no plugin. Direção visual não se confunde com biblioteca de render.
- Lemo-Opuscar: documentação CC BY-NC 4.0 com permissão adicional restrita a filmes e arquivos de projeto do filme. Não foi redistribuída documentação nem assets/código. OneTake: PolyForm Noncommercial 1.0.0; não se redistribui sua skill, scripts ou demos em produto comercial. OpenMontage: AGPL-3.0; não foi importado código/documentação, inclusive cópias vendorizadas. A transferência é de métodos abstratos e fórmulas comuns, com expressão e implementação próprias.
- Doorless, Bang, iArt e Emil (MIT) e HyperFrames (Apache-2.0): suas licenças estão nos repositórios vinculados. Não foram copiados componentes, textos substanciais ou assets. Havendo incorporação direta futura, preservar avisos, termos, atribuições e licença de cada dependência. Verificar REUSE/NOTICE e direitos de recursos de terceiros; licença de software não cobre automaticamente trilhas, fontes, personagens, fotos ou demos.
- Não se canonizou instrução de terceiros para instalar/atualizar ferramentas, enviar dados, gerar música baseada em obra existente, usar API paga, impor checkpoint externo ou copiar valores de marca/estilo. Skills de atuação narrativa, APIs, ferramentas, UI, marketing, negócios e implantação foram inventariadas; apenas aspectos úteis de movimento/composição foram transferidos. O fluxo de animação narrativa continua separado.
- A revisão técnica não substitui comparação estética em espectador real. A canonização fornece repertório, rotas, regras de avaliação e testes matemáticos. Não afirma aprovação de vídeo sem prova de render.
