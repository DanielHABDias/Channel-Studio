import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

export function conferir(d) {
  const curto = d.formato === 'short'
  const erros = [], alertas = []
  const exigir = (ok, campo) => { if (!ok) erros.push(campo) }
  exigir(curto || d.formato === 'longo', 'formato')
  exigir(/(^|[^\p{L}])falou[^\p{L}]*$/iu.test(d.fala || ''), 'despedida')
  exigir(d.fontes?.trim() && !/\b(segundo (as|os|a|o) (resenhas?|sinopses?|sites?|fontes?|wiki)|pela sinopse|as fontes divergem|até onde a hq mostra)\b/i.test(d.fala), 'fontes')
  exigir(d.a?.trim() && d.capaA, 'A')
  exigir(curto ? !d.b && !d.capaB : d.b?.trim() && d.b.trim() !== d.a?.trim() && d.capaB, 'B')
  exigir(d.direitos === true,'direitos')
  if (!curto) {
    exigir(d.telaFinalAutorizada === true || (d.telaFinal >= 15 && d.telaFinal <= 20),'fim')
    exigir(d.espacoTelaFinal === true,'espaço para dois vídeos e ícone')
  }
  if (!(d.chamadas >= (curto ? 1 : 2))) alertas.push('chamadas')
  return {erros, alertas}
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const r = conferir(JSON.parse(readFileSync(0,'utf8')))
  console.log(JSON.stringify(r))
  process.exitCode = r.erros.length ? 1 : r.alertas.length ? 2 : 0
}
