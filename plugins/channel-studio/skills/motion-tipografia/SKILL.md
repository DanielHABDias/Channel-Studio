---
name: motion-tipografia
description: "Animar tipografia cinética integrada ao plano: máscara, split text, percurso, destaque, números, formas e sincronia legível com a fala."
---

# Tipografia cinética

Na [direção de motion](../motion-design/SKILL.md), escolha se o texto será foco, evidência, etiqueta/legenda ou parte material da imagem. Texto deve transmitir ideia e viver na composição, não preencher todas as pausas. Legendas de acessibilidade são independentes e obedecem ao projeto.

1. Resolva primeiro a tipografia estática: frase e quebra por sentido, fonte/carregamento local, tamanho real no aspecto de destino, contraste, espaço negativo, linha de base, tracking e margens da interface. Escolha peso/tamanho/cor por importância. Não comprima uma palavra de maneira ilegível, separe em blocos.
2. Escolha granularidade exclusivamente pela intenção. Linha/frase para afirmação que se lê junta; palavra para acento/causa; letras/grafemas para formação óptica, decriptação ou morph de texto como matéria. Preserve a largura do conjunto e kerning; dividir glifos em spans não deve mudar layout, diacríticos, ligaduras ou pontuação. Use máscara por linha para deslocar sem cortar ascendentes/descendentes.
3. Combine família de movimentos por significado:
   - revelar de trás de uma máscara, desenhar contorno e preencher, aparecer por escala/posição/eixo de profundidade, mover-se por caminho ou entrar acompanhando objeto;
   - aparecer/transformar palavra num estado que pertence à imagem; fazer letras se repartirem ou agregarem numa forma, respeitando [morph e ligação](../motion-transicoes/SKILL.md);
   - destaque localizado por tamanho/peso, sublinhado, marcador que se desenha, recorte, contraste ou luz focal. Não mova a frase inteira quando só um termo muda;
   - contagem animada, ticker, troca de valor, barra, unidade, origem e legenda. Formate número real, largura estável e precisão correta; segure o valor final para leitura.
4. Use alinhamento real de voz para acentos. Calcule tempos de entrada e leitura (pode preparar antes da palavra, bater no acento e descansar). Não sobreponha SFX em fala crítica nem antecipe conclusão que o roteiro ainda não comunicou. Use diferentes durações por complexidade, evite revelar tudo letra a letra sem motivo.
5. Texto pode atuar como superfície, coordenada ou âncora que leva ao próximo plano. Ao mudar enquadramento, recompute layout/âncora e preserve hierarquia. Movimentos rápidos precisam de chegada nítida; blur depende de velocidade, não é estilo permanente do texto.

Abra [receitas de tipografia](references/receitas.md) para split/máscara, números, caracteres e paths. Combine [coreografia](../motion-coreografia/SKILL.md) e [composição](../motion-composicao/SKILL.md). Inspecione no tamanho de destino: glifos completos, leitura em movimento/repouso, contagem final, contraste e seek fora de ordem.
