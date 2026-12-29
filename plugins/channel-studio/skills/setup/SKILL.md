---
name: setup
description: "Preparar ambiente local ou diagnosticar troca de computador conforme a tarefa."
---

# Setup
Defina o perfil antes de instalar. Use Python 3.10+ (py -3 no Windows ou python3 em Linux/macOS) e execute ${CLAUDE_PLUGIN_ROOT}/scripts/doctor.py com argumentos separados entre video, web, voz e 3d. Sem argumentos verifica espaço, plataforma e CPU. Para vídeo confira também ffmpeg -encoders e ffmpeg -filters para codecs, scale, tile e select. Teste leitura e escrita no cache do projeto e estime margem por duração e resolução.

Para web confira package.json, lock e npm ls --depth=0 apenas para pacotes usados (remotion, three, playwright ou HyperFrames conforme projeto), navegador e render de um frame. Para 3D valide GPU e Blender ou instalação autorizada do Roblox Studio e acesso ao projeto no sistema suportado. Para voz prefira legenda autorizada e verifique modelo local antes de baixar pesos. Confira fontes, imagens e licenças pertinentes.

Se o usuário escolheu Content Lab, siga o [diagnóstico da integração](../edicao-av/references/content-lab.md) e a skill do plugin disponível. Diagnostique MCP, versão, fila e dependências pertinentes ao projeto; não exija outra stack de render sem necessidade.

Resolva dependências ausentes dentro da autorização com distribuição oficial verificada, versões compatíveis e ambiente isolado. Inspecione scripts antes da instalação, evite alteração global, repita diagnóstico e teste curto. Reporte versões, bloqueios e alternativas reais.
