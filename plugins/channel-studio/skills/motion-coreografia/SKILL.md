---
name: motion-coreografia
description: "Coreografar entradas, saídas, ritmo, easing, sobreposição, trajetórias e física gráfica com sincronismo por beat e quadro."
---

# Coreografia e timing

Parta dos estados e foco de [motion design](../motion-design/SKILL.md). Cada beat deve ter mudança principal, reação de apoio e repouso. Não anime tudo apenas porque pode.

- Liste elementos: quem lidera, acompanha, recebe contato e permanece estável. Começam juntos quando a causa é comum, sobrepõem quando a primeira prepara a segunda e esperam apenas quando a conclusão é condição de leitura.
- Tempo absoluto: `t=frame/fps`; cada ação tem início, duração positiva, estado inicial e final. Calcule progresso local limitado em [0,1] com curva por comportamento. Não acumule deltas, dependa de relógio real, callback anterior nem aleatoriedade não determinística.
- Entrada rápida que desacelera; saída que acelera; câmera com aceleração e desaceleração graduais quando precisa repousar. Linear apenas quando a velocidade constante é significativa. Peso, distância, material e função alteram a curva. Não repita smoothstep em tudo. Se a ação cruza uma emenda, preserve tangente em vez de parar e recomeçar.
- Antecipação quando comunica força/direção, contato inequívoco, deformação moderada quando material permite e assentamento. Uma mola pode ultrapassar alvo, mas deve terminar sem salto. Rígidos conservam proporções.
- Escalone grupos pela ordem semântica, espacial ou propagação. Encaixe o tempo total da cascata na janela de ação; apoio não compete com o foco. Quando uma peça causa deslocamento de outra, modele contato e reação pela mesma causa.
- Alterne ação, confirmação, pausa de leitura e passagem. Varie intensidade/cadência ao longo do trecho; evite duração idêntica em série. Pausa necessária não é cena parada sem intenção.

## Sincronismo
Mapeie intenção a palavras/frases e use timestamps medidos na timeline final. Adiante início do gesto para sua chegada coincidir com palavra importante. Distinga início do tween e quadro de contato; sincronize picos/transientes e compense ataque/silêncio da amostra. Música mede estrutura, não obriga corte mecânico a cada beat. Encaminhe mix à [skill de som](../design-de-som/SKILL.md).

## Implementação
Abra as [receitas de coreografia](references/receitas.md) para curvas, cascatas, trajetórias e reação determinística. Use os [helpers de motion](../motion-design/scripts/motion.mjs) opcionalmente. Para coordenar o movimento entre cenas, use [transições](../motion-transicoes/SKILL.md). Faça a prévia do trecho com som, teste seek em ordem diferente e confirme ponto de contato, velocidade máxima, repouso e a partida para o próximo foco.
