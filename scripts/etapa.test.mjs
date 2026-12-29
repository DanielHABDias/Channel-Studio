import assert from 'node:assert/strict'
import {etapa} from '../plugins/channel-studio/skills/video-longo/scripts/etapa.mjs'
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
next({audioValido:true},'editar-renderizar')
next({voz:'sintetica',audioValido:false},'resolver-bloqueio')
next({configAutorizada:true},'gerar-audio')
next({audioValido:true},'editar-renderizar')
next({render:true},'preparar-metadados')
next({metadados:true},'revisar-corrigir')
next({revisaoAV:true},'revisar-corrigir')
next({revisaoPublicacao:true},'aprovar-final')
next({final:true},'entregar')
next({embalagem:false},'aprovar-embalagem')
next({embalagem:true,final:false},'aprovar-final')
next({voz:'sem',audioValido:false,render:false},'editar-renderizar')
next({bloqueio:true},'resolver-bloqueio')

// O mesmo seletor deve encaminhar o fluxo assíncrono sem exigir WAV antes da edição.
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
pipeline({pipelineEstado:'failed'},'resolver-bloqueio')
pipeline({pipelineEstado:'completed',pipelineProximaAcao:'inspect_delivery'},'verificar-entrega-pipeline')
pipeline({audioValido:true,render:true},'preparar-metadados')
pipeline({metadados:true},'revisar-corrigir')
pipeline({revisaoAV:true,revisaoPublicacao:true},'aprovar-final')
pipeline({final:true},'entregar')
pipeline({pipelineCompativel:false,pipelineEstado:null,render:false,audioValido:false},'gerar-audio')
pipeline({audioValido:true},'editar-renderizar')
