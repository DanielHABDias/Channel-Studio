// Classifica evidências da versão atual. Não executa efeitos externos.
const temId = value => typeof value === 'string' && value.length > 0

// ID de prancha e fingerprint são evidências atuais, não uma permissão presumida.
function etapaPrancha(e, automatico) {
  if (!temId(e.pranchaId) || !temId(e.composicaoFingerprint) ||
      e.pranchaVisualFingerprint !== e.composicaoFingerprint) return 'gerar-prancha'
  if (automatico) return e.pranchaRevisadaId === e.pranchaId ? null : 'revisar-prancha'
  return e.pranchaAprovadaId === e.pranchaId ? null : 'aprovar-prancha'
}

// Evidências do pacote são preenchidas só após verificar arquivos reais, não pelo estado do job.
// Um id é hash/identificador de conteúdo imutável, não número de versão geral do projeto.
function renderAtual(e) {
  return e.render === true && temId(e.composicaoFingerprint) &&
    temId(e.renderArtifactId) && e.renderCompositionFingerprint === e.composicaoFingerprint
}
export function faixasAtuais(e) {
  const langs = e.idiomasExigidos
  if (!Array.isArray(langs) || langs.some(l => !temId(l)) || new Set(langs).size !== langs.length) return false
  if (langs.length === 0) return e.voz === 'sem'
  if (e.voz === 'sem' || !temId(e.audioFingerprint) || !langs.includes(e.idiomaMaster)) return false
  const byLang = e.faixas ?? {}
  const valid = f => f && temId(f.artifactId) &&
    f.audioFingerprint === e.audioFingerprint && f.escutaValidada === true
  const master = byLang[e.idiomaMaster]
  if (!valid(master) || langs.some(l => !valid(byLang[l]))) return false
  if (langs.length === 1) return true
  const windows = master.janelas
  if (!Array.isArray(windows) || windows.length === 0) return false
  const interval = w => w && temId(w.id) && Number.isFinite(w.inicioMs) &&
    Number.isFinite(w.fimMs) && w.inicioMs >= 0 && w.fimMs > w.inicioMs
  if (windows.some((w,i) => !interval(w) || (i > 0 && windows[i-1].fimMs > w.inicioMs)) ||
      new Set(windows.map(w => w.id)).size !== windows.length) return false
  return langs.filter(l => l !== e.idiomaMaster).every(l => {
    const dub = byLang[l].janelas
    if (!Array.isArray(dub) || dub.length !== windows.length) return false
    return windows.every((w,i) => {
      const x = dub[i]
      return interval(x) && x.id === w.id && x.inicioMs >= w.inicioMs &&
        x.fimMs <= w.fimMs && x.sentidoNaturalValidado === true
    })
  })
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
  const renderValido = renderAtual(e)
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
          if (!renderValido) return e.renderJobEstado === 'completed' ? 'verificar-entrega-pipeline' : 'renderizar-edicao-aprovada'
          if (!ok('audioValido')) return 'verificar-entrega-pipeline'
        } else return 'revisar-pipeline'
      } else if (e.pipelineProximaAcao !== 'inspect_delivery' || !renderValido || !ok('audioValido')) return 'verificar-entrega-pipeline'
    }
    // Vale também para fluxo por etapas (sem pipeline compatível).
    if (automatico && !e.pipelineEstado && !renderValido &&
        typeof e.desligamento !== 'boolean' && !ok('desligamentoPerguntado')) return 'perguntar-desligamento'
    if (e.voz === 'sintetica' || ok('audioValido')) {
      if (e.voz === 'sintetica' && !ok('audioValido') && !ok('configAutorizada')) return 'resolver-bloqueio'
      if (typeof e.pipelineCompativel !== 'boolean') return 'avaliar-pipeline'
      if (ok('pipelineCompativel') && !renderValido) {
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
  // Render local/por etapas não dispensa a prancha vigente.
  if (e.ferramentaEdicao !== 'content-lab' || !e.pipelineEstado) {
    const prancha = etapaPrancha(e, automatico)
    if (prancha) return prancha
  }
  if (!renderValido) {
    const prancha = etapaPrancha(e, automatico)
    return prancha ?? 'editar-renderizar'
  }
  if (!faixasAtuais(e)) return 'validar-faixas'
  if (!ok('metadados') || !temId(e.packageFingerprint) ||
      e.metadadosPackageFingerprint !== e.packageFingerprint) return 'preparar-metadados'
  // packageFingerprint identifica o índice dos hashes de vídeo, áudio, capas e metadados.
  if (!ok('revisaoAV') || !ok('revisaoPublicacao') ||
      e.revisaoAVArtifactId !== e.renderArtifactId ||
      (e.voz !== 'sem' && e.revisaoAVAudioFingerprint !== e.audioFingerprint) ||
      e.revisaoPublicacaoPackageFingerprint !== e.packageFingerprint) return 'revisar-corrigir'
  return automatico || (ok('final') && e.finalPackageFingerprint === e.packageFingerprint)
    ? 'entregar' : 'aprovar-final'
}
