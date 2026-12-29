# Template de thumbnail DiazVerso

Uma palavra curta, complementar ao título, condensada, extremamente alta e quase preenchendo o quadro. PNG transparente do personagem centralizado, grande, enquadrado da cintura para cima por padrão (busto existente preservado), cabeça próxima ao topo com margem de 2–4%, fundo desfocado. Texto 2D com gradiente vertical: mantenha a cor escolhida por cerca de 62% da altura e transicione ao branco no trecho inferior (ajuste --white-start), textura de tinta/pincel desgastado visível sem prejudicar leitura (intensidade padrão 0,32 e seed ajustáveis), pouco padding e espaçamento. Sem contorno: sombra 2D com deslocamento, desfoque e opacidade ajustáveis para dar profundidade. A palavra mantém leitura contínua de ponta a ponta, atrás do personagem. Redistribua e comprima letras ao redor da silhueta quando a colisão exigir; o espaço interno só existe onde o personagem ocupa a cena. As letras centrais podem ser parcialmente cobertas (~50% de cada glifo); ajuste escala e posição para manter leitura. A silhueta pode funcionar como I/O somente se leitura inequívoca; confirme manualmente. Verifique a capa reduzida a 160 px.

Um objeto relevante para a história pode aparecer parcialmente oculto perto do centro inferior, sem insinuar conteúdo que não exista. Ajuste posição e escala relativas, blur/mosaico conforme a informação a preservar. Sem objeto quando não ajudar.

## Gerador
Com Python 3 e Pillow, passe PNG transparente, imagem de fundo e fonte TTF/OTF autorizados. A IA escolhe a palavra, fonte, cor, composição e os ativos conforme o conteúdo.

```sh
python thumbnail.py --character personagem.png --background fundo.png --font fonte.ttf --word PALAVRA --color '#E63946' --output capa.png
```

Use `--help` para opções de crop, escala, posição relativa x/y do personagem e objeto, cor, padding, tracking, desfoque, sombra (offset, blur e opacidade), textura (intensidade e seed) e censura visual. A saída padrão é 1280×720. A fonte não é fixa. O gerador mantém a palavra contínua e mede a fração de cada glifo coberta pelos PNGs. Redistribui as letras com o menor espaço interno possível, preservando tamanho grande do personagem; ajuste escala/posição e revise no tamanho de destino. Use --crop waist para forçar a cintura, --crop full para preservar uma imagem já cortada e --crop-ratio para ajustar o recorte. Retorne à composição manual se a palavra não couber legivelmente. O script não cria as imagens de origem.
