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

**Pedido explícito de análise quadro a quadro:** confirme acesso ao vídeo completo autorizado e espaço/custo local; extraia com o mesmo comando acrescido de `--todos-quadros` para obter imagens na ordem de decodificação, índice e PTS do primeiro stream, sem impor FPS. A extração não é inspeção: percorra em lotes todas as imagens e associe observações por intervalo a reprodução contínua na velocidade original, com enquadramento/foco, continuidade e mudança de estado. Registre total decodificado e total inspecionado; se a sessão não alcançar todos, diga quantos faltam e retome pelo índice. A folha de 12 quadros continua sendo triagem, nunca prova de análise integral.
