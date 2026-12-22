// Regras do canal que não dependem da memória do modelo.
// deny: o agente corrige sozinho. ask: exceção que só o criador libera. Erro aqui deixa a ferramenta seguir.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

const FONTE_NA_FALA = /\b(segundo (as|os|a|o) (resenhas?|sinopses?|sites?|fontes?|wiki)|pela sinopse|as fontes divergem|até onde a hq mostra)\b/i;
const CHAMADA = /\b(inscrev\w*|se inscreve|like|curt[ea]\w*|coment\w+|sininho|compartilh\w+|link na bio|vídeo completo|assist[ea]\w*)\b/i;

const lista = v => Array.isArray(v) ? v : [];
const blocos = capitulos => lista(capitulos).flatMap(c => lista(c.blocks));
const falas = capitulos => blocos(capitulos).filter(b => b.type === 'narration' && b.text?.trim());
const terminaEmFalou = texto => /(^|[^\p{L}])falou[^\p{L}]*$/iu.test(texto || '');
const lerProjeto = pasta => JSON.parse(readFileSync(join(pasta, 'project.json'), 'utf8'));

function doRoteiro(capitulos, curto) {
  const nao = [], confirmar = [], fala = falas(capitulos);
  if (!fala.length) return { nao, confirmar };
  if (!terminaEmFalou(fala.at(-1).text)) nao.push('a última palavra narrada precisa ser "falou"');
  const comFonte = fala.find(b => FONTE_NA_FALA.test(b.text));
  if (comFonte) nao.push(`fonte citada na fala (bloco ${comFonte.id}): mover para script.sources`);
  const chamadas = fala.filter(b => CHAMADA.test(b.text)).length;
  if (chamadas < (curto ? 1 : 2)) confirmar.push(curto ? 'não achei chamada na fala' : `achei ${chamadas} bloco(s) com chamada; o longo pede pelo menos 2`);
  const cenas = blocos(capitulos).filter(b => b.type === 'scene').length;
  if (!curto && (cenas < 2 || cenas > 3)) confirmar.push(`${cenas} cena(s) com som original; o canal usa 2 ou 3`);
  return { nao, confirmar };
}

function daEmbalagem(embalagem, curto) {
  const nao = [], a = embalagem?.titleA?.trim(), b = embalagem?.titleB?.trim();
  if (!a) nao.push('falta o título A');
  if (curto && b) nao.push('Short tem só o título A: esvaziar titleB');
  if (!curto && (!b || b === a)) nao.push('o longo precisa de título B diferente do A');
  return { nao, confirmar: [] };
}

function daEdicao(projeto, curto) {
  const nao = [], confirmar = [], beats = lista(projeto.motion?.beats), midia = lista(projeto.media);
  if (!beats.length) return { nao, confirmar };
  if (!projeto.character) nao.push('o Nox não foi importado (character_import)');
  if (!projeto.motion.music || !midia.some(m => m.role === 'music')) nao.push('falta a trilha licenciada (role music)');
  if (midia.some(m => m.rights === 'pending')) nao.push('há mídia com direitos pendentes');
  const cta = beats.find(b => b.scene === 'cta');
  if (!cta) confirmar.push('não há cena cta no fim');
  else if (!/diazverso/i.test(cta.props?.titulo || '')) nao.push('o cta precisa de titulo "DIAZVERSO"');
  const ultimo = beats.at(-1);
  if (curto && beats.some(b => b.scene === 'telafinal')) nao.push('Short não tem tela final');
  if (!curto && ultimo.scene !== 'telafinal') nao.push('o longo termina em telafinal de 15 a 20 s');
  else if (!curto && (ultimo.duration < 15 || ultimo.duration > 20)) nao.push(`telafinal com ${ultimo.duration} s; precisa de 15 a 20 s`);
  const originais = beats.filter(b => b.props?.som === true).length;
  if (!curto && (originais < 2 || originais > 3)) confirmar.push(`${originais} cena(s) com áudio da obra; o canal usa 2 ou 3`);
  const reta = beats.find(b => ['filme', 'desenho', 'serie'].includes(b.obra) && b.espelhar === false);
  if (reta) confirmar.push(`beat ${reta.id}: obra sem espelhar`);
  return { nao, confirmar };
}

function conferir({ tool_name: nome = '', tool_input: e = {} }) {
  const acao = nome.split('__').at(-1);
  if (acao === 'motion_kit') return e.completo ? { nao: ['pedir o catálogo inteiro gasta ~28 mil tokens: usar cenas, grupo ou partes'], confirmar: [] } : null;
  if (acao === 'script_edit') {
    const ruim = lista(e.operations).map(o => o.block?.text ?? o.changes?.text ?? '').find(t => FONTE_NA_FALA.test(t));
    return ruim ? { nao: ['fonte citada na fala: mover para script.sources'], confirmar: [] } : null;
  }
  const projeto = lerProjeto(e.path), curto = projeto.type === 'short';
  if (acao === 'creative_write') {
    const nao = [];
    if (e.script?.chapters) nao.push(...doRoteiro(e.script.chapters, curto).nao);
    if (curto && e.packaging?.titleB?.trim()) nao.push('Short tem só o título A: titleB vazio');
    return { nao, confirmar: [] };
  }
  if (acao === 'render_start') return daEdicao(projeto, curto);
  if (acao === 'stage_approve') {
    const etapa = e.stageId || lista(projeto.stages).find(s => ['active', 'changes_requested', 'invalidated'].includes(s.state))?.id;
    if (etapa === 'packaging') return daEmbalagem(projeto.creative?.packaging, curto);
    if (etapa === 'edit') return daEdicao(projeto, curto);
    if (etapa === 'script') {
      const r = doRoteiro(projeto.creative?.script?.chapters, curto);
      if (!projeto.creative?.script?.sources?.trim()) r.nao.push('script.sources está vazio');
      return r;
    }
  }
  return null;
}

try {
  if (process.env.DIAZVERSO_REGRAS !== '0') {
    const r = conferir(JSON.parse(readFileSync(0, 'utf8')));
    const [permissionDecision, itens] = r?.nao.length ? ['deny', r.nao] : r?.confirmar.length ? ['ask', r.confirmar] : [];
    if (permissionDecision) process.stdout.write(JSON.stringify({ hookSpecificOutput: {
      hookEventName: 'PreToolUse', permissionDecision,
      permissionDecisionReason: `Regra do Diazverso: ${itens.join('; ')}.${permissionDecision === 'ask' ? ' Seguir assim mesmo?' : ' Corrigir e tentar de novo.'}`,
    } }));
  }
} catch { /* segue */ }
