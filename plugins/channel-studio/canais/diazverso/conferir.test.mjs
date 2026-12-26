import assert from 'node:assert/strict'
import { conferir } from './conferir.mjs'
const longo = {formato:'longo', fala:'Valeu, falou!', fontes:'obra', a:'A', b:'B', capaA:true, capaB:true, nox:true, trilhaLicenciada:true, direitos:true, telaFinal:15, chamadas:2, somOriginal:3, cta:'DIAZVERSO'}
assert.deepEqual(conferir(longo),{erros:[],alertas:[]})
for(const patch of [{fala:'fim'},{b:'A'},{telaFinal:21},{direitos:false},{nox:false},{formato:'short'}]) assert.ok(conferir({...longo,...patch}).erros.length)
assert.deepEqual(conferir({...longo,formato:'short',b:'',capaB:false,telaFinal:0,cauda:1}).erros,[])
assert.equal(conferir({...longo,chamadas:0}).alertas.length,1)
