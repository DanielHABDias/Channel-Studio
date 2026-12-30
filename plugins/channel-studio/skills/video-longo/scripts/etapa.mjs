// Classifica evidências da versão atual. Não executa efeitos externos.
const temId = value => typeof value === 'string' && value.length > 0

// ID de prancha e fingerprint são evidências atuais, não uma permissão presumida.
function etapaPrancha(e, automatico) {
  if (!temId(e.pranchaId) || !temId(e.composicaoFingerprint) ||
      e.pranchaVisualFingerprint !== e.composicaoFingerprint) return 'gerar-prancha'
  if (automatico) return e.pranchaRevisadaId === e.pranchaId ? null : 'revisar-prancha'
  return e.pranchaAprovadaId === e.pranchaId ? null : 'aprovar-prancha'
}

export function etapa(e) {
  const ok = key => e[key] === true
  const automatico = e.modo === 'automatico'
  if (ok('bloqueio')) return 'resolver-bloqueio'
  if (automatico) {
    if (!ok('temaDefinido') && !ok('tema')) return 'selecionar-tema'
    if (!ok('embalagemRevisada') && !ok('embalagem')) return 'preparar-embalagem'
  } else {
    if (!ok('tema')) return 'escolher-tema'
    if (!ok('embalagem')) return 'aprovar-embalagem'
  }
  if (!ok('textoRevisado') || !ok('fatosChecados')) return 'revisar-texto'
  if (!automatico && !ok('roteiro')) return 'aprovar-roteiro'
  if (!e.ferramentaEdicao) return 'definir-ferramenta'
  if (e.ferramentaEdicao === 'content-lab') {
    if (!ok('labDisponivel')) return 'resolver-bloqueio'
    if (e.pipelineEstado === 'queued' || e.pipelineEstado === 'running') return 'aguardar-pipeline'
    if (e.pipelineEstado === 'failed' || e.pipelineEstado === 'cancelled' || e.pipelineEstado === 'interrupted') return 'resolver-bloqueio'
    if (e.pipelineEstado === 'completed') {
      if (e.pipelineProximaAcao === 'review') {
        if (!automatico && e.pipelineEtapa === 'edit' && ok('pipelineTemPrancha')) {
          const prancha = etapaPrancha(e, false)
          if (prancha) return prancha
          if (e.pipelineCheckpoint === 'authored-board' && e.pranchaKind === 'authored') return 'retomar-pipeline-assembled'
          if (e.pranchaKind !== 'composition') return 'revisar-pipeline'
          if (e.renderJobEstado === 'queued' || e.renderJobEstado === 'running') return 'aguardar-render'
          if (['failed','cancelled','interrupted'].includes(e.renderJobEstado)) return 'resolver-bloqueio'
          if (!ok('render')) return e.renderJobEstado === 'completed' ? 'verificar-entrega-pipeline' : 'renderizar-edicao-aprovada'
          if (!ok('audioValido')) return 'verificar-entrega-pipeline'
        } else return 'revisar-pipeline'
      } else if (e.pipelineProximaAcao !== 'inspect_delivery' || !ok('render') || !ok('audioValido')) return 'verificar-entrega-pipeline'
    }
    // Vale também para fluxo por etapas (sem pipeline compatível).
    if (automatico && !e.pipelineEstado && !ok('render') &&
        typeof e.desligamento !== 'boolean' && !ok('desligamentoPerguntado')) return 'perguntar-desligamento'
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
  if (!ok('render')) {
    const prancha = etapaPrancha(e, automatico)
    return prancha ?? 'editar-renderizar'
  }
  if (!ok('metadados')) return 'preparar-metadados'
  if (!ok('revisaoAV') || !ok('revisaoPublicacao')) return 'revisar-corrigir'
  return automatico || ok('final') ? 'entregar' : 'aprovar-final'
}
