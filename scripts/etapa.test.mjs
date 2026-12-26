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
next({roteiro:true},'definir-voz')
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
