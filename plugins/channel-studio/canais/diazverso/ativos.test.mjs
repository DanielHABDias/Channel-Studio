import assert from 'node:assert/strict'
import {readFileSync,readdirSync} from 'node:fs'
const dir=new URL('./assets/brand/nox/poses/',import.meta.url)
const catalog=readFileSync(new URL('catalogo.json',dir),'utf8')
const files=readdirSync(dir).filter(x=>x.endsWith('.png'))
const registered=new Set(JSON.parse(readFileSync(new URL('./assets/manifest.json',import.meta.url),'utf8')).assets.map(x=>x.path))
assert.ok(files.length>=36)
for (const name of files) {
  assert.ok(catalog.includes(JSON.stringify(name)))
  assert.ok(registered.has('assets/brand/nox/poses/'+name))
}
