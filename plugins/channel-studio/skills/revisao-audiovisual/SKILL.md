---
name: revisao-audiovisual
description: "Inspecionar áudio e imagem renderizados."
---

# Inspecionar áudio e imagem renderizados

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Confira hash/ID do arquivo real, fingerprint da composição, duração, resolução, faixas esperadas por idioma e áudio. Registre provas vinculadas à versão; a análise de um arquivo não valida outro. Use amostragem de analise-de-referencias e abra trechos suspeitos em velocidade normal. Ouça cortes, cheque continuidade, sincronia labial quando aplicável, legendas quando solicitadas/úteis, clipping e guia visual. Liste tempo, gravidade, evidência e reteste apenas mudanças e adjacências. Declare lacunas de cobertura.

Ferramentas locais opcionais para entradas compatíveis — [review_audio.py](scripts/review_audio.py), [review_visual.py](scripts/review_visual.py), [review_technical.py](scripts/review_technical.py), [extract_review_frames.py](scripts/extract_review_frames.py), [validate_composition.py](scripts/validate_composition.py), [variedade.py](scripts/variedade.py), [test_variedade.py](scripts/test_variedade.py). Confira o contrato e os argumentos no script antes de usar. Não converta o projeto inteiro para uma checagem.

Para variedade, compare até cinco pastas do mesmo formato. resumo.json aceita id, tipo, falas (lista de textos) e beats (lista com id, scene, duration em segundos e props com midia). As heurísticas de texto são PT-BR. Para composição horizontal ou vertical opcional valide o contrato antes de extrair quadros. Para outro formato, use a amostragem geral. Registre defeito, intervalo, impacto, evidência, reparo e reteste.

## Verificação de continuidade
Leia o contexto do projeto para distinguir motion design gráfico contínuo, animação narrativa e montagem convencional. Cruze o mapa do editor com a direção escolhida; não julgue um filme de atuação pelo número de morphs ou a continuidade gráfica pelo rig de personagem. Para cada ligação planejada, veja em velocidade normal e inspecione quadros antes, no meio e após a emenda. A amostra periódica pode perder um flash de um quadro.
- Compare âncora, escala, direção, velocidade, foco, contraste e troca de fundo. Procure salto, contorno duplicado, opacidade residual e deslocamento do texto. Em [motion design](../motion-design/SKILL.md), confira se a transformação preserva o raciocínio e se as cenas evoluem com informação nova. Para o transicionamento reveja a [skill de transições](../motion-transicoes/SKILL.md): para cada emenda com câmera/âncora, confronte posição em tela, escala aparente, velocidade e eixo/sinal, inclusive os movimentos internos. Reprove direção/zoom invertido sem causa, recorte com salto de foco, tela vazia, efeito repetido que só substitui slides. No motion de direção contínua, corte não pode ser percebido como fronteira de telas: o estado seguinte deriva ou é revelado pelo anterior. Um corte visível só atende se a direção escolher outra linguagem, não por falta de técnica. A ausência de corte em si também não garante fluidez.
- Confira o mesmo instante por busca e reprodução contínua quando houver sinal de estado acumulado. Marque divergências com quadro, versão e reprodução mínima.
- Cronometre a leitura no tamanho de destino. Sinalize movimento que encobre o dado, atrasa a fala ou prolonga a cena sem função. Aceite corte visível apenas conforme a linguagem escolhida. Para cenas rápidas, verifique se a chegada já nasce no movimento e o ritmo não é apenas alternância de painéis; para pausa, identifique a função de leitura ou preparação. Reprovar wobble/fade/zoom que preenche tempo sem ação. Registre passagem, esperado, observado e menor ajuste possível.
- Para [tipografia](../motion-tipografia/SKILL.md), confirme formação dos glifos, leitura, tempo do acento, estado final de dados. Para [construção espacial](../motion-espacial/SKILL.md), confirme peças/IDs, projeção de rótulos, encaixe e oclusão. Para [composição](../motion-composicao/SKILL.md), contraste, foco/luz, enquadramento e depth. Para [coreografia](../motion-coreografia/SKILL.md), relação causa/reação, cadência, contato e repouso. Abra somente as verificações pertinentes.
- Se áudio ou recorte muda, revalide a emenda afetada e suas vizinhas. Uma planilha ou medição numérica não prova qualidade visual; declare se não foi possível assistir ao trecho. Priorize correção antes da renderização integral.

Na [composição responsiva](../edicao-av/SKILL.md), confira cada formato encomendado com as respectivas interfaces sobrepostas; compare os mesmos beats entre formatos somente se ambos foram pedidos. Verifique foco, leitura, sobreposição de legendas, entradas e saídas pelas bordas e saltos de câmera. Registre dimensões, tempo e evidência por formato, distinguindo prévia, render e teste geométrico.
