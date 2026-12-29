// Classifica evidências da versão atual. Não executa efeitos externos.
export function etapa(e) {
  const ok = key => e[key] === true
  if (ok('bloqueio')) return 'resolver-bloqueio'
  if (!ok('tema')) return 'escolher-tema'
  if (!ok('embalagem')) return 'aprovar-embalagem'
  if (!ok('textoRevisado') || !ok('fatosChecados')) return 'revisar-texto'
  if (!ok('roteiro')) return 'aprovar-roteiro'
  if (!e.ferramentaEdicao) return 'definir-ferramenta'
  if (e.ferramentaEdicao === 'content-lab') {
    if (!ok('labDisponivel')) return 'resolver-bloqueio'
    if (e.pipelineEstado === 'queued' || e.pipelineEstado === 'running') return 'aguardar-pipeline'
    if (e.pipelineEstado === 'failed' || e.pipelineEstado === 'cancelled' || e.pipelineEstado === 'interrupted') return 'resolver-bloqueio'
    if (e.pipelineEstado === 'completed') {
      if (e.pipelineProximaAcao === 'review') return 'revisar-pipeline'
      if (e.pipelineProximaAcao !== 'inspect_delivery' || !ok('render') || !ok('audioValido')) return 'verificar-entrega-pipeline'
    }
    if (e.voz === 'sintetica' || ok('audioValido')) {
      if (e.voz === 'sintetica' && !ok('audioValido') && !ok('configAutorizada')) return 'resolver-bloqueio'
      if (typeof e.pipelineCompativel !== 'boolean') return 'avaliar-pipeline'
      if (ok('pipelineCompativel') && !ok('render')) {
        if (!ok('planoPronto')) return 'planejar-pipeline'
        return 'enfileirar-pipeline'
      }
    }
  }
  if (!ok('audioValido') && e.voz !== 'sem') {
    if (e.voz === 'humana') return ok('gravacaoRecebida') ? 'validar-audio' : 'aguardar-gravacao'
    if (e.voz === 'sintetica') return ok('configAutorizada') ? 'gerar-audio' : 'resolver-bloqueio'
    return 'definir-voz'
  }
  if (!ok('render')) return 'editar-renderizar'
  if (!ok('metadados')) return 'preparar-metadados'
  if (!ok('revisaoAV') || !ok('revisaoPublicacao')) return 'revisar-corrigir'
  return ok('final') ? 'entregar' : 'aprovar-final'
}
