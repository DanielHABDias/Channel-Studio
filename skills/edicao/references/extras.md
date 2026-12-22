# Caixinhas, fala flutuante e tradução

## Extras por cima da cena

- **Extras por cima de qualquer cena** (campo `extras` do beat):
  - **caixinhas de CTA de meio de vídeo** (`tipo: "caixinha"`): pequenas, num canto, sem parar o vídeo; entram com antecipação, fazem o gesto e saem. Presets: `inscricao` (vermelha, botão do YouTube; o cursor clica e vira INSCRITO), `inscricaoClara` (branca, texto preto), `instagram` (cores e logo do Instagram, @diasverso), `like`, `sininho`, `comenta`, `produto` (produto recomendado na descrição), `curso` (curso na descrição), `opiniao`, `spoiler`, `fonte` e `livre` (texto do criador, raro; também traduz falas em inglês). **Ao longo do vídeo:** inscrição perto de 20%, like perto de 55%, sininho ou instagram depois de 60%, produto/curso quando o assunto toca no que está na descrição, comenta perto do fim. Nunca a mesma em seguida (60–90 s entre caixinhas), nunca sobre rosto, legenda ou fala importante; canto padrão inferior-esquerdo no 16:9 e superior-direito no 9:16. Som: `pop` na entrada e `clique` no gesto. O plano automático já põe inscrição, like e (vídeo longo) sininho;
  - **recortes PNG** do que está sendo falado, que estalam na tela em stop motion; `saida: "voar"` faz o recorte afundar e sair voando para cima (adesivo de meme);
  - **fala flutuante** (`tipo: "falaFlutuante"`, ou a prop `fala` da `evidencia`): a palavra-chave da narração, uma por vez (~0,6 s), branca, sem caixa, no espaço vazio ao lado da cabeça de quem aparece na obra. `ancora` é o ponto da cabeça (0–1); os tempos de cada palavra saem de `narration_transcript` (start da palavra − `at` do beat). Usar nos clipes da obra em que o personagem fala ou reage; não somar com a legenda no mesmo trecho;
  - **onda sonora** (`tipo: "ondaSonora"`): barras QUADRADAS que reagem à narração de verdade (o render lê o áudio da narração montada; sem áudio, pulsa nas palavras da transcrição). `posicao` (canto-inferior-esquerdo, canto-inferior-direito, base, topo), `estilo` (`barras`, `espelhada`, `blocos`, `degraus`), `cor`. Discreta, em trechos só de voz ou cenas paradas de texto; não junto da legenda na base.

## Tradução das cenas com som original

Aplicar a [regra de seleção e idioma](../../diazverso/SKILL.md#regras-inegociáveis). Com a cena em inglês:

1. Transcrever o trecho real e traduzir todas as falas, inclusive interjeições; usar início/fim reais de cada frase, sem estimar pelos tempos da narração.
2. Manter um único beat `evidencia` com o vídeo em movimento e `som: true`, dentro de uma `pausa` da narração. A tradução não reinicia nem fatia o vídeo.
3. Usar `extras` do kit: `tipo: "caixinha"`, `preset: "livre"`, `texto`, `canto`, `at` e `duracao`. `at` é relativo ao início do beat. Dividir o diálogo em frases curtas e trocar a caixinha conforme a fala; Anton, contraste alto, margens seguras e posição que preserve rostos e ação. Respeitar os limites de texto/duração do kit.
4. Não usar `props.legenda` para despejar o diálogo inteiro de uma vez. Não exibir a legenda da narração nesses beats (`legenda: false`); as caixinhas traduzem o áudio da obra. A tradução é obrigatória mesmo no vídeo longo.
5. Conferir prévias no início, meio e fim de cada troca; na retomada após o render, conferir a tradução, o sincronismo, a ausência do narrador e a volta da frase inteira depois da cena.
