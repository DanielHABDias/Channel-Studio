# Regras do canal para o kit

O que vale em todo vídeo do Diazverso ao usar as cenas do Content Lab. Nomes e props válidos: `motion_kit`.

## Obras de filme, desenho e série (regra fixa)

- **Mídia de obra de filme, desenho ou série sai sempre ESPELHADA** (flip horizontal) em qualquer cena, extra ou thumbnail do kit: evidência, capas, polaroides, mesas, recortes, elenco, cartaz, painéis 3D, carrossel, túnel, cubo. Jogo e HQ não espelham. Marcar o tipo na importação (`media_import_files` com `obra: filme|desenho|serie|jogo|hq|outro`) ou no beat (`obra`); `espelhar: false` no beat desliga. Só a mídia espelha: texto, legenda, logo e o personagem nunca.
- **Filtro de TV forte** nas cenas de filme, desenho e série: a `evidencia` já usa `tela: "forte"` por padrão quando a obra é desse tipo (linhas suaves, máscara RGB, borda curva, banda e ruído, proporcionais à menor dimensão, iguais no 16:9 e no 9:16). `tela` aceita `leve`, `forte` ou número 0–1.
- **Moldura em cena crua:** sempre que a cena da obra aparece sozinha, em tela cheia e na íntegra (`evidencia` com `cheia`, sem `camera`, sem fala flutuante e sem reação), entra a moldura: marca d'água DIAZVERSO no topo e, embaixo, a caixinha que abre do meio com o nome da obra (`moldura: { obra, subtitulo, estilo: "hq" | "cinema" | "cantos" }` no beat; sem nome, usa o `rotulo`). Mídia dentro de cena do kit (cartaz, capa, polaroide, elenco, evidência com câmera) não leva moldura; `moldura: false` desliga. Moldura + espelhamento + TV forte juntos descaracterizam o trecho.

## Variar com propósito

- **Variar com propósito.** Manter fundo, cor, enquadramento ou composição se isso ajuda a continuidade; variar quando muda a informação, emoção ou foco. Preferir Half-Tone (`halftone`) e meio-tom (`meio-tom`), alternando com estrelas, cores sólidas (`solido`) e espirais hipnóticas nas três cores de destaque. O Half-Tone é o antigo fundo pontilhado chamado papel; os IDs `papel` e `papel-dobras` são fundos distintos de papel amassado, disponíveis no kit, mas não são a base estética do canal. Não usar página decorativa como estética; páginas reais de HQ são conteúdo. Em `evidencia`, definir `fundo` explicitamente; na `telafinal`, usar `pagina: false`.

## Personagem (Nox)

- **O personagem do projeto entra quando tem função:** opinião, dúvida, explicação, reação ou humor, em aparte ou cena `personagem`, sem quota de frequência. Ele só aparece se o pacote dele foi importado no projeto; sem ele, o Content Lab não gera `aparte` nem a cena `personagem`:
  - **Aparte (`aparte`):** a cena da obra desfoca e o personagem aparece **inteiro**, subindo pela borda de baixo, com as pernas fora do quadro. Trocar a pose em stop motion quando muda a intenção ou gesto: corte seco do PNG, sem deformar membros; tremor só quando útil. Ele gesticula com as mãos (pensando com a mão na frente do rosto, arminha, apontando, dando de ombros, facepalm…), com um balão de ícone ou texto acima. No fim ele sai de uma vez e o fundo volta nítido.
  - **Variações de aparte:** `personagemClose` amplia o personagem e alterna ideias em balões; `pensamentoVivo` mantém até três pensamentos ao redor dele. Importar o personagem, escolher poses pelo sentido e conferir os olhos e as áreas seguras. Consultar [cenas narrativas](cenas-narrativas.md) para props, tempos, som e continuidade.
  - **Cena `personagem` com `poses`:** a mesma troca de poses em cena própria, com texto curto de impacto ao lado.
  - **Reação no canto** (`humor` em `evidencia`): rara.
  - **Poses:** um PNG pronto por pose (gesto e olhos desenhados), com variantes sorteadas, em cada fala, escolhidos pelo tom: pergunta pensa, opinião aponta, erro é facepalm, piada é arminha ou rindo ([poses](poses.md)). Manter ou trocar a pose conforme o sentido, sem rodízio obrigatório. A expressão vem do desenho da pose; `humor` só escolhe a pose pelo tom.

## Fundos e acabamento

Escolher `fundo` entre as opções aceitas pela cena no `motion_kit`, não apenas pelo catálogo geral. Half-Tone (`halftone`) é o fundo pontilhado quente, anteriormente chamado papel; `meio-tom` é outra opção do kit e também é preferida no canal. O kit ainda oferece `gradiente` (degradê vertical de cinema, vermelho → preto por padrão), `grade-neon` (piso em perspectiva com linhas neon), `estrelas`, `quadrinhos` (colagem grande de painéis de HQ do kit, sem emendas, desfocada e com vinheta, para ambientar sem roubar atenção), `espiral` e `solido` (cor sólida, preta por padrão; `tom` escolhe a cor). Os papéis procedurais são distintos: `papel` tem facetas amassadas; `papel-dobras`, vincos mais realistas. Eles mudam em passos de stop motion. Disponibilidade no aplicativo não os torna o fundo padrão do canal.

- **Animação:** toda entrada e virada tem antecipação, aceleração/desaceleração e overshoot (princípios Disney); planos 2.5D com parallax em camadas e luz em toda cena; movimento rápido deixa rastro (motion blur direcional). Os dez princípios de animação profissional e onde cada um vive no kit: [transições e movimento](transicoes-e-movimento.md).
- **Textura:** `textura` do plano tira a cara de digital: `filme` (padrão: poeira, risco de película, exposição e oscilação de projetor sobre o grão), `papel` (soma fibra de papel, para vídeos de HQ e ensaio) ou `nenhuma` (só se o criador pedir imagem limpa).
- **Caixas:** nunca caixa ou fundo preto atrás de título ou carimbo; só a cena `frase` mantém a caixa, com borda colorida.

O fundo `espiral` cobre as duas proporções durante a rotação e o pulsar; não acrescentar máscaras ou ampliação para compensar uma falha antiga. Conferir os indicadores de foco nos cantos da revelação, carimbos de conclusão legíveis e contraste dos títulos sobre a obra. Título é opcional: omitir quando não acrescentar informação, em vez de preencher a barra por hábito.
