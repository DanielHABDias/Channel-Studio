---
name: video-longo
description: "Criar vídeo do tema à entrega, em revisão normal ou modo automático explícito."
argument-hint: "[canal, tema ou objetivo, modo opcional]"
---

# Da hipótese de clique à entrega

Aplique o [escopo](../../ESCOPO.md) ao pedido recebido em $ARGUMENTS; coordenador usa [roteamento](../../ROTEAMENTO.md) e este fluxo. Links técnicos são para o especialista, que registra só o delta na ficha de [packaging](../packaging/SKILL.md).

## Modo de produção (vale também para Shorts e lotes)
- **Normal (padrão):** cada PAUSA CRIATIVA exige confirmação da versão pelo usuário. Pule decisões já resolvidas. Não trate silêncio como aprovação.
- **Automático:** só quando o usuário pedir produção automática/completa sem pausas de aprovação. A IA escolhe as decisões criativas fundamentadas no canal, público, evidências e objetivo, revisa e corrige com os especialistas e segue sem pausas criativas. Não simule consentimento humano: registre decisões autônomas e evidências das revisões da versão corrente.
- Em ambos, respeite canal, escopo, permissões, direitos, voz autorizada, limites técnicos e bloqueios humanos indispensáveis. Não publique/agende sem autorização específica. Execute apenas a entrega pedida.
- Com Content Lab no automático, antes da fila pergunte **uma vez por lote** se deve desligar o PC ao concluir. Aproveite resposta já explícita. Sem sim, não arme desligamento; não espere para produzir. O acionamento só ocorre após enfileirar todo o lote, conforme [integração](../edicao-av/references/content-lab.md). Registre o modo e a escolha no projeto/handoff; preserve-os na retomada, salvo mudança explícita.

## Pontos de intervenção
1. **PAUSA DO USUÁRIO — escolher tema (criativa, só no normal).** Se já escolhido, prossiga. Senão, estrategista-de-temas apresenta opções com pergunta, público, evidência e oportunidade; no automático seleciona a melhor fundamentada.
2. **PAUSA DO USUÁRIO — aprovar embalagem conjunta (criativa, só no normal).** Antes de escrever, especialistas de títulos e thumbnails definem título/capa, promessa, contribuição de cada superfície e prova. Preserve variantes válidas. Acione diretor-de-identidade-visual só para criar/alterar guia.
3. **ETAPA AUTOMÁTICA — pesquisar, escrever e revisar.** Pesquisador reúne fontes, roteirista desenvolve, checador-de-fatos verifica e revisor-de-roteiro avalia. Corrija achados e confira a mesma versão. **PAUSA CRIATIVA** — roteiro revisado, só no normal.
4. **ETAPA AUTOMÁTICA — aplicar a voz do contexto.** Use [narração](../narracao/SKILL.md). Se faltar definição, esclareça a lacuna indispensável.
   - Voz humana sem tomada: peça a gravação da versão e aguarde; confira, transcreva e sincronize sem voltar à pauta.
   - Sintética: use provedor e configuração já autorizados, compatíveis com o destino. Informe bloqueio se faltar acesso/autorização. Com Content Lab planeje síntese em blocos e sincronia por fala sem aguardar áudio para planejar.
   - Sem locução ou áudio válido reutilizável: prossiga.
5. **ETAPA AUTOMÁTICA — compor e preparar prévia.** Especialistas de mídia, som e edição trabalham em paralelo quando independentes. Prepare a versão real, recursos autorizados, código livre, áudio e âncoras conforme a [integração Content Lab](../edicao-av/references/content-lab.md) ou o renderer escolhido. O editor entrega a [amostra em movimento](../edicao-av/SKILL.md#antes-do-vídeo-inteiro) e gera [quadros reais](../edicao-av/SKILL.md#prancha-de-revisão) antes do render completo no normal; no automático use prévias internas disponíveis conforme o motor.
6. **PAUSA CRIATIVA — prancha, só no normal.** Mostre amostra e imagens numeradas por quadro/cena/tempo da versão e aguarde aprovação de ambas. Se houver correções por número, revise a composição e regenere a prancha; não renderize a versão completa até aprovar a prancha vigente. No automático, a IA revisa a direção sem solicitar aprovação; fila integral do Lab não exige retomada por mera prévia.
7. **ETAPA AUTOMÁTICA — renderizar e revisar.** Retome a edição aprovada no normal; no automático, fila integral. Com o corte real, na retomada se preciso, especialistas de descrição/tags conferem metadados e capítulos; revisores audiovisual e de publicação conferem arquivo, promessa, pacote e destino. Corrija e reteste apenas falhas/dependências atingidas.
8. **PAUSA CRIATIVA — aprovação final, só no normal.** Apresente vídeo revisado, versão, embalagem e metadados. Gestor-de-publicacao reúne a [entrega](../publicacao-multiplataforma/SKILL.md) após decisão humana no normal ou revisão interna concluída no automático.

## Retomada e exceções
Em lote, agrupe papéis conforme escopo; registre por item modo, etapa, versão, decisão, jobId e evidência de cada item. Envie projetos prontos em ordem; fila serial segue sem IA aguardando. Se pesquisa mudar promessa ou correção alterar roteiro, reabra apenas decisões atingidas. Se mudar a composição, invalide a prancha e a aprovação correspondente. Resolva bloqueios antes de avançar.

O [seletor](scripts/etapa.mjs) usa evidências atuais: true só com prova; modo automático registrado como `modo:automatico` com `temaDefinido`, `embalagemRevisada` (não falsas aprovações). Use IDs/fingerprint da prancha e composição, estado/nextAction reais, compatibilidade e disponibilidade do motor. Para render, faixas, pacote e aprovação final use as [evidências por versão](references/evidencias.md); reconcilie estados legados com os arquivos reais. O seletor não concede permissões.

## Histórias animadas
Use o mesmo fluxo: desejo, obstáculo, consequência e dilema sem revelar desfecho. Antes do acabamento, teste storyboard/animatic e atuação com áudio guia. Preserve o tipo de roteiro/narração. O editor mantém atuação, câmera e montagem na mesma linha do tempo. Abra [edição](../edicao-av/SKILL.md) e escolha técnica pertinente, definida pelo projeto, validando primeiro um plano crítico com os recursos reais. Para vertical use [shorts](../shorts/SKILL.md).
