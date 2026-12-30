#!/usr/bin/env python3
"""Confere skills, agentes, links locais e tamanho do plugin. Uso: python3 scripts/validar.py"""
import hashlib
import json
import re
import sys
import tempfile
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "plugins/channel-studio"
LIMITE_SKILL = 6000
LIMITE_AGENTE = 1800
LIMITE_DESCRICAO = 260
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
REF = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)")
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)
erros = []


def cabecalho(arquivo):
    texto = arquivo.read_text("utf-8")
    m = FM.match(texto)
    if not m:
        erros.append(f"{arquivo.relative_to(ROOT)}: sem cabeçalho")
        return {}, texto
    campos = dict(re.findall(r"^(\w[\w-]*):[ \t]*(.*)$", m[1], re.M))
    d = campos.get("description", "")
    if not (d.startswith('"') and d.endswith('"')):
        erros.append(f"{arquivo.relative_to(ROOT)}: descrição precisa de aspas")
    elif len(d) - 2 > LIMITE_DESCRICAO:
        erros.append(f"{arquivo.relative_to(ROOT)}: descrição com {len(d) - 2} caracteres")
    return campos, m[1]


plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text("utf-8"))["name"]
skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
nomes = {s.name for s in skills}
for s in skills:
    f = s / "SKILL.md"
    campos, _ = cabecalho(f)
    if campos.get("name") != s.name:
        erros.append(f"{s.name}: nome diferente da pasta")
    if len(f.read_text("utf-8")) > LIMITE_SKILL:
        erros.append(f"{s.name}: SKILL.md com {len(f.read_text('utf-8'))} caracteres")
    alcance, fila = set(), [f]
    while fila:
        atual = fila.pop()
        for alvo in LINK.findall(atual.read_text("utf-8")):
            p = (atual.parent / alvo.split("#")[0]).resolve()
            if p.is_file() and p not in alcance:
                alcance.add(p)
                if p.suffix == ".md" and s in p.parents:
                    fila.append(p)
    for r in s.glob("references/*.md"):
        if r.resolve() not in alcance:
            erros.append(f"{r.relative_to(ROOT)}: nenhuma ligação a partir da skill")

agentes = sorted((ROOT / "agents").glob("*.md"))
for a in agentes:
    campos, bruto = cabecalho(a)
    if campos.get("name") != a.stem:
        erros.append(f"{a.name}: nome diferente do arquivo")
    if len(a.read_text("utf-8")) > LIMITE_AGENTE:
        erros.append(f"{a.name}: agente longo demais")
    for prefixo, nome in re.findall(r"^\s+-\s+([\w-]+):([\w-]+)\s*$", bruto, re.M):
        if prefixo == plugin and nome not in nomes:
            erros.append(f"{a.name}: skill inexistente {nome}")

for f in ROOT.rglob("*.md"):
    if any(p in {"node_modules", ".git", "tests", "dist"} for p in f.relative_to(ROOT).parts):
        continue
    texto = f.read_text("utf-8")
    for alvo in LINK.findall(texto):
        if re.match(r"[a-z]+:|#", alvo):
            continue
        if not (f.parent / alvo.split("#")[0]).exists():
            erros.append(f"{f.relative_to(ROOT)}: link quebrado {alvo}")
    for alvo in REF.findall(texto):
        if not (ROOT / alvo).exists():
            erros.append(f"{f.relative_to(ROOT)}: caminho quebrado {alvo}")
for f in [*ROOT.glob("*.json"), *(ROOT / ".claude-plugin").glob("*.json"), *(ROOT / "hooks").glob("*.json")]:
    json.loads(f.read_text("utf-8"))

assert len(agentes) == 23
audit = ROOT/"skills/conformidade-youtube/SKILL.md"
assert audit in [s/"SKILL.md" for s in skills]
assert cabecalho(audit)[0]["disable-model-invocation"] == "true"
assert "skills/conformidade-youtube/SKILL.md" in (ROOT/"agents/auditor-de-conformidade.md").read_text("utf-8")
for doc in ("README.md", "ESCOPO.md"):
    assert "/channel-studio:conformidade-youtube" in (ROOT/doc).read_text("utf-8")
