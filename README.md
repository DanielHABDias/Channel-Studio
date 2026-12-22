# Diazverso

Plugin do canal Diazverso para Claude: pesquisa, embalagem, roteiro, mídia, edição, revisão, Shorts e posts. A produção acontece no [Content Lab](https://github.com/DanielHABDias/ContentLab), que tem o próprio plugin.

## Instalar

```bash
claude plugin marketplace add DanielHABDias/DiazVerso-Plugin
claude plugin install diazverso@diazverso
```

Instale também o plugin `contentlab`, que liga o app ao Claude.

## Usar

Peça em linguagem comum: "vamos criar um vídeo sobre o Knull", "ajusta só a thumbnail B", "revisa a edição do VD_0012". A skill [diazverso](skills/diazverso/SKILL.md) tem as regras do canal e diz qual outra abrir.

**Comandos com fluxo definido.** Cada um para nos pontos de decisão e espera você escolher:

| Comando | Fluxo |
| --- | --- |
| `/diazverso:criar-video [tema]` | Temas, tese, títulos, roteiro, mídia, narração, edição, render |
| `/diazverso:criar-short [origem]` | Trechos ou tema, título, edição vertical, render |
| `/diazverso:continuar [ID]` | Retomar da etapa em que parou |

| Skill | Para |
| --- | --- |
| `diazverso` | Regras do canal e rota |
| `producao` | Início, retomada, render, entrega, Drive, métricas |
| `pesquisa` | Pauta, tese e fontes |
| `embalagem` | Título e thumbnail |
| `roteiro` | Longo e Short |
| `midia` | Cenas, imagens, trilha e direitos |
| `edicao` | Beats, cenas, Nox, som e legenda |
| `revisao` | Roteiro, embalagem e edição |
| `shorts` | Cortes e Shorts do zero |
| `posts` | Posts 1:1 |

Agentes: `pesquisador`, `midia`, `editor` (um capítulo por vez) e `revisor` (só leitura).

## Regras travadas

Um gancho confere as chamadas ao Content Lab. **Recusa:** roteiro que não termina em "falou", fonte citada na fala, Short com título B, longo sem B, render sem Nox, sem trilha ou sem tela final de 15 a 20 s. **Pergunta a você:** poucas chamadas ou número diferente de cenas com som original. `DIAZVERSO_REGRAS=0` desliga, para usar o app em outro canal.

## Requisitos

Content Lab, Python 3 e FFmpeg. Google Drive, Docs e Sheets são opcionais. O plugin nunca publica nem agenda vídeos.

[Licenças e atribuições](THIRD_PARTY_NOTICES.md)
