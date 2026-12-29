# Template de thumbnail DiazVerso

Uma palavra curta, complementar ao título, condensada, extremamente alta e quase preenchendo o quadro. PNG transparente do personagem centralizado, fundo desfocado. Texto 2D com gradiente vertical da cor escolhida ao branco, pouco padding e espaçamento. Contorno branco ou sombra ajustáveis. Se o personagem colidir com letras, esprema/distribua a palavra de ambos os lados sem ocultar letras inteiras. A silhueta pode funcionar como I/O somente se leitura inequívoca; confirme manualmente. Verifique a capa reduzida a 160 px.

Um objeto relevante para a história pode aparecer parcialmente oculto perto do centro inferior, sem insinuar conteúdo que não exista. Ajuste posição e escala relativas, blur/mosaico conforme a informação a preservar. Sem objeto quando não ajudar.

## Gerador
Com Python 3 e Pillow, passe PNG transparente, imagem de fundo e fonte TTF/OTF autorizados. A IA escolhe a palavra, fonte, cor, composição e os ativos conforme o conteúdo.

```sh
python thumbnail.py --character personagem.png --background fundo.png --font fonte.ttf --word PALAVRA --color '#E63946' --output capa.png
```

Use `--help` para opções de escala, posição relativa x/y do personagem e objeto, cor, padding, gap, desfoque, contorno, sombra e censura visual. A saída padrão é 1280×720. A fonte não é fixa. O algoritmo divide a palavra em grupos ao redor da silhueta quando necessário, redimensionando para não esconder caracteres; ajuste escala/posição e revise a leitura real. Retorne à composição manual se a palavra não couber legivelmente. O script não cria as imagens de origem.