for skill in skills:
    if skill != audit.parent:
        data = (skill/"SKILL.md").read_text("utf-8")
        assert "auditor-de-conformidade" not in data and "conformidade-youtube" not in data
for ref in ("processo", "incidentes", "seguranca"):
    assert (audit.parent/"references"/(ref+".md")).is_file()
editor = (ROOT/"agents/editor-audiovisual.md").read_text("utf-8")
for name in ("remotion","hyperframes","three-js","animacao-roblox","motion-design","animacao-2d","animacao-3d"):
    assert f"skills/{name}/SKILL.md" in editor
motion = ROOT/"skills/motion-design/SKILL.md"
modules = ("motion-coreografia","motion-transicoes","motion-tipografia","motion-composicao","motion-espacial")
for nome in modules:
    assert nome in nomes
    assert f"../{nome}/SKILL.md" in motion.read_text("utf-8")
    assert (ROOT/"skills"/nome/"references/receitas.md").is_file()
    assert f"../{nome}/SKILL.md" in (ROOT/"skills/revisao-audiovisual/SKILL.md").read_text("utf-8")
assert "Motion design gráfico/editorial" in editor and "Animação narrativa/atuação" in editor
assert "A tecnologia é escolha separada" in editor
assert "animacao-anime" not in nomes and "retro-ps2" not in nomes
for papel, skill, tipos in (
    ("roteirista", "roteiro", ("historias", "informativos", "tecnicos", "listas-e-rankings")),
    ("diretor-de-narracao", "narracao", ("historias", "analise", "tecnicos")),
):
    body=(ROOT/"skills"/skill/"SKILL.md").read_text("utf-8")
    for tipo in tipos:
        assert f"references/{tipo}.md" in body
        assert (ROOT/"skills"/skill/"references"/(tipo+".md")).is_file()
    assert "leia" in (ROOT/"agents"/(papel+".md")).read_text("utf-8").lower()
roblox_skill=(ROOT/"skills/animacao-roblox/SKILL.md").read_text("utf-8")
for ref in ("avatar-autentico", "rig-e-cena", "direcao-de-cena", "vfx-e-atuacao", "studio"):
    assert f"references/{ref}.md" in roblox_skill
    assert (ROOT/"skills/animacao-roblox/references"/(ref+".md")).is_file()
assert "LEGO" in roblox_skill and "seis vistas" in roblox_skill and "cinema externo" in roblox_skill
assert "R6" in roblox_skill and "R15" in roblox_skill
assert (ROOT/"skills/animacao-roblox/LICENSE").is_file()
# Packaging é compartilhado entre especialistas e não substitui contexto/fluxo.
packaging = ROOT/"skills/packaging/SKILL.md"
assert "packaging" in nomes
for ref in ("temas-e-angulos", "titulo-e-capa", "roteiro-e-retencao", "revisao-e-evidencia"):
    assert f"references/{ref}.md" in packaging.read_text("utf-8")
    assert (packaging.parent/"references"/(ref+".md")).is_file()
for papel, skill in (
    ("estrategista-de-temas","estrategia-de-temas"),
    ("especialista-em-titulos","titulos"),
    ("especialista-em-thumbnails","thumbnails"),
    ("roteirista","roteiro"),
    ("revisor-de-roteiro","revisao-de-roteiro"),
    ("especialista-em-shorts","shorts"),
    ("revisor-de-publicacao","revisao-de-publicacao"),
):
    assert "skills/packaging/SKILL.md" in (ROOT/"agents"/(papel+".md")).read_text("utf-8")
    assert "../packaging/SKILL.md" in (ROOT/"skills"/skill/"SKILL.md").read_text("utf-8")
for doc in ("ESCOPO.md","README.md","skills/video-longo/SKILL.md"):
    assert "packaging/SKILL.md" in (ROOT/doc).read_text("utf-8")
