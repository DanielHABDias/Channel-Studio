---
name: animacao-anime
description: "Construir atuação e animação 2D original em estética anime, com cels, rig de camadas, cenários 2D/2.5D e composição por quadros em JavaScript/TypeScript."
---

# Animação anime original

Aplique o [escopo](../../ESCOPO.md) e a [animação 2D](../animacao-2d/SKILL.md). Escolha a técnica pelo contexto do canal e pelo plano; não reproduza material identificável de terceiros sem direito aplicável. Para releitura com personagem conhecido, use apenas [fan art autorizada](../fan-art-e-videos/SKILL.md), com cenas próprias e direitos verificados. Esta skill não exige instalar outra engine nem substitui [PS2](../retro-ps2/SKILL.md).

## Direção antes de animar
Para planos cinematográficos, ação, comédia ou momentos emocionais, consulte [direção cinematográfica e estudos de anime](references/direcao-cinematografica.md). Planeje roteiro visual, geografia, atuação, câmera, iluminação, cor e efeitos como um sistema único. Escolha o grau de acabamento de cada plano pelo impacto narrativo, não por quantidade de movimento.

## Preparar atuação
1. Leia ficha aprovada: proporções, silhueta, roupa, paleta, expressões e ângulos. Gere ou recorte cels PNG alpha/SVG originais por pose; não trate ficha com rótulos como sprite final. Mantenha escala, origem, pivôs e apoio comuns. Para rig, separe raiz, quadril, torso, cabeça, olhos, boca, braços, mãos, pernas, cabelo e roupa, só o necessário. Redesenhe ângulos e encurtamentos que uma deformação não resolve.
2. Storyboard → animatic → planos com intenção, antecipação, ação, contato, reação e assentamento. Use genga (poses-chave), breakdowns e intervalos desenhados; não interpole cada contorno. Separe pose do corpo, câmera, FX e áudio. Trave pés e mãos nos contatos; arcos, direção do olhar, atraso de cabelo/roupa e respiração discreta dão vida. Use smear breve (1–2 quadros), linhas de velocidade e impacto apenas motivados, sem cintilação repetitiva.
3. Antes do acabamento, faça rough de um plano crítico com áudio guia, enquadramento real e mudança de intenção. Compare contatos em coordenadas do cenário (não apenas do sprite), câmera e apoio ao longo da ação; envie clipe em velocidade real ao revisor e corrija a pose que falha antes de preencher cels. Faça atuação facial em pausas e viradas: olhar antecipa cabeça/corpo, piscadas variadas, expressões legíveis em tela pequena. Em fala visível, alinhe visemas com tempo do áudio e silêncios; não mova boca invisível nem duble narração em terceira pessoa. Evite efeito de marionete e movimento automático constante.

## Exposição por desenhos
Use master 24 fps quando adequado. Cels em 2 quadros (12 desenhos/s) ou 3 (8 desenhos/s), em 1 nos movimentos que exigem precisão; poses e pausas podem durar mais. Não force todo plano a uma cadência. Planilha de exposição: plano, início/fim, pose/cel, duração, olhar, contato, visema, câmera, cenário, FX e áudio. Registre a pose anterior até a próxima chave. Se saída tiver fps diferente, converta para tempo de animação, não alongue fala/câmera. O [módulo JS](scripts/exposure.mjs) seleciona cel por frame absoluto de cada plano e auxilia o hold; use chaves em ordem crescente começando em zero. Câmera/áudio usam frame real, não frame retido.

## Composição e movimento
- [Remotion](../remotion/SKILL.md): com useCurrentFrame/useVideoConfig, Sequence, Img/staticFile e interpolate com clamp; calcule tracks por frame e pré-carregue ativos. Em [HyperFrames](../hyperframes/SKILL.md), sincronize ao seek explícito. Sem Date.now, timers ou deltas acumulados; seeds fixas.
- Cenário 2D: fundos pintados em camadas, multiplano/parallax só quando expressivo; câmera com composição, eixo e direção coerentes. Cenário 3D/2.5D: [Three.js](../three-js/SKILL.md) com cels originais em planos alpha, câmera e perspectiva do cenário respeitadas; sombra de contato, oclusão, iluminação e profundidade. Troque a arte frontal/lateral/traseira quando o ponto de vista exigir, sem billboard que gira indefinidamente. Personagem permanece 2D quando essa for a direção.
- Rig de camadas é útil em gestos suaves, mas em ação complexa faça desenho chave e substituições. Separe translação da raiz de articulações locais; restitua o estado em cada frame. Priorize contraste e silhueta, cor forte no foco, cenários coloridos sem disputar atenção. Cortes por gesto, olhar e reação; efeitos apenas para reforçar o beat.

## Prova e entrega
Prepare o plano crítico em baixa resolução antes de renderizar inteiro. Assista em velocidade real e confira frames de contato, silhueta, olhos/boca, proporções, direção, pés sem deslizar, continuidade de roupa, sombras, cortes, segurança da interface e legibilidade. Faça seek fora de ordem e confirme que o mesmo frame produz o mesmo estado. Entregue fonte JS/TS editável, ativos com origem, mapa de planos/exposição e render/log para o revisor; siga as pausas do fluxo, sem etapa extra obrigatória.

## Referências técnicas
Métodos reinterpretados, não código importado nem dependência obrigatória: [Shader Anime (MIT)](https://github.com/ChetasLua/shader-anime/tree/e344ad637b0630ba53ee12c78e00ed5cf57c96d9) (arte-chave e rig por código/GLSL), [Cartoon Shorts Kit (MIT)](https://github.com/WinkLore/cartoon-shorts-kit/tree/168c53569d7c27954de164ecb1cb3d7e1672560f) (2D sobre 3D, IK, câmera, visemas), [Claude Animated Shorts (MIT)](https://github.com/mromidev/claude-animated-shorts/tree/e3b817b6afc6cd413466d43f11ba31209e034bbf) (estrutura 2.5D). Consulte [OpenToonz Xsheet](https://opentoonz.readthedocs.io/en/latest/working_in_xsheet.html) e [Remotion useCurrentFrame](https://www.remotion.dev/docs/use-current-frame) para exposição e tempo determinístico. Verifique licenças e procedência antes de importar qualquer recurso externo.
