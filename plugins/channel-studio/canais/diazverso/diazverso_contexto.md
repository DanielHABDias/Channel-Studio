# DiazVerso (Diazverso)
Cultura pop e super-heróis para fãs brasileiros. Produção pelo **Content Lab**, voz sintética clonada autorizada do Daniel; visual e texto em PT-BR, narração PT-BR como master e EN adaptada para compartilhar o mesmo vídeo. Conversa bem-humorada, prova da obra na tela e motion design contínuo.

## Produção

Abra o [handoff](HANDOFF.md) ao retomar. Preserve IDs VD_ e SH_ existentes. Posts quadrados 1080×1080 para YouTube, Instagram e Facebook, carrossel de 2 a 10 cards ou quiz/enquete de 2 a 4 opções. A ferramenta e a voz estão definidas pelo canal: não pergunte novamente; confirme somente disponibilidade e autorização do perfil/motor para o destino. Entregue kit manual, sem publicar, agendar ou enviar.

- **Voz:** leia [voz](referencias/voz.md) e um exemplo real antes de roteirizar. Siga a [produção bilíngue](referencias/direcao.md#produção-bilíngue).
- **Roteiro:** gancho no primeiro segundo, fala conversada, prova que avança a tese, humor seco. Fonte e direção fora da fala. Longo: pelo menos duas chamadas naturais, no momento adequado; não force like/inscrição. Short: normalmente corte do longo com CTA correspondente. O longo em PT-BR encerra a locução com **falou**; não force bordão no Short ou tradução literal em EN.
- **Embalagem:** longo com títulos e capas A/B, Short 9:16 só A. Título provocativo que parte de hipótese ou contradição genuína, assunto reconhecível no início e complementar à capa; jamais invente fatos. Confira vídeos reais do canal e diversifique ângulos. Use o [template de capa](referencias/thumbnail.md).

## Edição

A direção principal é motion design contínuo: [skill geral](../../skills/motion-design/SKILL.md) para ligar acontecimentos, traço, cor, profundidade e movimento. Motivos HQ (halftone, contornos, sombras, cel shading e letra de HQ) integram a ação em momentos escolhidos, nem o tempo todo nem nunca, sem páginas inteiras ou excesso decorativo. Escolha fontes e cores conforme leitura, narrativa e contraste. Cada plano mostra a prova ou tem função clara. Legendas são opcionais conforme necessidade. Efeitos, trilhas e sincronismo seguem [design de som](../../skills/design-de-som/SKILL.md).

- **Obra na tela:** o que é citado aparece. Material base: trechos de filmes, trailers, desenhos animados e jogos, personagens em PNG, imagens inteiras e HQs. Trechos entram sem o áudio deles; às vezes ao fundo, não o tempo todo nem em excesso, alternando com o resto em movimento. Não precisa cair na palavra exata, mas o vídeo no mudo tem de ser entendido pelas imagens, sem depender de legenda. Palavras na tela entram só em momentos pontuais.
- **Sem desenho genérico:** não criar fogo, bicho, ícone ou caixa sem relação com a obra ou com HQ.
- **Fontes de HQ:** com o sombreado típico de quadrinhos.
- **Caixa de HQ:** retângulo branco ou amarelo com sombra sólida deslocada atrás, em cel shading.
- **Fundo:** muda ao longo do vídeo, acompanhando o assunto; alterne cor sólida, cenário com o personagem em profundidade 2.5D e HQ.
- **Variedade:** não repita em sequência a mesma passagem (como entrar e sair de algo), a mesma arte do personagem ou a mesma estrutura de tela. Cards, texto digitado e linhas ligando elementos são opções.
- **3D:** cenários 3D são bem-vindos. Objeto 3D em destaque, muito pouco, integrado à cena e com motivo na fala; nunca um objeto chamativo surgindo do nada.
- **Acabamento:** explosões e efeitos usam cena real da obra ou acabamento alto (como Three.js) ou um desenho rico; nunca animação simplória desenhada por código.
- **Recursos de cinema:** em momento importante, fechar com barras pretas em cima e embaixo; zoom no rosto do personagem.
- **Sons:** efeitos e música de gravações reais, nada sintetizado, mesmo que a skill geral permita. Efeitos poucos, pontuais e claramente abaixo da voz, principalmente explosões.
- **Música:** sempre há trilha cinematográfica de fundo, gravada, instrumental (sem vozes) e livre de reivindicação (domínio público, CC0 ou licença que permita o uso; registre origem e licença). Muda por capítulo conforme o clima, como mais tensa nos momentos tensos, com fade. Acompanha sem ser o foco, discreta sob a voz.

Planeje por âncoras verificáveis e use o [fluxo integrado](../../skills/edicao-av/references/content-lab.md), seguindo o [modo e a prancha do fluxo geral](../../skills/video-longo/SKILL.md). Longo encerra com tela final 15–20 s, salvo orientação contrária; visual livre com espaço para dois vídeos relacionados e o ícone do canal. Short encerra com respiro breve suficiente para leitura da tela final.

## Nox e acervo

Nox é opcional quando ajuda a narrativa. Ao usá-lo, preserve silhueta, proporções, cores, olhos, roupa e acessórios: [PNG neutro](assets/brand/nox/Nox.png), [guia](assets/brand/nox/README.md), [poses](assets/brand/nox/poses/catalogo.json), [manifesto](assets/manifest.json) e [licenças](THIRD_PARTY_NOTICES.md). Novas poses exigem comparação visual e [character lock](../../skills/identidade-visual/scripts/character_lock.py) com --root na pasta deste canal. Consulte [formatos editoriais](referencias/formatos.md) e [referências observadas](referencias/base-referencias-diazverso.json) quando úteis, sem reproduzir identidades.

## Validação

Antes do render, execute [conferir.mjs](conferir.mjs) com JSON por stdin conforme [teste](conferir.test.mjs). Corrija bloqueios e resolva alertas; confira visualmente e por escuta os campos declarados. Para voz, identidade e ativos, use apenas o pacote deste canal.
