---
name: criar-video
description: "Fluxo: criar um vídeo longo do Diazverso, da escolha do tema até a entrega."
argument-hint: "[tema, opcional]"
disable-model-invocation: true
---

# Criar vídeo: $ARGUMENTS

Antes: ler `${CLAUDE_PLUGIN_ROOT}/skills/diazverso/SKILL.md` (regras do canal). Seguir a tabela **na ordem**. **PARAR** quer dizer mostrar o resultado, perguntar com opções clicáveis e encerrar o turno. Nunca pular, juntar etapas ou escolher pelo criador.

| # | Quem | Faz | Termina com |
| --- | --- | --- | --- |
| 1 | agente `pesquisador` | 4 pautas: tema, tese em uma frase, por que agora, risco. Com tema dado, 3 ângulos dele | **PARAR:** qual tema |
| 2 | agente `pesquisador` | Fundamentar o escolhido: provas, contraponto, fontes | **PARAR:** tese e promessa |
| 3 | conversa | `contentlab_status`, `project_create` (`long`, `review`), `contentlab_open`, gravar a ideia | Projeto com ID |
| 4 | conversa, skill `embalagem` | 10 títulos, mostrar os 4 melhores com a ideia de thumbnail | **PARAR:** qual é A e qual é B |
| 5 | conversa, skill `roteiro` | Escrever e gravar em capítulos | Roteiro no app |
| 6 | agente `revisor` | Fatos, estrutura, voz e cara de IA. A conversa corrige o que for confirmado | **PARAR:** roteiro aprovado |
| 7 | agente `midia` | Achar, abrir e importar por capítulo. A conversa importa o Nox e a trilha | **PARAR:** lacunas e thumbnails A e B |
| 8 | conversa, skill `producao` | Perguntar quem narra, recomendando a gravação dele. Gravar ou gerar, montar, transcrever, conferir | **PARAR:** narração aprovada |
| 9 | agente `editor` | Só o capítulo 1 | **PARAR:** o estilo está certo? |
| 10 | agente `editor`, um por capítulo, em sequência | O resto, com o que foi dito na etapa 9 | Plano completo |
| 11 | agente `revisor` | Edição inteira, por cena, e cara de IA contra os últimos 5. Corrigir e rever só o achado | **PARAR:** liberar o render |
| 12 | conversa | `render_start`, avisar e encerrar o turno | Fila confirmada |
| 13 | conversa, quando ele voltar | Conferir o MP4, descrição, capítulos e kit (skill `producao`) | Entrega |

## Regras do fluxo

- **Uma skill por etapa**, aberta só ao chegar nela. O agente já traz a dele.
- **O estado mora no app.** Etapa aprovada grava antes de seguir. Nada fica só na conversa.
- **Aprovação:** `stage_wait_decision` ou resposta dele no chat. Silêncio não aprova.
- **"Faz tudo":** as paradas 1, 4 e 6 continuam; as outras viram resumo de uma linha.
- **Conversa longa:** ao fim das etapas 6 e 8, sugerir abrir uma conversa nova com `/diazverso:continuar`.
- Pediu para voltar: voltar à etapa e avisar o que será refeito.
- Bloqueio do gancho de regras: corrigir o que ele aponta, sem contornar.
