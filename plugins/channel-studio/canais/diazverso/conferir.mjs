import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

export function conferir(d) {
  const curto = d.formato === 'short'
  const erros = [], alertas = []
  const exigir = (ok, campo) => { if (!ok) erros.push(campo) }
  exigir(curto || d.formato === 'longo', 'formato')
  if (!curto && (!d.idioma || d.idioma === 'pt-BR')) exigir(/(^|[^\p{L}])falou[^\p{L}]*$/iu.test(d.fala || ''), 'despedida')
  exigir(d.fontes?.trim(), 'fontes')
  exigir(d.a?.trim() && d.capaA, 'A')
  exigir(curto ? !d.b && !d.capaB : d.b?.trim() && d.b.trim() !== d.a?.trim() && d.capaB, 'B')
  exigir(d.direitos === true,'direitos')
  if (!curto) {
    exigir(d.telaFinalAutorizada === true || (d.telaFinal >= 15 && d.telaFinal <= 20),'fim')
    exigir(d.espacoTelaFinal === true,'espaço para dois vídeos e ícone')
  }
  if ((!curto && !(d.chamadas >= 2)) || (curto && d.derivadoDoLongo === true && !(d.chamadas >= 1))) alertas.push('chamadas')
  return {erros, alertas}
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const r = conferir(JSON.parse(readFileSync(0,'utf8')))
  console.log(JSON.stringify(r))
  process.exitCode = r.erros.length ? 1 : r.alertas.length ? 2 : 0
}
