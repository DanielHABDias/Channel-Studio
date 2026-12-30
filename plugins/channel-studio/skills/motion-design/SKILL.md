---
name: motion-design
description: "Dirigir motion graphics explicativo/editorial com continuidade entre beats, composição, ritmo e movimento autoral. Abre as técnicas específicas conforme o plano."
---

# Direção de motion design

Leia o [escopo](../../ESCOPO.md) e o contexto do projeto antes de decidir sua linguagem visual. Motion design explica, demonstra e articula ideias por transformação gráfica. Não é sinônimo de atuação animada de personagens nem de motor de render. A identidade do canal governa o resultado, sem paleta, preset, duração, fonte ou renderer obrigatório.

## Do argumento ao movimento
1. **Conceito visual:** defina a proposição e o que a imagem fará entender. Escolha uma lógica visual que possa evoluir: mudança de estado, percurso espacial, transformação material, causa, escala ou sistema que se revela. Prefira ativos concretos do tema, quando adequados e autorizados, a cartões genéricos. Não substitua prova por decoração.
2. **Gramática:** derive paleta/contraste, tipografia, superfícies, luz, profundidade e intensidade do projeto. Dê hierarquia à figura principal, apoios e fundo. Referências servem para aprender mecanismo e ritmo, não para reproduzir um estilo inteiro ou material protegido.
3. **Mapa de beats:** para cada mudança semântica registre intervalo ou âncoras de fala, informação, estado inicial, ação, foco, elemento que fica imóvel, estado final e ligação da saída à chegada. Não transforme cada frase numa tela. Consulte [planejamento e aceite](references/plano-e-criterios.md) para o mapa e o teste de toda a sequência. Encadeie ações e reserve repouso suficiente para leitura. Varie as durações pela narrativa, sem grade uniforme de cenas.
4. **Continuidade:** trate os beats como regiões/estados de um universo gráfico que evolui, mesmo quando implementados em arquivos separados. Construa cada emenda com motivação: elemento persiste ou se transforma; câmera segue uma âncora, aproxima-se e revela o próximo espaço; geometria abre o próximo plano; gesto causa mudança; evidência muda de contexto. O espectador pode atravessar mundos muito distintos sem perceber o corte quando a projeção e a velocidade se encadeiam. Evite slides que se substituem por fades, zooms cosméticos ou efeitos repetidos. Na direção contínua não use cortes aparentes, passagem lateral genérica ou whoosh para separar telas; a troca pode ser um corte técnico invisível por correspondência/oclusão. Corte direto visível só se a direção do projeto determinar outra linguagem.
5. **Tempo:** mova primeiro o que comunica. Sobreponha chegada e saída quando a leitura permitir; sincronize a confirmação da ação com a fala. Música e SFX reforçam o acento, não exigem corte por pulso. Acelere quando o conceito está claro, desacelere para evidência difícil. As cenas precisam evoluir enquanto a narração avança; não substitua ação por wobble, flutuação ou brilho repetitivo para preencher tempo. Alterne revelações graduais de informação, câmera com destino, comportamento demonstrável e ações que modificam o plano. Repouso tem função de leitura, preparo ou confirmação.
6. **Produção:** construa mundo e objetos com IDs estáveis e parâmetros. Use tempo absoluto para composição reprodutível. Antes do vídeo inteiro, produza a [amostra de 15 a 20 s](../edicao-av/SKILL.md#antes-do-vídeo-inteiro) do trecho crítico, assista em velocidade real com a mesma linguagem, ativos/projeção e âncoras, e obtenha a aprovação; veja também sem áudio. Confirme se a ação anterior produz a seguinte e o foco chega legível. Prévia barata pode reduzir resolução, não mudar o timing; corrija o mecanismo antes do render longo. Se ainda faltar WAV, use o tempo disponível e revalide na fala medida, sem falsear conclusão. Use [edição AV](../edicao-av/SKILL.md) para composição, fila e entrega, [design de som](../design-de-som/SKILL.md) para mix e [revisão audiovisual](../revisao-audiovisual/SKILL.md) para aprovação técnica.

## Técnicas: leitura antes do código
Obrigatórias em todo motion design, por inteiro e com suas receitas: composição, coreografia, transições e tipografia. Espacial e diagramas entram quando o plano tiver o que a tabela descreve.

| Necessidade | Leia |
| --- | --- |
| Entradas, saídas, sobreposição, easing, ritmo, física gráfica, acentos sonoros | [motion-coreografia](../motion-coreografia/SKILL.md) |
| Objeto-âncora, morph, match cut, câmera atravessando, máscara e continuidade espacial | [motion-transicoes](../motion-transicoes/SKILL.md) |
| Tipografia cinética, revelação de palavras, números, trilhas de texto | [motion-tipografia](../motion-tipografia/SKILL.md) |
| Leitura, cor, luz focal, enquadramento, câmera 2D/2.5D/3D | [motion-composicao](../motion-composicao/SKILL.md) |
| Traços, preenchimento, desenho técnico, plantas, visão explodida, desmontagem e construção | [motion-espacial](../motion-espacial/SKILL.md) |
| Relação, estado, fluxo de software ou dados verificáveis | [diagramas-animados](../diagramas-animados/SKILL.md) |

Combine as técnicas conforme o plano. Se a direção for narrativa de personagem, escolha 2D ou 3D conforme contexto; para estética Roblox-like siga a técnica de animação pertinente. Remotion, HyperFrames, Three.js ou outro recurso são decisões de implementação; não mude o Content Lab nem restrinja o código autoral.

## Aceite
Inspecione primeiro/meio/fim e cada fronteira, além do movimento em velocidade real. O espectador deve saber para onde olhar, entender o que mudou, ver a prova no tempo certo e perceber que a chegada decorre da saída na direção contínua. Nenhuma fronteira da direção contínua pode parecer troca de slide, mesmo se o trecho tiver bom efeito decorativo. Revise busca de tempos fora de ordem e leitura no aspecto de entrega. Aprovação de frames isolados ou render sem erro não comprova qualidade criativa.
