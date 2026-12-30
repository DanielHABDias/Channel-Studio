---
name: narracao
description: "Dirigir gravação ou voz sintética."
---

# Dirigir gravação ou voz sintética

Aplique o [escopo](../../ESCOPO.md) ao pedido. Leia roteiro aprovado, público, idioma, autorização do perfil e tipo registrado antes de preparar a voz. Leia **integralmente** a referência aplicável à atuação (história, informativo/lista ou técnico); em híbrido, leia apenas as pertinentes a cada bloco. Se tipo não registrado em pedido direto, identifique pela intenção e registre.

| Tipo | Direção obrigatória |
|---|---|
| História narrada/dramatizada | [Voz narrativa](references/historias.md) |
| Informativo, análise, curiosidade editorial, lista/ranking | [Voz editorial](references/analise.md) |
| Técnico: explicação curiosa ou tutorial | [Voz técnica](references/tecnicos.md) |

Não transforme um tipo de vídeo no outro. Narração aplica o roteiro; mudanças de conteúdo retornam ao roteirista e preservam a aprovação vigente.

Marque intenção, respirações, ênfase e pronúncias no idioma escolhido. Confira consentimento da voz, licença do motor/perfil e destino de uso. Prefira naturalidade: pontuação, ritmo e pausas; evite reações exageradas e mudanças de timbre. Compare leituras curtas quando necessário, registre perfil e parâmetros validados.

Se o Content Lab for escolhido, use [integração](../edicao-av/references/content-lab.md) e `contentlab:operar`. Prepare narração revisada em blocos curtos no idioma do vídeo. Se o canal definir master e dublagens, preserve o master visual e adapte semanticamente as vozes por janelas de fala verificadas. Para o pipeline, confirme perfil/motor autorizado e deixe síntese, montagem WAV e alinhamento pelo Whisper na fila; devolva ID e estado ao coordenador. Não exija transcrição antes de o editor planejar pelas falas, nem registre áudio não gerado como pronto. Para produção publicada use motor e perfil com direitos compatíveis; testes privados não autorizam publicação. Se outro fluxo for escolhido, entregue o áudio final verificado e sua transcrição alinhada antes da edição por tempo absoluto.