video = (ROOT/"skills/video-longo/SKILL.md").read_text("utf-8")
assert "PAUSA DO USUÁRIO — aprovar embalagem conjunta" in video
for gate in ("Normal (padrão)", "Automático", "uma vez por lote", "prancha, só no normal", "aprovação final, só no normal"):
    assert gate in video, gate
for nome in ("motion-composicao","motion-coreografia","motion-transicoes","motion-tipografia","motion-espacial"):
    assert f"skills/{nome}/SKILL.md" in editor, nome
assert "Antes do vídeo inteiro" in (ROOT/"skills/edicao-av/SKILL.md").read_text("utf-8")
assert "modo do fluxo" in (ROOT/"skills/edicao-av/SKILL.md").read_text("utf-8")
assert "template e um gerador" in (ROOT/"skills/thumbnails/SKILL.md").read_text("utf-8")
for name in ("shorts","remotion","hyperframes","three-js","revisao-audiovisual"):
    assert "../edicao-av/SKILL.md" in (ROOT/"skills"/name/"SKILL.md").read_text("utf-8")
for role, skill in (("editor-audiovisual","edicao-av"),("revisor-audiovisual","revisao-audiovisual")):
    agent = (ROOT/"agents"/(role+".md")).read_text("utf-8")
    assert f"skills/{skill}/SKILL.md" in agent and "skills/motion-design/SKILL.md" in agent
    assert "../motion-design/SKILL.md" in (ROOT/"skills"/skill/"SKILL.md").read_text("utf-8")
for a in agentes:
    fields, _ = cabecalho(a)
    assert "Leitura obrigatória" in a.read_text("utf-8") and "`Lido:`" in a.read_text("utf-8"), a.name
    assert fields["model"] == ("opus" if a.stem in {"consultor-audiovisual","estrategista-de-temas","editor-audiovisual"} else "sonnet")
    assert re.search(r"skills/[a-z-]+/SKILL.md", a.read_text("utf-8"))
market = json.loads((ROOT.parents[1]/".claude-plugin/marketplace.json").read_text("utf-8"))
assert len(market["plugins"]) == 1 and market["plugins"][0]["name"] == plugin
assert (ROOT.parents[1]/market["plugins"][0]["source"]).resolve() == ROOT
assert not (ROOT/"hooks").exists()
assert not (ROOT/".mcp.json").exists(), "Content Lab é integração opcional, não servidor obrigatório"
integration = ROOT/"skills/edicao-av/references/content-lab.md"
assert integration.is_file()
guide = integration.read_text("utf-8")
for key in ("contentlab:operar", "contentlab_status", "contentlab_tools", "pipeline_start", "job_status", "queue_shutdown", "motion_preview", "motion_preview_get", "motion_preview_approve", "visualFingerprint", "âncoras", "blocos", "fila global"):
    assert key in guide, key
scope = (ROOT/"ESCOPO.md").read_text("utf-8")
route = (ROOT/"ROTEAMENTO.md").read_text("utf-8")
assert "pergunte uma vez" in route and "Pule a pergunta" in route
assert "Você quer produção automática ou com revisão?" in route
assert "nunca presuma automático" in route
assert "Agrupe somente lacunas indispensáveis" in route
assert "não abra skills nem referências técnicas" in route
assert "não repita resolução" in scope and "Um escritor por projeto" in scope
assert "revisores independentes" in scope and "mesma thread nas correções" in scope
for a in agentes:
    assert a.stem in route, a.stem
    assert "skills:" not in cabecalho(a)[0], a.stem
assert "Projetos 2.0" in scope and "agente especialista" in scope
for name in ("edicao-av", "video-longo", "narracao", "setup", "shorts", "retomar"):
    assert "content-lab.md" in (ROOT/"skills"/name/"SKILL.md").read_text("utf-8"), name
root_readme = ROOT.parents[1]/"README.md"
if root_readme.exists():
    version = json.loads((ROOT/".claude-plugin/plugin.json").read_text("utf-8"))["version"]
    assert f"versão {version}" in root_readme.read_text("utf-8")
for file in ROOT.rglob("*"):
    if file.suffix in {".md",".json",".py",".mjs"}:
        data = file.read_text("utf-8")
        if file.suffix == ".json":
            json.loads(data)
