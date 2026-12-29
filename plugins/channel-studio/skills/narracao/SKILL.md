---
name: narracao
description: "Dirigir gravação ou voz sintética."
---

# Dirigir gravação ou voz sintética

Aplique o [escopo](../../ESCOPO.md) ao pedido.

Marque intenção, respirações, ênfase e pronúncias no idioma escolhido. Confira consentimento da voz, licença do motor/perfil e destino de uso. Prefira naturalidade: pontuação, ritmo e pausas; evite reações exageradas e mudanças de timbre. Compare leituras curtas quando necessário, registre perfil e parâmetros validados.

Se o Content Lab for escolhido, use [integração](../edicao-av/references/content-lab.md) e `contentlab:operar`. Prepare narração revisada em blocos curtos no idioma do vídeo. Se o canal definir master e dublagens, preserve o master visual e adapte semanticamente as vozes por janelas de fala verificadas. Para o pipeline, confirme perfil/motor autorizado e deixe síntese, montagem WAV e alinhamento pelo Whisper na fila; devolva ID e estado ao coordenador. Não exija transcrição antes de o editor planejar pelas falas, nem registre áudio não gerado como pronto. Para produção publicada use motor e perfil com direitos compatíveis; testes privados não autorizam publicação. Se outro fluxo for escolhido, entregue o áudio final verificado e sua transcrição alinhada antes da edição por tempo absoluto.
