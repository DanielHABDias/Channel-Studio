import assert from 'node:assert/strict'
import {etapa} from '../plugins/channel-studio/skills/video-longo/scripts/etapa.mjs'
const master = {artifactId:'audio-pt',audioFingerprint:'audio1',escutaValidada:true,janelas:[{id:'fala1',inicioMs:0,fimMs:1500}]}
const renderEvidence = (composition,artifact='vid1') => ({render:true,renderCompositionFingerprint:composition,renderArtifactId:artifact,idiomasExigidos:['pt-BR'],idiomaMaster:'pt-BR',audioFingerprint:'audio1',faixas:{'pt-BR':master}})
const packageEvidence = {metadados:true,packageFingerprint:'pack1',metadadosPackageFingerprint:'pack1'}
const reviewEvidence = {revisaoAV:true,revisaoPublicacao:true,revisaoAVArtifactId:'vid1',revisaoAVAudioFingerprint:'audio1',revisaoPublicacaoPackageFingerprint:'pack1'}
const approved = {final:true,finalPackageFingerprint:'pack1'}
const e = {}
function next(patch, expected) {
  Object.assign(e,patch)
  assert.equal(etapa(e),expected)
}
next({},'escolher-tema')
next({tema:true},'aprovar-embalagem')
next({embalagem:true},'revisar-texto')
next({textoRevisado:true},'revisar-texto')
next({fatosChecados:true},'aprovar-roteiro')
next({roteiro:true},'definir-ferramenta')
next({ferramentaEdicao:'local'},'definir-voz')
next({voz:'humana'},'aguardar-gravacao')
next({gravacaoRecebida:true},'validar-audio')
next({audioValido:true},'gerar-prancha')
next({pranchaId:'a',pranchaVisualFingerprint:'v1',composicaoFingerprint:'v1'},'aprovar-prancha')
next({pranchaAprovadaId:'a'},'editar-renderizar')
next({composicaoFingerprint:'v2'},'gerar-prancha')
next({pranchaId:'b',pranchaVisualFingerprint:'v2'},'aprovar-prancha')
next({pranchaAprovadaId:'b'},'editar-renderizar')
next({voz:'sintetica',audioValido:false},'resolver-bloqueio')
next({configAutorizada:true},'gerar-audio')
next({audioValido:true},'editar-renderizar')
next(renderEvidence('v2'),'preparar-metadados')
next(packageEvidence,'revisar-corrigir')
next({revisaoAV:true},'revisar-corrigir')
next(reviewEvidence,'aprovar-final')
next(approved,'entregar')
next({embalagem:false},'aprovar-embalagem')
next({embalagem:true,final:false},'aprovar-final')
next({voz:'sem',audioValido:false,render:false},'editar-renderizar')
next({bloqueio:true},'resolver-bloqueio')

// O seletor encaminha a prévia assíncrona sem exigir WAV antes do plano.
const p = {tema:true, embalagem:true, textoRevisado:true, fatosChecados:true, roteiro:true, ferramentaEdicao:'content-lab', voz:'sintetica'}
function pipeline(patch,expected) {
  Object.assign(p,patch)
  assert.equal(etapa(p),expected)
}
pipeline({},'resolver-bloqueio')
pipeline({labDisponivel:true},'resolver-bloqueio')
pipeline({configAutorizada:true},'avaliar-pipeline')
pipeline({pipelineCompativel:true},'planejar-pipeline')
pipeline({planoPronto:true},'enfileirar-pipeline')
pipeline({pipelineEstado:'queued'},'aguardar-pipeline')
pipeline({pipelineEstado:'running'},'aguardar-pipeline')
pipeline({pipelineEstado:'completed',pipelineProximaAcao:'review'},'revisar-pipeline')
pipeline({pipelineEtapa:'edit'},'revisar-pipeline')
pipeline({pipelineTemPrancha:true},'gerar-prancha')
pipeline({pranchaId:'early',pranchaKind:'authored',pipelineCheckpoint:'authored-board',pranchaVisualFingerprint:'earlyV',composicaoFingerprint:'earlyV'},'aprovar-prancha')
pipeline({pranchaAprovadaId:'early'},'retomar-pipeline-assembled')
pipeline({pipelineCheckpoint:null,pranchaId:'c',pranchaKind:'composition',pranchaVisualFingerprint:'v3',composicaoFingerprint:'v3'},'aprovar-prancha')
pipeline({pranchaAprovadaId:'c'},'renderizar-edicao-aprovada')
pipeline({composicaoFingerprint:'v4'},'gerar-prancha')
pipeline({pranchaId:'d',pranchaVisualFingerprint:'v4'},'aprovar-prancha')
pipeline({pranchaAprovadaId:'d'},'renderizar-edicao-aprovada')
pipeline({renderJobEstado:'queued'},'aguardar-render')
pipeline({renderJobEstado:'running'},'aguardar-render')
pipeline({renderJobEstado:'failed'},'resolver-bloqueio')
pipeline({renderJobEstado:'completed'},'verificar-entrega-pipeline')
pipeline({...renderEvidence('v4'),audioValido:true},'preparar-metadados')
pipeline({pipelineEstado:'failed',render:false,audioValido:false},'resolver-bloqueio')
pipeline({pipelineEstado:'completed',pipelineProximaAcao:'inspect_delivery'},'verificar-entrega-pipeline')
pipeline({...renderEvidence('v4'),audioValido:true},'preparar-metadados')
pipeline(packageEvidence,'revisar-corrigir')
pipeline(reviewEvidence,'aprovar-final')
pipeline(approved,'entregar')
pipeline({pipelineCompativel:false,pipelineEstado:null,render:false,audioValido:false},'gerar-audio')
pipeline({audioValido:true},'editar-renderizar')