assert not (ROOT.parents[1]/"historico").exists()
canais = [p for p in (ROOT/"canais").iterdir() if p.is_dir()]
for canal in canais:
    assert not (canal/"skills").exists()
    contexto = canal/(canal.name+"_contexto.md")
    assert contexto.read_text("utf-8").strip(), contexto
    arquivo = canal/"assets/manifest.json"
    if not arquivo.exists():
        continue
    manifesto = json.loads(arquivo.read_text("utf-8"))["assets"]
    for item in manifesto:
        arq = (canal/item["path"]).resolve()
        assert arq.is_relative_to(canal.resolve()), arq
        dados = arq.read_bytes()
        git = hashlib.sha1(b"blob %d\0" % len(dados) + dados).hexdigest()
        assert git == item["git_blob_sha1"] and len(dados) == item["size_bytes"], arq

# Impedir que um pacote específico seja necessário nas definições comuns.
for file in [*ROOT.rglob("*"), *Path(__file__).parent.glob("*.py"), *(ROOT.parents[1]/".github/workflows").glob("*.yml")]:
    if ROOT/"canais" in file.parents or file.suffix not in {".md",".json",".py",".mjs",".yml"}:
        continue
    data = file.read_text("utf-8")
    for canal in canais:
        assert not re.search(r"canais/"+re.escape(canal.name)+r"/",data,re.I), file

# Contrato de entrada: interpretação semântica pelo coordenador, lacunas determinísticas.
spec = spec_from_file_location("canais", ROOT/"scripts/canais.py")
canais_mod = module_from_spec(spec)
spec.loader.exec_module(canais_mod)
with tempfile.TemporaryDirectory() as tmp:
    raiz = Path(tmp)
    for nome in ("a", "b"):
        pacote = raiz/"canais"/nome
        pacote.mkdir(parents=True)
        (pacote/(nome+"_contexto.md")).write_text("teste "+nome, encoding="utf-8")
    # "quero um vídeo" com projeto ativo: só modo, sem ler os outros pacotes.
    escolhido = canais_mod.selecionar(raiz, ativo="a")
    assert escolhido["id"] == "a" and escolhido["caminho"] == "canais/a/a_contexto.md"
    assert len(escolhido["revisao"]) == 64
    assert canais_mod.lacunas_entrada(escolhido["acao"], video_completo=True, precisa_ferramenta=True, ferramenta="lab") == ["modo"]
    # Sem canal: perguntar canal + modo conjuntamente, adiar ferramenta do contexto.
    aberto = canais_mod.selecionar(raiz)
    assert aberto == {"acao":"selecionar","opcoes":["a","b"]}
    assert canais_mod.lacunas_entrada(aberto["acao"], video_completo=True, precisa_ferramenta=True) == ["canal","modo"]
    assert canais_mod.lacunas_entrada(aberto["acao"], video_completo=True, modo="automatico") == ["canal"]
    # Modo explícito e contexto/ferramenta selecionados: nenhum gate repetido.
    assert canais_mod.lacunas_entrada("continuar", video_completo=True, modo="automatico", precisa_ferramenta=True, ferramenta="lab") == []
    assert canais_mod.lacunas_entrada("continuar", video_completo=True, modo="normal", precisa_ferramenta=True, ferramenta="lab") == []
    assert canais_mod.lacunas_entrada("continuar", video_completo=True, modo="normal", precisa_ferramenta=True) == ["ferramenta"]
    assert canais_mod.lacunas_entrada("continuar", formato_ambiguo=True, video_completo=True) == ["formato","modo"]
    assert canais_mod.lacunas_entrada("continuar", video_completo=False) == []
    # Pedido explícito substitui projeto anterior; revisão identifica mudança de contexto.
    outro = canais_mod.selecionar(raiz, pedido="b", ativo="a")
    assert outro["id"] == "b" and outro["revisao"] != escolhido["revisao"]

if erros:
    print("\n".join(erros))
    sys.exit(1)
print(f"OK: {plugin}, {len(skills)} skills, {len(agentes)} agentes")
