# Plano de sequência e avaliação

## Antes do código
Defina a intenção visual, não apenas efeitos. A duração nasce de voz/argumento/ação; o plano usa tempo ou âncoras de fala. Em um capítulo organize três escalas: o arco do assunto, os beats semânticos, os movimentos internos simultâneos. Evite encadear clipes que só ilustram substantivos. Imagens novas, recontextualizações, transformações, escala e som fazem o raciocínio andar.

Registre no formato já utilizado pelo projeto, sem impor nome de arquivo ou schema do renderer:

| Campo | Evidência necessária |
|---|---|
| Beat / intervalo ou âncoras | Momento da fala ou ação a que responde |
| Proposição e prova visual | O que o público deve entender e o que realmente aparece |
| Mundo e objetos | IDs, matéria, coordenadas, mídia autorizada e estado inicial/final |
| Foco e hierarquia | Onde olhar e por quê; composição final com tempo de leitura |
| Coreografia | Ação que começa, acento/contato, respostas e repouso; câmera e som coerentes |
| Fronteira | Elemento/caminho/causa que leva ao próximo estado; intenção de transição e projeção de saída/entrada |

Analise todos os elos. Se o plano tiver apenas descrição de entradas e saídas sem indicar **como o próximo estado decorre do anterior**, ele ainda não está pronto. Em continuidade gráfica, a próxima composição pode nascer dentro da atual, transformar matéria/estrutura, herdar o foco numa nova escala ou ser revelada pela ação. Uma transição rápida pode esconder uma troca técnica que conserva o dinamismo real. Não basta translação lateral de painéis.

## Construção e cobertura
- Crie style frames de estados representativos com a implementação verdadeira, incluindo frame mais complexo, leitura final, pontos de maior contraste e transição crítica.
- Faça previsões de tempo por estado e âncora, mas após voz renderizada reencaixe posições nos tempos reais sem alterar indevidamente pronúncia, ritmo ou escopo do roteiro. Se a passagem muda, reabra a revisão de ambos os beats.
- Teste preview integral do trecho crítico. Analise cada emenda em velocidade normal e amostre frames adjacentes densamente quando preciso; em vídeo longo faça revisão por partes sem perder fronteiras entre elas. Use cálculo de coordenadas e velocidade para localizar defeitos, não para atribuir uma nota de beleza.
- Compare o mesmo instante em reprodução sequencial e seek direto, inclusive retrocesso. A direção deve funcionar no aspect ratio final. Quando a composição tem partes realmente 3D, teste near/far, perspectiva, oclusão, sombras e textos/rótulos projetados.
- Auditando o render, procure ausência de informação nova por tempo prolongado, movimento complementar gratuito, baixo contraste, objetos genéricos sem prova, cortes percebidos, inversão de vetor, dupla opacidade/contorno, flash, quadro vazio, texto que não termina de entrar antes de sair, foco sem causa e eventos fora de sincronia.
- Fixe o bug na estrutura (beat, foco, relação entre planos, timeline ou coordenadas) antes de ajustar a decoração. Revalide os intervalos afetados e vizinhos. Não apresente sequência incompleta como produção final se não puder inspecionar o movimento e a sincronia.

A [revisão audiovisual](../../revisao-audiovisual/SKILL.md) é a inspeção do produto entregue. A ferramenta é independente: a mesma direção pode ser implementada por um ou vários módulos, 2D/2.5D/3D e qualquer renderer disponível.

## Prova de direção no trecho crítico
No mapa de beats já existente (não uma segunda planilha), assinale qual elemento mantém identidade visuoespacial na emenda, como câmera/escala/velocidade projetadas se encadeiam, o que não se move, e em que instante o espectador compreende a mudança. Com blueprint/desmontagem, os rótulos acompanham pontos da peça através de projeção; separe deslocamento de desmontagem de funcionamento real. Com dados ou código, trace o estado verificável até seu resultado. Compare antes/durante/depois e em reprodução contínua, também sem fala; uma fórmula suave, um render sem erro ou três stills bonitos não comprovam continuidade. Mantenha direção e material do canal, sem copiá-los de demonstrações externas.
