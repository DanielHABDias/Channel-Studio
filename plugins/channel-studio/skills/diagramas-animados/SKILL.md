---
name: diagramas-animados
description: "Explicar sistemas, estados e fluxos de dados por diagramas animados"
---

# Explicar sistemas, estados e fluxos de dados por diagramas animados

Aplique o [escopo](../../ESCOPO.md) ao pedido.

## Do mecanismo à imagem
1. Parta de uma pergunta verificável. Registre nós com ID estável, portas de entrada e saída, mensagens, sentido e estados antes e depois. Diferencie chamada síncrona, evento e resposta. Se a ordem é incerta, preserve essa incerteza em vez de inventar uma sequência.
2. Faça o layout com rótulos completos na menor exibição prevista. Reserve corredores para conectores, evite cruzar texto e use setas mais padrões ou ícones para que cor não seja o único sinal. Mantenha posições entre estados. Se o grafo não couber, agrupe subsistemas e abra o detalhe com uma referência espacial comum.
3. Marque na locução o disparo, a viagem e a confirmação. Para um caminho SVG de comprimento L, amostre getPointAtLength(L*u) com progresso absoluto u entre zero e um. Use velocidade constante para representar transporte uniforme. Mostre o estado recebido só após chegada. Em bifurcações, conserve o ID de origem e sinalize a junção apenas quando os requisitos estiverem satisfeitos.
4. Para código, use fonte local carregada, tokens reais da linguagem e largura fixa. Revele por grafemas ou blocos sem deslocar o layout. Só mostre a saída observada. Use [motion design](../motion-design/SKILL.md) para transformar um valor na próxima representação quando o contexto pedir.
5. Reproduza sem som, verifique se é possível rastrear origem, destino e mudança. Teste também falha ou retorno quando pertinente. Marque tempos ilustrativos sem apresentá-los como medições.
