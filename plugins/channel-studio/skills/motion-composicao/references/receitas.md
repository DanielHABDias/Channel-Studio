# Receitas de composição e câmera

## Sistema de planos
- Organize coordenadas de mundo distintas de tela. Projeção 2D: `q=C+z*(P-F)`; calcule F pelo alvo e posição desejada. Aumentar z sem compensar F move o foco. Defina escala e densidade visual por enquadramento, não pelo tamanho do viewport do browser.
- 2.5D: camadas em profundidades definidas, parallax calculado pela posição da câmera e distância relativa; próximos se deslocam mais, distantes menos. Ajuste escala, oclusão e sombra no mesmo referencial. Não empilhe papéis girando ao acaso.
- 3D: escolha distância focal/FOV pela relação de escala; dolly altera perspectiva e parallax, zoom altera FOV sem mover a câmera. Defina composição da caixa do sujeito projetada nas posições críticas da trajetória. LookAt ou quaternion interpolado para orientação; evite flips quando alvo e eixo up se alinham. Use near/far razoáveis e revise clipping em ingressos/close-ups.
- Para apresentar detalhe e contexto sem perder orientação, escolha um marco comum de geometria e siga a relação entre escalas. Câmera pode avançar por uma superfície e abrir outro mundo; oclua mudança somente mediante [passagem motivada](../../motion-transicoes/SKILL.md).

## Luz, cor e material
- Defina paleta pelos papéis que precisam se distinguir. Estabeleça claros/escuros e acento; teste contraste em escala reduzida e tons de cinza. Se houver sobreposição de mídia complexa e texto, reoriente o enquadramento, dê campo negativo ou iluminação/placa; evite depender de sombra excessiva. Gradientes devem preservar luz percebida (interpolação em espaço perceptual quando houver suporte), e grading deve ser consistente no renderer.
- Iluminação direcional posicionada para revelar plano ou relevo: luz principal define leitura, preenchimento controla densidade de sombra e rim separa áreas de valor similar. Intensifique o ponto de interesse, reduza concorrência do restante. Materiais devem reagir à luz de forma coerente (difuso para papel, especular controlado para metal/vidro, contorno cel quando linguagem pede) e fundo não deve refletir brilho que apaga prova.
- Rack focus: em 3D use plano focal/distância do alvo; em 2.5D aplique blur/contraste menores fora da faixa foco, anime troca com ação de atenção. A camada em foco deve voltar a nitidez integral antes da leitura. Evite blur em texto pequeno e dados durante o repouso.
- Imagens/cutouts: obtenha recorte/bounding box real, não o tamanho da transparência. Escolha contain quando peça indivisível, cover apenas se o assunto permanecer em quadro. Para profundidade, alinhe imagens em superfícies/layers e faça sombra coerente; recuo pode mostrar que uma imagem pertence a outra superfície. Grão/halftone e textura modulam fundo/superfície, preservam contorno e legibilidade e não substituem assunto real.
- Foco por anotação: líder/linha liga posição projetada do detalhe ao rótulo, reparta espaço para não cruzar texto. Use superfície contrastante e região estável. Display numérico fica legível em tamanho final durante a confirmação; use lupa ou recorte por câmera se necessário.

## Escolha de superfície e repertório gráfico
Não transforme repertório em estilos fixos. Misture meios quando a matéria comunica, preservando gramática e foco.
- Papel/colagem: use recortes com origem identificável, contornos físicos, sombra de contato em vez de sombras retangulares, textura ancorada no mundo; câmera pode navegar os recortes e fazer um deles virar a próxima região. Sobreponha mídia real apenas com direitos e resolução.
- Halftone: grade/densidade de pontos derivada de luminância do conteúdo/região, ângulo coerente, anti-aliasing em escala final. Quando necessário use campos de densidade diferentes por camada para textura e sombreamento, sem cobrir informação. Cel shading: quantize iluminação pela direção da luz, controle rim e sombra de contato, preserve silhueta.
- Traço/sketch: textura material/projeção importa; mantenha variações determinísticas por ponto e seed. Use linhas de construção/referência que aparecem para explicar e podem sair quando a forma fica pronta. Não simule toda a cena tremendo só para parecer artesanal.
- Vidro/superfície luminosa: deixe a refração/transparência revelar profundidade, contraste suficiente atrás de texto. Luz percorre a superfície no gesto indicado; bloom apenas em emissão/realce e sem borrar bordas importantes.
- Render técnico: defina color space/transfer de entrada e saída com o renderer, confirme tags no MP4 e compare preview/render se a aparência mudar. Dither/grão discreto pode reduzir banding quando necessário. Não use filtros de redução de qualidade para encurtar o render.

## Teste de composição
Antes de renderizar o trecho completo, capture estados de maior ocupação, foco novo, proximidade máxima e emenda. Compare luminância, silhueta, posição e legibilidade em aspecto solicitado. Assista à câmera no tempo: se parecer que move a tela toda sem revelar relação, redesenhe o conceito espacial.
