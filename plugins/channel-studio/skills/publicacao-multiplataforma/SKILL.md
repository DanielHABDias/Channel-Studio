---
name: publicacao-multiplataforma
description: "Empacotar entregas finais autorizadas."
argument-hint: "[versão, destino e ação]"
disable-model-invocation: true
---

# Empacotar entregas finais autorizadas

Aplique o [escopo](../../ESCOPO.md) ao pedido recebido em $ARGUMENTS. Se faltar algum dado, use o contexto confirmado e esclareça apenas lacunas que impeçam avançar.

gestor-de-publicacao verifica a [revisão de publicação](../revisao-de-publicacao/SKILL.md) da mesma versão. Invocar o comando por si só não autoriza envio. Se o canal prevê entrega manual, encerre no pacote.

Associe versão aprovada, vídeo, capa, legendas, créditos e metadados por destino. Confira requisitos atuais, checksums e revisão. Devolva campos ausentes ao responsável. Gere índice e pare na entrega por padrão. Para ação autorizada confirme conta, visibilidade, fuso, horário e duplicatas, registrando recibo real.

Ferramentas locais opcionais para entradas compatíveis — [approval_gate.py](scripts/approval_gate.py). Confira o contrato e os argumentos no script antes de usar. Não converta o projeto inteiro para uma checagem.
