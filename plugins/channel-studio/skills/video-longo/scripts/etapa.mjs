// Classifica evidências da versão atual. Não executa efeitos externos.
export function etapa(e) {
  const ok = key => e[key] === true
  if (ok('bloqueio')) return 'resolver-bloqueio'
  if (!ok('tema')) return 'escolher-tema'
  if (!ok('embalagem')) return 'aprovar-embalagem'
  if (!ok('textoRevisado') || !ok('fatosChecados')) return 'revisar-texto'
  if (!ok('roteiro')) return 'aprovar-roteiro'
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
