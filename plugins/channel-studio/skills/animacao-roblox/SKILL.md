---
name: animacao-roblox
description: "Criar animação narrativa 3D com personagens originais de estética Roblox-like ou animar rigs no Roblox Studio autorizado."
---

# Animação Roblox-like e Roblox Studio
Aplique o [escopo](../../ESCOPO.md) e leia [animação 3D](../animacao-3d/SKILL.md) antes do código. **Escolha pela entrega:**
- **Vídeo 3D original de estética Roblox-like**: linguagem visual em blocos suavemente arredondados, rig de articulações, faces e atuação expressivas. É possível produzir com Three.js, Blender, Remotion ou uma composição autoral do Content Lab, sem abrir Roblox Studio, importar avatares, usar marca, jogo ou cenário proprietário. Leia [receita de rig, atuação e cena](references/rig-e-cena.md) e a skill da tecnologia escolhida.
- **Atuação dentro do Roblox Studio**: somente quando o pedido exigir jogo/Place, rig ou captura do Studio. Trabalhe em cópia autorizada, confirme rig, escala, permissões dos ativos e ambiente; no Animation Editor marque poses, contatos e eventos, ajuste prioridade/interpolação e ensaie câmera e continuidade em teste local. Registre versão e captura real; não publique o Place nem envie ativos sem permissão.

## Da história à atuação
1. Use roteiro/locução vigente e ficha de personagem. Identifique intenção, relação, obstáculo, reação e mudança emocional por plano. Perspectiva narrativa em primeira pessoa não obriga câmera subjetiva.
2. Modele volumes simples, proporcionais, com bordas suavizadas e material legível. Rig modular com raiz, quadril, tronco, pescoço/cabeça, ombros, cotovelos, quadris, joelhos e pés; mãos/objetos ancorados em contatos. Personalize silhueta, roupa, rosto e cor segundo o projeto; sem copiar avatares ou impor aparência de referência externa.
3. Planeje poses-chave, antecipação, ação, contato, recuperação, reação e pausas. Coordenadas e passos devem concordar: pé plantado não desliza quando a raiz anda, mão não atravessa objeto, apoio/sombra não flutua. Use arcos, contrapeso e sobreposição; preserve a leitura do gesto e não transforme todos os personagens em bonecos saltitantes. Expressão e direção do olhar precedem e confirmam decisões.
4. Bloqueie espaço, mobiliário/props, trajetórias e câmera em escala; escolha enquadramento por conflito/ação. Iluminação, cor, sombras suaves e material valorizam o protagonista e seus contatos; contraste e profundidade não são filtros arbitrários. Efeitos, palavras na tela e legendas só quando necessários à direção/escopo.
5. Construa geometria/rig/props uma vez e derive pose, câmera, luz, material e efeitos do tempo absoluto. Fixe seeds, FPS e recursos; nada de frame anterior, relógio do sistema ou sorteio por frame. Use a [receita técnica](references/rig-e-cena.md) para articular e travar apoios e os [helpers opcionais](scripts/rig.mjs) para interpolação/IK determinísticas; não são motor nem certificação visual.
6. Faça animatic e amostra **real em movimento** do plano crítico antes do render integral, com áudio guia ou locução corrente, na velocidade de entrega; revise silhueta, expressão, contato e continuidade. Confira busca aleatória do mesmo quadro, sem som quando útil, e contexto da fala no playback. Aplique [gate de amostra e prancha](../edicao-av/SKILL.md) e revisão independente conforme modo. Preserve os arquivos aprovados e só regenere o que mudar.

## Referência
Técnicas estudadas em [roblox, claude-animation-skills (Artem Novitckii, MIT)](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a/skills/roblox), principalmente rig de blocos, mistura de poses, tempo determinístico e composição 3D. [Licença e crédito](LICENSE). A adaptação é independente, não incorpora o cenário, trama, assets, dependências, captions, paleta ou duração do exemplo.
