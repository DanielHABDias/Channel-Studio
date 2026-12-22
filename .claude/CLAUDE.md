# Diazverso-Plugin

Plugin do canal: regras editoriais, skills, agentes, Nox e sons. O código do app e do kit de motion fica no repositório ContentLab.

- Trabalhar na `main`, sem branch. Commit só dos arquivos da tarefa, depois push. Sem force-push.
- As regras gerais do canal ficam **só** em `skills/diazverso/SKILL.md`. Uma decisão, um lugar.
- `SKILL.md` com até 6.000 caracteres e `description` com até 260. Detalhe vai para `references/`, com a indicação de quando abrir.
- Skill nova só com resultado próprio. Entra na tabela de `skills/diazverso/SKILL.md`.
- Escrever o estado atual. Sem data, changelog ou "antes era assim".
- Nome de cena, prop e som vem do `motion_kit`. Não copiar o catálogo para cá.
- Regra ou contagem sobre o Content Lab: conferir no código antes de escrever.
- Pose ou som novo: arquivo, `assets/manifest.json` e, para pose, `assets/brand/nox/poses/catalogo.json`.
- Depois de mudar: subir a versão em `.claude-plugin/plugin.json`, rodar `python3 scripts/validar.py` e, após o push, `claude plugin marketplace update diazverso && claude plugin update diazverso@diazverso`.
- O que falta conferir com áudio, vídeo ou decisão do criador: `docs/pendencias.md`.
- Comando novo: skill com `disable-model-invocation: true`, tabela de etapas com **PARAR** nas decisões. Regra que dá para conferir por código vai em `hooks/regras.mjs`, com teste (`node --test hooks/regras.test.mjs`).
