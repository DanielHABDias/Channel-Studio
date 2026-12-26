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
  for (const k of ['nox','trilhaLicenciada','direitos']) exigir(d[k] === true,k)
  exigir(curto ? d.telaFinal === 0 && d.cauda >= 0 && d.cauda <= 1 : d.telaFinal >= 15 && d.telaFinal <= 20, 'fim')
  if (!(d.chamadas >= (curto ? 1 : 2))) alertas.push('chamadas')
  if (!curto && ![2,3].includes(d.somOriginal)) alertas.push('som original')
  if (d.cta && !/diazverso/i.test(d.cta)) erros.push('CTA')
  if (!d.cta || d.obraSemEspelho) alertas.push('conferir CTA e espelhamento')
  return {erros, alertas}
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const r = conferir(JSON.parse(readFileSync(0,'utf8')))
  console.log(JSON.stringify(r))
  process.exitCode = r.erros.length ? 1 : r.alertas.length ? 2 : 0
}