// O modo explícito não falsifica as aprovações do usuário.
const a = {modo:'automatico'}
function auto(patch,expected) {
  Object.assign(a,patch)
  assert.equal(etapa(a),expected)
}
auto({},'selecionar-tema')
auto({temaDefinido:true},'preparar-embalagem')
auto({embalagemRevisada:true},'revisar-texto')
auto({textoRevisado:true,fatosChecados:true},'definir-ferramenta')
auto({ferramentaEdicao:'local',voz:'humana'},'aguardar-gravacao')
auto({voz:'sintetica'},'resolver-bloqueio')
auto({configAutorizada:true},'gerar-audio')
auto({audioValido:true},'gerar-prancha')
auto({pranchaId:'auto1',pranchaVisualFingerprint:'A',composicaoFingerprint:'A'},'revisar-prancha')
auto({pranchaAprovadaId:'auto1'},'revisar-prancha')
auto({pranchaRevisadaId:'auto1'},'editar-renderizar')
auto({composicaoFingerprint:'B'},'gerar-prancha')
auto({pranchaId:'auto2',pranchaVisualFingerprint:'B'},'revisar-prancha')
auto({pranchaRevisadaId:'auto2'},'editar-renderizar')
auto({...renderEvidence('B'),...packageEvidence},'revisar-corrigir')
auto(reviewEvidence,'entregar')
assert.equal(a.tema,undefined)
assert.equal(a.embalagem,undefined)
assert.equal(a.roteiro,undefined)
assert.equal(a.final,undefined)
auto({modo:'qualquer'},'escolher-tema')

const batch = {...a,modo:'automatico',ferramentaEdicao:'content-lab',voz:'sintetica',audioValido:false,render:false,labDisponivel:true,pipelineCompativel:true,planoPronto:true}
assert.equal(etapa(batch),'perguntar-desligamento')
assert.equal(etapa({...batch,desligamentoPerguntado:true}),'enfileirar-pipeline')
assert.equal(etapa({...batch,desligamento:false}),'enfileirar-pipeline')
assert.equal(etapa({...batch,desligamento:true}),'enfileirar-pipeline')
assert.equal(etapa({...batch,pipelineCompativel:false}),'perguntar-desligamento')
assert.equal(etapa({...batch,pipelineCompativel:false,desligamentoPerguntado:true}),'gerar-audio')
assert.equal(etapa({...batch,pipelineEstado:'completed',pipelineProximaAcao:'review',pipelineEtapa:'edit'}),'revisar-pipeline')
assert.equal(etapa({...batch,pipelineEstado:'failed'}),'resolver-bloqueio')
assert.equal(etapa({...batch,bloqueio:true}),'resolver-bloqueio')

const finalVersion={...e,tema:true,embalagem:true,roteiro:true,voz:'sintetica',audioValido:true,
  ...renderEvidence('v2'),...packageEvidence,...reviewEvidence,...approved,bloqueio:false}
assert.equal(etapa(finalVersion),'entregar')
assert.equal(etapa({...finalVersion,composicaoFingerprint:'v3'}),'gerar-prancha')
assert.equal(etapa({...finalVersion,renderArtifactId:'vid2'}),'revisar-corrigir')
assert.equal(etapa({...finalVersion,packageFingerprint:'pack2'}),'preparar-metadados')
assert.equal(etapa({...finalVersion,...{packageFingerprint:'pack2',metadadosPackageFingerprint:'pack2',
  revisaoPublicacaoPackageFingerprint:'pack2'}}),'aprovar-final')
assert.equal(etapa({...finalVersion,idiomasExigidos:['pt-BR','en']}),'validar-faixas')
const en={artifactId:'audio-en',audioFingerprint:'audio1',escutaValidada:true,
  janelas:[{id:'fala1',inicioMs:100,fimMs:1450,sentidoNaturalValidado:true}]}
const bilingual={...finalVersion,idiomasExigidos:['pt-BR','en'],faixas:{'pt-BR':master,en}}
assert.equal(etapa(bilingual),'entregar')
assert.equal(etapa({...bilingual,faixas:{'pt-BR':master,en:{...en,janelas:[{...en.janelas[0],fimMs:1550}]}}}),'validar-faixas')
assert.equal(etapa({...bilingual,faixas:{'pt-BR':master,en:{...en,escutaValidada:false}}}),'validar-faixas')
assert.equal(etapa({...finalVersion,idiomasExigidos:['en'],idiomaMaster:'en',faixas:{en}}),'entregar')
assert.equal(etapa({...finalVersion,idiomasExigidos:undefined}),'validar-faixas')
assert.equal(etapa({...finalVersion,voz:'sem',idiomasExigidos:[]}),'entregar')
