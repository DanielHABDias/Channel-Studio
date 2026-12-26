---
name: analise-de-referencias
description: "Decompor vídeo de referência com timecodes."
argument-hint: "[fonte e pergunta]"
---

# Decompor vídeo de referência com timecodes

Aplique o [escopo](../../ESCOPO.md) ao pedido recebido em $ARGUMENTS. Se faltar algum dado, use o contexto confirmado e esclareça apenas lacunas que impeçam avançar.

analista-de-referencias delimita a pergunta e a amostra antes da extração.

Execute o procedimento de amostragem abaixo. Por intervalo relacione fala, virada narrativa, escala, tipografia, corte, movimento, desenho sonoro e função. Diferencie medição de inferência. Proponha um princípio e uma cena original para testá-lo, sem copiar nem atribuir causalidade. Só atualize o guia a pedido.

## Evidência local
Com vídeo local autorizado e setup video, execute python3 "${CLAUDE_PLUGIN_ROOT}/scripts/amostra.py" arquivo.mp4 pasta-cache. Leia manifesto.json e folha.jpg em ordem de leitura, cruzando índices com segundos. A folha usa intervalos regulares e os cortes são candidatos por mudança visual. Confirme trechos com ffmpeg -ss SEGUNDOS -i arquivo.mp4 -t 2 -vf fps=4 quadro-%03d.png em pasta vazia. Verifique keyframes com ffprobe -select_streams v:0 -skip_frame nokey -show_frames -show_entries frame=best_effort_timestamp_time arquivo.mp4 quando útil. Para áudio autorizado use ffmpeg -i arquivo.mp4 -vn -ac 1 -ar 16000 voz.wav e legendas existentes ou Whisper local. OCR pontual em cartões, sem enviar todos os frames. Registre limitações, inclusive cortes suaves e silêncio.
