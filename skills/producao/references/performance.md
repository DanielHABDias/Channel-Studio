# Diagnóstico de performance

Métricas informam testes; não provam causa nem garantem sucesso. Usar só dados reais e autorizados do próprio canal.

## Ordem do diagnóstico

1. **Demanda:** o assunto tem procura ou interesse plausível na janela?
2. **Distribuição:** impressões e CTR por superfície (Página inicial, Sugeridos, Pesquisa, Externo), separadas e na mesma idade do vídeo.
3. **Embalagem:** título e thumbnail contra a promessa real do vídeo.
4. **Promessa e gancho:** retenção inicial, quando a primeira prova chega.
5. **Corpo:** duração média, porcentagem vista, picos e quedas, com o trecho conferido antes de atribuir causa.

## Regras de leitura

- Comparar com a **mediana do próprio canal**, no mesmo formato e na mesma idade. Nunca misturar Shorts, Reels e longos, nem plataformas.
- Declarar amostra e confiança (alta, média ou baixa). Poucas impressões são hipótese, não diagnóstico; não trocar a thumbnail por ansiedade.
- Separar, quando houver: visualizações intencionais, pessoas únicas, espectadores novos e recorrentes.
- Cada achado vira **observação e amostra → hipóteses concorrentes → trecho ou embalagem a conferir → um ajuste testável e o sinal esperado**. Mudar uma coisa por vez; várias mudanças juntas são pista, não causa.
- Cada achado volta para títulos, thumbnail ou roteiro como hipótese do próximo vídeo.

## Utilitário

`../scripts/analyze_metrics.py` aceita, além dos agregados, `format` (`long` ou `short`), `age_days`, `surfaces` (impressões e CTR por superfície) e `controls` (vídeos do mesmo canal e formato). Devolve mediana dos controles e razão, nunca causa, e recusa controles de formato diferente do vídeo analisado.

## Ler os dados

Depois da publicação manual, `../scripts/analyze_metrics.py` resume métricas agregadas reais com fonte, período e ID; não interpreta curva nem separa superfícies sozinho. Para diagnóstico, obter dados autorizados do próprio canal, com formato, duração, idade, período, impressões e superfície de tráfego (Página inicial, Sugeridos, Pesquisa, conforme disponível). Separar alcance/embalagem (impressões e CTR por superfície, quando aplicável) de consumo (retenção inicial, duração média, porcentagem vista, picos/quedas). Não misturar longos, Shorts ou métricas de outras plataformas.

Para cada achado, registrar **observação e amostra** → **hipóteses concorrentes** → **trecho/embalagem a conferir** → **um ajuste testável e sinal esperado**. Ex.: queda no início pode envolver promessa, origem do tráfego ou demora da primeira prova; consultar o trecho e contexto antes de atribuí-la à narração. Picos podem representar interesse ou dificuldade de compreensão; não inferir motivação pelo gráfico. Comparar idades, formatos e superfícies compatíveis, explicitar denominador pequeno ou dado ausente; sem dados, marcar hipótese, não diagnóstico. Não calcular métricas não suportadas pelo utilitário nem prometer resultado. Encaminhar problema textual para [revisão estrutural](../../revisao/references/estrutura.md); alteração editorial ou registro de ideia requer o gate apropriado.
