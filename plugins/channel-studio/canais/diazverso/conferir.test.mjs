import assert from 'node:assert/strict'
import { conferir } from './conferir.mjs'
const longo = {formato:'longo', fala:'Valeu, falou!', fontes:'obra', a:'A', b:'B', capaA:true, capaB:true, direitos:true, telaFinal:15, espacoTelaFinal:true, chamadas:2}
assert.deepEqual(conferir(longo),{erros:[],alertas:[]})
for(const patch of [{fala:'fim'},{b:'A'},{telaFinal:21},{espacoTelaFinal:false},{direitos:false},{formato:'short'}]) assert.ok(conferir({...longo,...patch}).erros.length)
assert.deepEqual(conferir({...longo,telaFinal:22,telaFinalAutorizada:true,nox:false,obraSemEspelho:true}).erros,[])
assert.deepEqual(conferir({...longo,formato:'short',b:'',capaB:false,telaFinal:2,cauda:2}).erros,[])
assert.equal(conferir({...longo,chamadas:0}).alertas.length,1)

assert.deepEqual(conferir({...longo,fala:'Até onde a HQ mostra, a hipótese vale. Falou!'}).erros,[])
assert.deepEqual(conferir({...longo,idioma:'en',fala:'See you next time.'}).erros,[])
const curto = {...longo,formato:'short',b:'',capaB:false,fala:'Fim.',chamadas:0}
assert.deepEqual(conferir(curto),{erros:[],alertas:[]})
assert.deepEqual(conferir({...curto,derivadoDoLongo:true}).alertas,['chamadas'])
