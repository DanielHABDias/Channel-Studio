# Receitas de tipografia cinética

## Split e máscara
- Carregue fontes e estilo finais antes de medir caixas, baseline e line breaks. Segmente com Intl.Segmenter (locale e granularity de grafema) e preserve tokens inteiros em idiomas complexos. Para escrita conectada ou kerning crítico, renderize a linha inteira e use máscara/reveal na geometria original; não dividir cada codepoint.
- Separe layout (caixa final) do movimento (camada transformada dentro da máscara). Retenha altura para acentos, descendentes e sombra. Anime deslocamento da linha de base, opacidade apenas se for parte da intenção, recorte que aumenta conforme progresso. Fixe os offsets das linhas/tokens; o texto não rearranja a cada revelação.
- Movimento rápido: use uma entrada que desacelera, frase chega a foco e fica estável para leitura. Cascata baseada na ordem de leitura com span total limitado (coreografia); peso de fonte variável somente quando a família oferece eixo, intervalo e métricas compatíveis. Reavalie caixa após mudança de largura.

## Texto como objeto
- Contorno SVG: path autóctone da fonte autorizada ou contorno geométrico, medir comprimento; traçar stroke ao revelar e preencher sem piscar. Para texto sobre curva use path estável, comprimento/distância de início e orientação tangente; ajuste espaçamento após curva, não rotacione glifos ao acaso.
- Profundidade pode ser criada por camadas extrudadas alinhadas a um mesmo contorno ou por geometria 3D da fonte. Evite empilhar sombras sólidas que borram a face; se for 2.5D, o verso/faces mantêm coerência com luz e direção da câmera. Ajuste perspectiva para manter leitura.
- Texto decomposto: use IDs por grafema/linha, pontos de origem e destinos estáveis. Peças entram, convergem ou se tornam parte de outra representação. Em transformação para contorno incompatível, use máscara e correspondência visual, não morph de pontos aleatórios.
- Efeito de substituição/decriptação só quando semântico: glyph alternativo por semente derivada de índice e intervalo temporal absoluto; o caractere verdadeiro aparece na hora prevista, não depender de chamadas Math.random a cada render. Estabeleça caixa fixada evitando que unicode largo faça saltar a composição.

## Dados e sincronia
- Valor contínuo `v=v0+(v1-v0)*ease(u)`; formate com Intl.NumberFormat local. Use tabular-nums/caixa estável e arredondamento consistente. Preserve unidade, sinal e limites; evite números intermediários falsamente comparados como dados medidos. Para valores discretos escolha estado por limiar real ou sequência, sem interpolar categorias. Gráfico acompanha o valor no mesmo progresso.
- Keyword highlights: intervalo por palavra, envelope sobe durante acento e volta à base para não deixar tudo destacado. Se houver locução em versão diferente, recalcule pelas novas âncoras, não conserve timecode antigo. Para texto sem fala estime tempo de leitura pela extensão e densidade, revise em movimento com a pessoa/leitor real.
- Controle de cursor: posição decorre do texto revelado e fonte medida; piscar por tempo absoluto somente em repouso. Mostre terminal/estado de interface se for parte da prova, não como efeito decorativo de typing em todos os títulos.
