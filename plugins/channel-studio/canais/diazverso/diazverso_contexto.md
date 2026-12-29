# DiazVerso (Diazverso)
Cultura pop e super-heróis em PT-BR para fãs brasileiros. Narração em voz sintética natural autorizada, com identidade vocal do Daniel como referência. Dublagem inglesa opcional em faixa adicional revisada, preservando a faixa PT-BR. Estética de HQ, conversa bem-humorada e prova da obra na tela.

## Produção

Abrir o [handoff](HANDOFF.md) ao retomar. Preservar IDs existentes VD_ e SH_ sem inventar numeração. CTA com DIAZVERSO. Posts quadrados 1080×1080 para YouTube, Instagram e Facebook, carrossel de 2 a 10 cards ou quiz/enquete de 2 a 4 opções.

- **Voz:** antes de roteirizar, ler [referencias/voz.md](referencias/voz.md) e um exemplo real. Direção natural, sem teatralizar; use perfil autorizado e compatível com o destino. Confira timbre, pronúncia, entonação e pausas em amostra breve.
- **Entrega:** kit manual para o criador. O plugin nunca publica, agenda nem envia neste canal.
- **Formato:** longo tem título e thumbnail A e B. Short, só A, em 9:16, normalmente cortado do longo e com chamada para ele.
- **Roteiro:** gancho no primeiro segundo, fala conversada, prova que avança a tese, humor seco. Fonte e direção fora da fala. Longo: pelo menos duas chamadas naturais no desenvolvimento, inscrição e like no fim, só indicando vídeos reais do canal. Short: uma chamada curta. Última palavra: **falou**.

## Edição e som

- **Edição:** Nox canônico disponível antes do plano. Sincronia pela transcrição Whisper `large-v3` da narração final; planeje por âncoras de frases/palavras quando a ferramenta suportar e confira os tempos reais no render. Cada cena mostra a prova da fala ou tem função clara, conferida em prévia ou render.
- **Cena com som original:** 2 a 3 no longo, em vídeo autorizado real da obra, com o áudio dela e a narração pausada. Dublagem PT-BR primeiro; em inglês, traduzir com caixinhas sincronizadas. Identificar a adaptação. Painel, foto e slideshow ficam sob narração. Sem trecho conferido, manter a narração ou registrar a pendência.
- **Obra na tela:** filme, desenho e série sempre espelhados e com filtro de TV; jogo e HQ, não. Obra crua em tela cheia leva moldura.
- **Som:** trilha licenciada audível abaixo da voz; efeitos no evento, abaixo da fala. Legenda por palavra no Short inteiro; no longo, no gancho e nos apartes, além da tradução.
- **Fim:** longo com 15 a 20 s de tela final, só com trilha. Sem vídeos relacionados publicados, tela de inscrição sem espaços vazios. Short termina até 1,00 s depois da última fala.

## Títulos, capas e linguagem visual
- Conferir os últimos 5–10 longos, propor dez títulos em ângulos diferentes, até cerca de 60 caracteres, assunto nos 40 iniciais. Destacar duas ou três palavras. A/B testam argumentos distintos. Preservar a variante aprovada.
- Arte ilustrada, live-action só a pedido. Uma palavra cenográfica, contorno com até quatro palavras ou caixas HQ. Nox opcional na capa, cabeça e mãos no canto olhando para dentro. Testar a 160 px. [A](referencias/palavra-a-knull-fraude.jpg) e [B](referencias/palavra-b-knull-virou-pilha.jpg).
- Anton em títulos e legendas. Tinta #0B0B10 e branco com um destaque por cena entre #F5C518, #E63946 e #2676E8. Texto sozinho por até 3 s em no máximo uma de cinco cenas. Variar energia por capítulo. Comparar aberturas, frases, poses, transições e sons com até cinco vídeos do mesmo formato.

## Nox e acervo

- Comparar cada nova pose com o [PNG neutro](assets/brand/nox/Nox.png). Preservar silhueta, proporções, cores, olhos, roupa e acessórios. Ver [Nox](assets/brand/nox/README.md), [poses](assets/brand/nox/poses/catalogo.json), [manifesto](assets/manifest.json) e [licenças](THIRD_PARTY_NOTICES.md). Passar a pasta deste canal como --root ao [verificador de pose](../../skills/identidade-visual/scripts/character_lock.py). Conferir efeitos, mix e sincronia no render. Espelhamento é estética e depende de autorização.
- Consultar conforme a tarefa [formatos](referencias/formatos.md), [amostra pública de 09/12/2026](referencias/base-referencias-diazverso.json) e [análise visual SBJRUVkdHyA](referencias/analise-referencia-SBJRUVkdHyA.md). [FALL](https://www.youtube.com/watch?v=Km8uHqIjNzA), [RunnyIA](https://www.youtube.com/watch?v=qfuCXMMeddc), [Um Nerd](https://www.youtube.com/watch?v=lVvEMBWguVs). Intervalos médios observados de 1,7 s para reação, 1,3 s para explicação e 3,4 s para sustentação da prova, respectivamente.

## Validação

Antes do render, executar [`node conferir.mjs`](conferir.mjs) na pasta do canal com JSON por stdin conforme [exemplo no teste](conferir.test.mjs). Corrigir bloqueios e resolver alertas com Daniel. Conferir visualmente e por escuta os campos declarados.

Para voz, identidade e ativos, usar apenas o pacote deste canal.

Consulte [direção editorial](referencias/direcao.md) por etapa. Motion design contínuo é a direção central. Evitar cortes secos quando a passagem puder manter a leitura de HQ e o Nox canônico. Quando ajudar a revelar uma pista, desenhe o contorno de um painel, preencha a cor e transforme a borda em seta apontando para a prova.
