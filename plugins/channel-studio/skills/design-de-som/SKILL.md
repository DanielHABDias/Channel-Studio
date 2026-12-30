---
name: design-de-som
description: "Criar efeitos sonoros originais por síntese, preparar WAV para edição e mixar voz, efeitos e trilha por trecho."
---

# Design de som

Aplique o [escopo](../../ESCOPO.md) ao pedido. Marque no corte o evento, o instante de contato, a duração, a emoção e o espaço ocupado pela fala. Se o editor planejar por âncoras, associe entrada/saída de música e efeitos a frases ou palavras do roteiro; o tempo é resolvido depois do áudio, conforme a [integração](../edicao-av/references/content-lab.md). Decida onde o silêncio comunica melhor. Para selecionar faixas ou efeitos existentes, consulte [pesquisa de áudio](../pesquisa-de-audio/SKILL.md).

## Efeitos originais sob demanda

Escolha uma ferramenta disponível conforme o controle necessário. Para efeitos procedurais simples, use o [gerador local](scripts/build_motion_sfx.mjs) em pasta nova. Não instale dependências automaticamente.

### Síntese programável
Use [Tone.js](https://tonejs.github.io/) em ambiente compatível com Web Audio. Para um impacto, combine um transiente curto de ruído filtrado com um corpo de oscilador em queda de frequência. Modele ataque e decaimento separadamente, suavize o fim para evitar estalos e ajuste o filtro para abrir espaço à voz.

Na prévia interativa, inicie o áudio por gesto do usuário quando o navegador exigir. Para produzir o arquivo, crie e conecte os nós dentro da função passada a [Tone.Offline](https://github.com/Tonejs/Tone.js/blob/dev/Tone/core/context/Offline.ts). Agende eventos em segundos a partir de zero, inclua a cauda e aguarde a renderização. O resultado é um ToneAudioBuffer. Extraia os canais e codifique PCM em WAV com um codificador disponível, preservando taxa de amostragem e canais. Renomear o buffer não cria um WAV.

### Efeitos retrô
No [JSFXR](https://sfxr.me/), use click ou blipSelect para interface, hitHurt para contato ou powerUp para progressão. Varie forma de onda, frequência inicial, deslizamento, sustentação, decaimento e filtro. Compare alternativas no mesmo volume. Preserve a definição serializada da variante escolhida e exporte o WAV. Na [API JSFXR](https://github.com/chr15m/jsfxr), toWave devolve uma URI de dados, que precisa ser decodificada para gravar o arquivo. Guarde os parâmetros efetivos, pois regenerar o preset pode mudar o efeito.

### Edição externa em camadas
Use [LMMS](https://lmms.io/) como estação complementar quando precisar editar camadas, envelopes ou automações em uma linha do tempo. Separe ataque, corpo e ambiente, ajuste ganhos, ouça isoladamente e em conjunto. Salve o projeto editável e exporte o efeito em WAV com a cauda completa. Verifique o procedimento no [manual da versão](https://lmms.io/documentation). Se houver pedido de composição, siga o método autorizado pelo usuário e crie somente música original. Não reproduza temas protegidos.

## Integração e mix

A preferência do canal sobre a origem do som prevalece: se ele pedir gravações reais, selecione pela [pesquisa de áudio](../pesquisa-de-audio/SKILL.md) e não sintetize. Por padrão, todo efeito fica abaixo da fala. Antes de entregar qualquer amostra ou render, meça cada efeito contra a voz no trecho em que ele soa (volume e pico), informe a diferença e baixe o que competir com a narração. A medida total em LUFS não substitui essa comparação.

A prévia no navegador ou na estação não comprova um arquivo renderizado. Antes do render de vídeo, reabra o WAV, confira duração, canais, taxa, picos e ruídos. Entregue caminho local, versão, parâmetros, crédito, licença e timecode do transiente. Preserve atribuições de instrumentos, amostras e demais componentes. A licença do software não cobre automaticamente esses materiais.

O Editor importa o arquivo pelo mecanismo disponível no projeto. Não presuma integração direta com Remotion ou HyperFrames nem dependa de reprodução ao vivo durante a captura. Alinhe o contato sonoro ao quadro de ação, compensando silêncio inicial. Troque a trilha quando a emoção mudar, aplique fades, crossfade e ducking sob voz. Escute em mono e fones, meça loudness e compare o nível de cada efeito e da trilha com o da voz no mesmo trecho, mantendo-os abaixo dela salvo pedido contrário; a preferência de som do canal prevalece sobre a síntese. Corrija mascaramento e registre o mapa de mix. Se não houver exportação ou escuta, informe exatamente o que foi verificado.
