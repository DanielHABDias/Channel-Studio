---
name: edicao
description: "Use para montar ou ajustar a edição de um vídeo Diazverso no Content Lab: beats, cenas do kit, Nox, legenda, transições, som e prévias, com a narração já transcrita."
---

# Edição

O vídeo é uma composição em beats, não clipes colados. A **obra em tela cheia é a base**, com cortes por informação; o motion entra em ilhas de 3 a 10 s.

## Antes de começar

Ler [padrão de edição](references/padrao-de-edicao.md) (nível, som e fim) e [regras do kit](references/regras-do-kit.md) (obra, moldura, Nox, fundos). Só esses dois. O resto se abre por necessidade, na tabela do fim.

Conferir: roteiro aprovado, `large-v3` no áudio final, mídias abertas e o Nox importado.

## Montar um capítulo por vez

1. **Ler só o trecho:** `narration_transcript` com `offset` e `limit` do capítulo.
2. **Decupar.** Para cada ideia da fala, uma linha:

   | Fala e palavra-âncora | Função | O que se vê | Cena | Som |
   | --- | --- | --- | --- | --- |

   Função: prova, explicação, reação ou orientação. Se trocar a imagem por outra genérica não muda nada, a imagem está errada. Um período pode ter vários beats; 1,5 a 3 s é referência, não meta.
3. **Escolher cenas:** `motion_kit` sem parâmetros é o índice. Pedir só as escolhidas em `cenas`, no máximo três ou quatro novas por capítulo.
4. **Gravar** os beats do capítulo com `motion_plan_set`, em ordem e contíguos, na revisão atual.
5. **Ver:** `motion_preview` só desses beats e abrir os PNG. Onde há movimento importante, a prévia por cena.
6. **Corrigir um achado por vez** e rever o beat e os vizinhos.
7. Só então o próximo capítulo.

`motion_plan_auto` serve de rascunho, nunca de entrega.

## Escolha rápida

| Momento | Cena |
| --- | --- |
| Prova | `evidencia` (`cheia: true` é a base), `pagina`, `comparacao` |
| Gancho | imagem forte da obra ou `titulo` |
| Opinião, dúvida, piada | `aparte` com o Nox |
| Dado, princípio, aplicação | `numero`, `formula`, `lista` |
| Respiro, payoff | `frase`, plano sustentado |
| Fim | `cta` com `titulo: "DIAZVERSO"`, depois `telafinal` |

Passagem: `fluida` na mesma cena; `empurrar` entre tipos diferentes; `janela` no gancho; `glitch` em erro ou virada; `corte` com `flash` só como golpe.

```json
{ "id": "b001", "scene": "evidencia", "at": 12.4, "duration": 2.6,
  "props": { "midia": "media:<id>", "cheia": true, "rotulo": "BATMAN #1 (1940)" },
  "sfx": [{ "name": "camera", "at": 0, "volume": 0.4 }], "legenda": false }
```

## O que separa um vídeo bom de um cheio de efeito

- Um foco por beat. A prova fica legível até o fim da palavra que a cita.
- Contraste de ritmo: depois de cortes rápidos, um plano que respira.
- Efeito, som e movimento só quando algo acontece.
- Repetir composição para dar continuidade; mudar quando muda a ideia.
- A abertura prova a promessa em 30 s.

## Dinâmico sem picotar

- **Desenhar a energia do capítulo antes dos beats:** sobe, golpe, respira. Dois capítulos seguidos não têm o mesmo desenho.
- **Cortar na ação**, no olhar ou na palavra, não no relógio. Som da cena seguinte pode entrar antes da imagem.
- **Um momento por capítulo** que ninguém espera: silêncio, plano parado, volta de uma imagem com outro sentido, piada visual sem fala.
- Efeito repetido perde força: a mesma transição chamativa, no máximo duas vezes por vídeo.
- Variar a abertura em relação aos últimos vídeos.

## Abrir só quando precisar

| Dúvida | Referência |
| --- | --- |
| Estrutura do vídeo por bloco | [receitas](references/receitas.md) |
| Foco, luz, câmera, corte | [direção audiovisual](references/direcao-audiovisual.md) |
| Confronto, ranking, capítulo, cartaz, luz, 3D | [cenas de destaque](references/cenas-de-destaque.md) |
| Investigação, vínculo, memória, linha do tempo | [cenas narrativas](references/cenas-narrativas.md) |
| Encaixes, comparação alinhada, anotações | [montagens 2D](references/montagens-2d.md) |
| Duração e direção das passagens | [transições](references/transicoes-e-movimento.md) |
| Caixinhas, fala flutuante, tradução do inglês | [extras](references/extras.md) |
| Qual pose do Nox, ou pose nova | [poses](references/poses.md) |
| Qual efeito e em que quadro | [som](references/som.md) |
| Trilha, troca de faixa, fades, mix | [música](references/musica.md) |
| Direção e tratamento da voz | [narração](references/narracao.md) |
| Mínimo visual, legenda e tipografia | [padrão visual](references/padrao-visual.md) |
| Ritmo de FALL, RunnyIA e Um Nerd | [linguagem](references/linguagem.md) e [Reels](references/estilos-reels.md) |

## Entregar

Beats por capítulo, prévias abertas, lacunas de mídia e o que falta ouvir. Antes do render, a skill `revisao`.
