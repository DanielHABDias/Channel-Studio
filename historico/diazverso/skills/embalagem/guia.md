---
name: embalagem
description: "Use para criar, comparar ou ajustar título, thumbnail e promessa do gancho de um vídeo longo (A/B) ou Short (só A) do Diazverso."
---

# Título e thumbnail

A embalagem vem antes do roteiro: ela define a promessa, e o vídeo existe para cumpri-la. Longo: A e B com **argumentos diferentes**, não sinônimos. Short: só A, 9:16.

## Título

1. Ler tese, público e o que o vídeo entrega. Escrever a promessa em uma frase; título e thumbnail apontam para ela sem responder.
2. Olhar os últimos 5 a 10 longos do canal, para não repetir o pacote por inércia. Procurar precedentes com a [pesquisa comparativa](../pesquisa/references/pautas-comparativas.md).
3. Gerar pelo menos 10 títulos variando o [ângulo](references/angulos-de-titulo.md). O canal toma posição e provoca.
4. Filtrar:
   - até ~60 caracteres, com o essencial nos primeiros 40;
   - personagem, obra ou equipe no começo, quando couber;
   - esconder uma variável, não o assunto;
   - Busca pede consulta clara; Home e Sugeridos pedem conflito que se entende sem contexto;
   - linguagem falada, com duas ou três palavras em MAIÚSCULAS ("VENOM ficou FAMOSO demais para ser VILÃO"), nunca o título todo. Risada no fim vale para zoar o personagem;
   - nada que a pesquisa não sustente. Acusação grave exige tese à altura.
5. Para cada finalista, a primeira frase do gancho, que confirma o clique.
6. Gravar `titleA` e `titleB` (Short: `titleB` vazio) e dizer qual testar primeiro. O teste do YouTube compara tempo de exibição; não trocar título ou arte durante um teste sem autorização.

## Thumbnail

1. Uma tensão visual que o roteiro responde. Um foco, rosto ou ação forte. Mostra o que o título não diz.
2. Escolher entre os três [modelos](references/modelos-de-thumbnail.md): `SCENIC_TYPE`, `LAYERED_OUTLINE` ou `HQ_CAPTION_BOXES`. A e B são espaços, não modelos.
3. Texto: uma palavra no cenográfico; até quatro no contorno; caixinhas conforme o modelo. Não repetir o título.
4. Arte de quadrinho ou desenho com emoção clara; live-action só a pedido. Fonte e direitos registrados.
5. Nox só quando ajuda: canto, olhando para dentro, com espanto, cabeça e no máximo mãos.
6. Gerar com `thumbnails_generate`, `style: "kit"`. Em revisão, enviar **só a variante pedida** e preservar a aprovada.
7. Abrir a arte e a prévia pequena. Em 160 px e borrada, assunto, expressão e palavra sobrevivem? Sem o texto, a imagem ainda diz algo?
8. Conferir o vínculo em `creative.packaging.thumbnailVariants`. Arquivos: `TH_0001_A` e `TH_0001_B`; Short, `TH_0001`.

## Conferência

| Pergunta | Se não |
| --- | --- |
| Dá para entender em 1 segundo, no celular? | Entidade no começo, menos palavras |
| Há uma pergunta que só o vídeo responde? | Reescrever com tensão |
| O vídeo entrega isso? | Mudar o título, não o vídeo |
| Título e arte se completam? | Mudar o texto da arte |

Nunca prever CTR. Validação por arquivo (briefing em JSON, hash e dimensões), quando o Drive ou o gate pedirem: [conferência da arte](references/conferencia-da-arte.md).
