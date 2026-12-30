# DiazCode — gerador e direção de thumbnails
Compositor aprovado de PNG/JPEG em 1280 × 720, feito com Pillow. O especialista-em-thumbnails seleciona os parâmetros por promessa do vídeo e revê a imagem renderizada em tamanho de feed. Não modifica acervo nem espelha o [Nox 2D canônico](../assets/brand/nox/README.md). Use uma pose pertinente da coleção, sempre presente na capa, com os pés na base. Ícones representam tecnologias ou conceitos efetivamente discutidos; o fundo é um ambiente técnico ou cenário reconhecível, como IDE, terminal ou interface, desfocado e escurecido sem perder sua identificação. Não usar fundo branco lavado.

Entre dois e quatro ícones em blocos arredondados projetados em 3D, com cor de marca e símbolo legível, inclinação, espessura, bisel, brilho e sombra; o quadro de projeção ampliado assegura espaço para todas as faces e cantos. Layout central distribui os ícones como 1+1, 2+1 ou 2+2; posições laterais usam o lado oposto para os ícones. Não espelhar ou deformar Nox. Se a copy ajudar a complementar o título, usar uma a quatro palavras (normalmente duas a quatro) em linha única superior; Oxanium, sombra e brilho, sem contorno preto. A linha pode ser comprimida uniformemente, sem distorcer letras individualmente. O título e as cores variam conforme idioma, tema e promessa reais; não fixar o texto do exemplo.

## Uso
Execute a partir da pasta do canal (os arquivos de entrada e a saída são locais):
```bash
python -m pip install Pillow==11.3.0
python thumbnail.py --background fundo.png --character nox.png \
  --position center --text "WHICH AI TO CHOOSE?" \
  --icon tecnologia-a.png --icon tecnologia-b.png --icon tecnologia-c.png \
  --icon-color "#D97757" --icon-color "#1184DF" --icon-color "#183252" \
  --blur 5.5 --darkness 0.22 --output thumbnail.jpg
python -m unittest -v test_thumbnail.py
```
O [script](../thumbnail.py) resolve a [fonte Oxanium](../fonts/Oxanium.ttf) a partir da pasta do próprio arquivo, independentemente do diretório corrente. O JSON informa os limites efetivos do personagem, ícones, texto e resolução. A copy pode ser omitida; personalize o fundo, pose, posição, ícones, cores das bases (`--icon-color` repetido pela ordem), tinta opcional do símbolo (`--icon-tint`; use `auto` para preservar a cor), `--title-color`, desfoque e escurecimento. Aceita outra fonte com `--font` quando houver necessidade de cobertura tipográfica, respeitando a identidade. Prefira PNG transparente dos símbolos; confirme direitos e pertinência editorial. Teste o par título-capa, legibilidade de expressão/texto/marcas e recorte real no celular. Os testes sintéticos cobrem 18 layouts e a margem de segurança da projeção, não substituem revisão visual.

## Exemplo visual aprovado
![Exemplo de composição aprovada](thumbnail-aprovada.jpg)

Referência de composição própria aprovada em 30/12/2026, não material de publicação nem prova de resultado das tecnologias. Foi composta pelo script usando fundo de IDE simulado original, pose canônica do Nox e símbolos de Claude, GitHub Copilot e VS Code em blocos estilizados. Não é captura de tela de aplicativo. Marcas pertencem aos respectivos titulares; uso editorial não implica patrocínio. Símbolo VS Code: [Devicon](https://github.com/devicons/devicon), licença MIT do conjunto; Claude/Copilot: [Simple Icons](https://github.com/simple-icons/simple-icons), coleção CC0. Nenhum pacote de ícones de terceiros é requisito ou parte do acervo. Fonte: [Google Fonts / Oxanium](https://github.com/google/fonts/tree/main/ofl/oxanium), [SIL OFL 1.1](../fonts/OFL.txt).
