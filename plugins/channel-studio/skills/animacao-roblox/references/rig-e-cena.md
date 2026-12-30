# Construção operacional de personagem em blocos e plano 3D

## Rig: geometria e hierarquia
Modele em unidades coerentes com o cenário. Declare proporções por personagem a partir da ficha. Arredonde bordas com geometria chanfrada/arredondada ou malha própria; preserve caráter blocado, não transforme em cilindros sem forma. Crie geometrias/materiais reutilizáveis e origens anatômicas. No Three.js, cada pivô é Group; o Mesh é filho deslocado para ter a junta na extremidade, não no centro do membro. Use texturas/planos faciais autorais com olhos, sobrancelhas e bocas trocáveis, aderentes à cabeça; assegure legibilidade de frente e dos três quartos e evite z-fighting. Se o rosto está oculto pelo design, a atuação vem de silhueta, postura, olhos visíveis e gesto.

Estrutura sugerida, nomes e dimensões não obrigatórios:
```
root (posição/yaw no espaço)
  pelvis (altura e transferência de peso)
    trunk (inclinação/torção)
      neck -> head -> face, cabelo, acessórios
      shoulderL -> elbowL -> handL
      shoulderR -> elbowR -> handR
    hipL -> kneeL -> ankleL -> footL
    hipR -> kneeR -> ankleR -> footR
```
Em código, construa uma vez; aplique rotação/pivôs locais em pose completa e calcule matrizes de mundo a cada tempo avaliado. Não reparentear mão/prop de modo dependente da ordem de frames; derive 'segura' ou 'solta' explicitamente em cada intervalo. A posição do centro da cabeça não é pivô do pescoço. Camada de materiais (roupa, sapato, olhos) independe da pose.

## Planejamento de contato
Marque em cada beat: ação legível, pausa, apoio inicial/final, mão ou pé que segura um ponto, alvo do olhar, deslocamento da raiz, reação e pose final. Defina contatos como intervalos [início, fim) com coordenada de mundo fixa e orientação da sola. Gere trajetória da raiz segundo velocidade da ação. Durante apoio, resolva perna por IK no plano de flexão: quadril H, alvo do tornozelo T, comprimentos L1/L2; os [helpers](../scripts/rig.mjs) calculam joelho no plano orientado por um pole vector e assinalam alvo fora de alcance. Se não alcança, revise altura/deslocamento da raiz ou passo; não disfarce com o pé deslizando. Oriente a sola no chão; o alvo do tornozelo inclui a distância real sola/tornozelo. Em assento, escada e mesa, defina o contato em cima da superfície real. Para mãos, use ponto de pega/posição relativa do objeto. Em salto, use arco por tempo e aplique pouso/recuperação antes de assentar a raiz.

Inspecione amostras de contato nos frames de início/meio/fim, distância do pé no mundo e penetração na superfície, e playback real; piso sozinho não garante peso. Teste o movimento também em perfil. Não use um ciclo de caminhada em toda ação: correr, sentar, hesitar, apontar, segurar e recuar têm objetivos distintos. No deslocamento, fase da passada acompanha distância percorrida; na pausa, corpo reage discretamente sem loop que rouba atenção.

## Pose e expressão
Defina pose de descanso original, poses extremas e intermediárias para ação e reação. Interpole vetores de junta e raiz com curvas de velocidade adequadas; em rotações amplas preferir quaternions/slerp, não lerp de Euler por volta completa. O estado de face é discreto; olhos, sobrancelha e boca podem ter timing independente, bem como punhos e acessórios. Evite trocar rostos em todos os frames ou exagerar reação. Antecipe com olhar e tronco antes de mover o corpo, reaja no apoio e deixe roupa/acessórios terminar depois. Use squash pequeno e motivado se combinar com a linguagem; preserve alinhamento de pés e mãos durante deformação.

Se há fala efetivamente visível, alinhe expressão/boca a palavras ou fonemas lidos do áudio real; não faça o ator mexer a boca a cada fala de um narrador fora de cena. Diálogo relatado por uma só voz pode ser mostrado como reação ou ação, sem fingir sincronismo de outro ator.

## Espaço, câmera, material e efeitos
Bloqueie cenário com malhas simples e planta coerente. Props têm tamanho compatível com mão/alcance do ator, superfície sólida e sombra de contato; o enquadramento deve mostrar o alvo da ação e a reação relevante. Escolha lente e distância por intimidade e geografia, preserve eixo, olhares e posições entre cortes; use câmera em movimento só quando conduz atenção. Abertura de plano, close e reação podem variar segundo narrativa, não há FOV, paleta ou quantidade de planos fixa.

Use MeshStandardMaterial (ou equivalente), luz chave, preenchimento/ambiente e sombras coerentes. Teste claridade da face e contraste do personagem com o fundo no tamanho de destino. Ajuste alcance do shadow camera ao cenário e bias suficiente para não gerar acne ou eliminar o contato; não esconda falhas com brilho. Efeitos são objetos, emissões e partículas determinados por eventos da história, não luz sem fonte narrativa. Props, roupa e cenário próprios, sem dependência de logos/avatares ou recursos não autorizados.

## Implementação e prova
Use uma função absoluta `poseAt(t)` / `renderAt(t)`: escolha plano, calcule pose para o tempo e aplique todos os campos (inclusive visibilidade, expressão, transform, props, câmera). Use o frame/FPS do renderer ou tempo do adaptador. Inicialize seed e assets fora da função. Compare a avaliação de t1 após t3 e de t1 em ordem linear. Renderizar um still só comprova configuração, não atuação. A amostra crítica deve conter mudança emocional, intenção, reação, contato com o cenário e saída de plano quando pertinente. Envie o arquivo reproduzível, não somente código, offsets e prints. Se não houver capacidade real de renderizar, informe bloqueio e não declare a direção aprovada.

O helper `solveTwoBone(hip, target, upper, lower, pole)` usa vetores xyz do mesmo espaço; devolve joelho, tornozelo alcançável e flag reached. Transfira essas direções para as rotações locais com transformações inversas dos grupos; ele não aplica matrizes do Three.js. `mixPose` é auxiliar de valores homogêneos e estados discretos; use quaternions separadamente para articulações 3D. `contactAt` escolhe o intervalo de apoio explícito, nunca memoriza o último estado. Consulte os testes para exemplos numéricos, não roteiros criativos.

Métodos reinterpretados de [template MIT do repositório](https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/skills/roblox/template.html): blocos com arestas suaves, pivôs hierárquicos, poses misturadas, face própria e stage temporal. O upstream usa uma aproximação vertical do contato; aqui a prova é em coordenadas de mundo. Não transplantamos cena, roteiro, props, cores, legendas, fontes ou runtime.
