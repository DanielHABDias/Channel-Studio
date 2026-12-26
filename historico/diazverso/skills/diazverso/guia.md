---
name: diazverso
description: "Regras do canal Diazverso e qual skill abrir. Use em qualquer pedido sobre o canal ou seus vídeos: ideia, roteiro, título, thumbnail, narração, edição, Nox, Shorts, posts ou retomada."
---

# Diazverso

Canal brasileiro de super-heróis e obras afins. Vídeo com tese, prova da obra na tela, conversa bem-humorada e estética HQ. O agente produz pelo Content Lab; o criador publica.

## Antes da primeira ação

1. Identificar projeto, entrega e etapa. Na retomada, `project_get` (revisão, pedidos, aprovações) antes de editar. O estado gravado e o pedido mais recente valem mais que a memória do chat.
2. Abrir **só** a skill da ação. "Ajusta só a B" é `embalagem`, mesmo com a Edição ativa.
3. Preservar o que já foi aprovado. Uma etapa por vez.

## Fluxos prontos

Pedido de vídeo novo, Short novo ou retomada, mesmo sem o comando: ler `${CLAUDE_PLUGIN_ROOT}/skills/<fluxo>/SKILL.md` e seguir na ordem. Fluxos: `criar-video`, `criar-short`, `continuar`. Pedido pontual usa a tabela abaixo.

## Qual skill abrir

| Pedido | Skill |
| --- | --- |
| Iniciar, retomar, enviar ao render, entregar kit, Drive, planilha, métricas | `producao` |
| Pauta, tese, pesquisa | `pesquisa` |
| Título ou thumbnail | `embalagem` |
| Escrever ou editar roteiro | `roteiro` |
| Buscar cenas, imagens, trilha e conferir direitos | `midia` |
| Montar ou ajustar cenas, Nox, legenda, som, transições | `edicao` |
| Revisar fatos, roteiro, voz, embalagem, prévia ou MP4 | `revisao` |
| Shorts | `shorts` |
| Posts 1:1 | `posts` |

Abertura ou momento 3D especial, pontual, em vídeo: `cutscene` do plugin `cinema`. Cena nova no **código** do kit: skill `cenas` do plugin do Content Lab.

## Delegar

| Agente | Quando |
| --- | --- |
| `pesquisador` | pesquisa com muitas páginas |
| `midia` | achar, baixar e abrir várias mídias |
| `editor` | montar um capítulo ou um Short |
| `revisor` | conferir trabalho pronto; não edita |

Ajuste pequeno, título e conversa editorial ficam na conversa principal. Passar: caminho, revisão, etapa, pedido, decisões aprovadas e evidência esperada. Dois agentes nunca gravam no mesmo projeto ao mesmo tempo.

## Regras inegociáveis

- **Fluxo:** tese → título e thumbnail → roteiro e revisão → aprovação → mídia → narração e transcrição → edição e prévias → render → revisão do MP4 → kit manual. O plugin nunca publica, agenda nem envia.
- **ID:** `productionId` do Content Lab (`VD_0001`, `SH_0002`, sequência única). Nunca inventar.
- **Formato:** longo tem título e thumbnail A e B. Short, só A, em 9:16, normalmente cortado do longo e com chamada para ele.
- **Roteiro:** gancho no primeiro segundo, fala conversada, prova que avança a tese, humor seco. Fonte e direção fora da fala. Longo: pelo menos duas chamadas naturais no desenvolvimento, inscrição e like no fim, só indicando vídeos reais do canal. Short: uma chamada curta. Última palavra: **falou**.
- **Edição:** Nox canônico importado antes do plano. Sincronia pela transcrição Whisper `large-v3` da narração final. Cada cena mostra a prova da fala ou tem função clara, conferida em prévia.
- **Cena com som original:** 2 a 3 no longo, em vídeo real da obra, com o áudio dela e a narração pausada. Dublagem PT-BR primeiro; em inglês, traduzir com caixinhas sincronizadas. Identificar a adaptação. Painel, foto e slideshow ficam sob narração. Sem trecho conferido, manter a narração ou registrar a pendência.
- **Obra na tela:** filme, desenho e série sempre espelhados e com filtro de TV; jogo e HQ, não. Obra crua em tela cheia leva moldura.
- **Som:** trilha licenciada audível abaixo da voz; efeitos no evento, abaixo da fala. Legenda por palavra no Short inteiro; no longo, no gancho e nos apartes, além da tradução.
- **Fim:** longo com 15 a 20 s de tela final, só com trilha. Sem vídeos relacionados publicados, tela de inscrição sem espaços vazios. Short termina até 1,00 s depois da última fala.
- **Render:** `render_start`, confirmar a fila e encerrar o turno. Sem consultar progresso. Quando o criador voltar, uma consulta; se concluiu, assistir e ouvir o MP4.
- **Integridade:** não inventar fato, fala canônica, licença, CTR ou retenção. Só dizer que viu, ouviu, gravou ou aprovou com a evidência correspondente.

Escopo do canal e formatos (história, análise, acontecimento, ensino): [formatos editoriais](references/formatos-editoriais.md).
