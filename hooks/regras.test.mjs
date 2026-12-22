import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';

const script = new URL('./regras.mjs', import.meta.url).pathname;
const rodar = (acao, entrada) => {
  const r = spawnSync(process.execPath, [script], { input: JSON.stringify({ tool_name: `mcp__plugin_contentlab_content-lab__${acao}`, tool_input: entrada }), encoding: 'utf8' });
  assert.equal(r.status, 0);
  return r.stdout ? JSON.parse(r.stdout).hookSpecificOutput : null;
};
const projeto = p => { const d = mkdtempSync(join(tmpdir(), 'dv-')); writeFileSync(join(d, 'project.json'), JSON.stringify(p)); return d; };
const n = (id, text) => ({ id, type: 'narration', text }), cena = id => ({ id, type: 'scene', text: 'x' });
const capitulos = [{ id: 'c', blocks: [n('a', 'Se inscreve aí.'), cena('s1'), n('b', 'Comenta aqui.'), cena('s2'), n('z', 'É isso. Falou!')] }];
const bom = { type: 'long', character: {}, media: [{ role: 'music', rights: 'licensed' }], stages: [{ id: 'script', state: 'active' }],
  creative: { script: { chapters: capitulos, sources: 'https://x' }, packaging: { titleA: 'A', titleB: 'B' } },
  motion: { music: { volume: 0.8 }, beats: [{ id: '1', scene: 'evidencia', props: { som: true }, duration: 3 }, { id: '2', scene: 'evidencia', props: { som: true }, duration: 3 }, { id: '3', scene: 'cta', props: { titulo: 'DIAZVERSO' }, duration: 4 }, { id: '4', scene: 'telafinal', props: {}, duration: 18 }] } };
const com = f => { const p = structuredClone(bom); f(p); return projeto(p); };

test('projeto certo passa', () => {
  const path = projeto(bom);
  for (const [a, e] of [['render_start', {}], ['stage_approve', {}], ['stage_approve', { stageId: 'packaging' }], ['creative_write', { script: { chapters: capitulos } }], ['motion_kit', { cenas: ['titulo'] }]]) assert.equal(rodar(a, { path, ...e }), null, a);
});
test('recusa o que o agente deve corrigir', () => {
  const casos = [
    ['render_start', com(p => { p.character = null; }), {}, /Nox/], ['render_start', com(p => { p.media = []; }), {}, /trilha/],
    ['render_start', com(p => { p.motion.beats[3].duration = 5; }), {}, /15 a 20/], ['render_start', com(p => { p.motion.beats[2].props = {}; }), {}, /DIAZVERSO/],
    ['stage_approve', com(p => { p.creative.script.sources = ''; }), {}, /sources/], ['stage_approve', com(p => { p.creative.packaging.titleB = 'A'; }), { stageId: 'packaging' }, /título B/],
    ['creative_write', projeto(bom), { script: { chapters: [{ id: 'c', blocks: [n('a', 'Tchau')] }] } }, /falou/],
    ['creative_write', com(p => { p.type = 'short'; }), { packaging: { titleB: 'x' } }, /Short/],
    ['script_edit', projeto(bom), { operations: [{ op: 'block.update', changes: { text: 'Segundo as resenhas, foi assim.' } }] }, /fonte/], ['motion_kit', '', { completo: true }, /tokens/],
  ];
  for (const [a, path, e, motivo] of casos) { const r = rodar(a, { path, ...e }); assert.equal(r?.permissionDecision, 'deny', a); assert.match(r.permissionDecisionReason, motivo); }
});
test('exceção editorial pergunta ao criador', () => {
  assert.equal(rodar('render_start', { path: com(p => { p.motion.beats[0].props = {}; }) }).permissionDecision, 'ask');
  assert.equal(rodar('stage_approve', { path: com(p => { p.creative.script.chapters[0].blocks.splice(1, 1); }) }).permissionDecision, 'ask');
});
test('projeto ilegível não trava', () => assert.equal(rodar('render_start', { path: '/nada' }), null));
