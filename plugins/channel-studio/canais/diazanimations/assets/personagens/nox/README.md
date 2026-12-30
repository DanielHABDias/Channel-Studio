# Nox — modelo 3D reutilizável, DiazAnimations

**Canônico e aprovado pelo criador em 30/12/2026:** [GLB articulado](roblox/Nox-DiazAnimation.glb) e [Blender editável com texturas e 16 expressões empacotadas](roblox/Nox-DiazAnimation-Rig.blend), [vistas reais](roblox/prancha-visual.jpg), [16 expressões](roblox/prancha-expressoes.jpg) e [demonstração em movimento (sem áudio)](roblox/demonstracao.mp4). A prancha é render do próprio modelo, não imagem gerada nem proposta abstrata. Sem capuz; cabelo preto e íris amarela/pupila preta. O visual de outros canais não se altera.

## Uso em Three.js / Remotion
Carregue o GLB com GLTFLoader; unidade equivalente a stud, Y para cima, frente +Z, apoio no chão Y=0. Injete THREE em [nox-rig.mjs](roblox/nox-rig.mjs), que usa o [gerador SVG paramétrico](roblox/nox-face.mjs).

```js
import { createNoxController, faceParams, interpolateFace, POWER } from "./nox-rig.mjs";
const gltf = await loader.loadAsync("Nox-DiazAnimation.glb");
const nox = createNoxController(THREE, gltf.scene);
nox.pose("guard", 0.8).setHair({ windX: 0.5, spike: 0.2, time: frame / fps });
await nox.applyFace("determinado", { gazeX: 8, mouthOpen: 0.3 });
const energy = nox.worldAnchor("EnergyHand_L");
```

- 30 bones incluindo raiz, tronco, cabeça (pivô cervical), ombros, cotovelos, punhos, quadris, joelhos, tornozelos e âncoras; 6 regiões originais R6 em repouso e articulação cinematográfica secundária, não substituir por R15/LEGO. Movimento de braços/pernas por `setJoint(nome,x,y,z)`, graus nos eixos-modelo, ou `pose(rest|wave|guard|run|surprised,strength,phase)`.
- `setFaceState`/ `applyFace` usam 16 presets (neutral, feliz, rindo, triste, choro, raiva, surpresa, susto, medo, terror, nojo, confuso, determinado, piscando, olhos_fechados, cansado). Controles de tamanho/abertura de olhos, abertura independente, olhar, inclinação e posição de sobrancelhas, curva/abertura/largura da boca, dentes, língua, lágrimas. `faceParams` e `interpolateFace` produzem estados editáveis; `renderFaceSVG` devolve arte de face em UV 2048×1024. O browser deve aguardar `applyFace` antes de capturar quadro; em Remotion usar o fluxo de carregamento/render assíncrono apropriado. O GLB sozinho mostra rosto neutro; não contém todas as expressões como animações embutidas. O .blend mantém 16 imagens faciais empacotadas e o texto manual Nox_Face_Hair_Controls.py para edição de presets e morphs, sem execução automática.
- 33 mechas com três morphs WindX, WindY, Spike; raízes de três anéis permanecem fixas, movimento coordenado com variação suave de fase, retorno exato com `setHair()`. Não girar a mecha inteira nem reordená-la. Reflexos vermelho/azul dependem da iluminação de cena, não são tinta no cabelo.
- `worldAnchor("EnergyHand_L"|"EnergyHand_R"|"Grip_L"|"Grip_R"|"EnergyFoot_L"|"EnergyFoot_R"|"FootContact_L"|"FootContact_R"|"EyeBeam_L"|"EyeBeam_R"|"ShieldAnchor"|"ChestAnchor"|"FusionAnchor"|"MentalAnchor")` para efeitos/propriedades. Energia L vermelha, R azul; fusão violeta, ocular/mental amarelo. Não impor VFX quando não estiver no roteiro; siga a [ficha](../../../identidade/README.md).
- `seek(t)` demonstra sequência determinística de pose/cabelo; `await seek(t,{applyTexture:true})` atualiza face para o quadro. O vídeo é prova real de atuação, não episódio final ou áudio. `dispose()` libera textura de face própria.

## Evidência e reprodução
[Validação da malha](roblox/rig-validation.json) e [teste Three.js](roblox/controller-validation.json): 78 objetos Blender derivados das seis malhas R6, 115 primitivas SkinnedMesh no GLB, 24.876 vértices/40.182 triângulos, 30 bones, 33 grupos de cabelo, 198 primitivas-morph com raízes fixas, deslocamento real das mãos e contato pé Y≈0, igualdade ao buscar o mesmo instante. GLB reimportado no Blender e renderizado com texturas. Para repetir teste em pasta isolada com Three.js 0.171.0 instalado, execute `node test-rig.mjs` junto dos arquivos da pasta roblox. Não pressupor suporte a carregamento de imagens Node: teste injeta textura apenas para verificar o contrato; browser decodifica SVG em textura real.

[Fonte de reconstrução](roblox/Nox-DiazAnimation-Fonte.zip) com scripts e geometria extraída, sem referências de terceiros. Base: [Forrf's Rig Lite R6](https://github.com/notforrf/ForrfsRigLite), commit `528fd1d4d24ea03a7a04cd4fbdee790454d260f7`, blob `304ef5434e719d94be12105604845cef319908ae`, [MIT](roblox/LICENSE-FORRF.txt); extraídos exclusivamente seis meshes e pivôs, sem scripts ou texturas de terceiros. Roupas, rosto, cabelo, animação e VFX autorais de Nox. UV clássica inspirada na [documentação oficial Roblox](https://create.roblox.com/docs/avatar/classic-clothing), denim criado por código original, nenhuma imagem do criador de referência incluída. Não publicar no Roblox ou prometer compatibilidade de Marketplace: este é rig cinematográfico GLB, importável em ferramentas 3D com suporte a skins/morphs. 
