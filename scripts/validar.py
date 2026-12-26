#!/usr/bin/env python3
"""Confere skills, agentes, links locais e tamanho do plugin. Uso: python3 scripts/validar.py"""
import hashlib
import json
import re
import sys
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

assert len(agentes) == 22
for role, skill in (("editor-audiovisual","edicao-av"),("revisor-audiovisual","revisao-audiovisual")):
    agent = (ROOT/"agents"/(role+".md")).read_text("utf-8")
    assert f"skills/{skill}/SKILL.md" in agent and "skills/motion-design/SKILL.md" in agent
    assert "../motion-design/SKILL.md" in (ROOT/"skills"/skill/"SKILL.md").read_text("utf-8")
for a in agentes:
    fields, _ = cabecalho(a)
    assert fields["model"] == ("opus" if a.stem in {"consultor-audiovisual","estrategista-de-temas"} else "sonnet")
    assert re.search(r"skills/[a-z-]+/SKILL.md", a.read_text("utf-8"))
market = json.loads((ROOT.parents[1]/".claude-plugin/marketplace.json").read_text("utf-8"))
assert len(market["plugins"]) == 1 and market["plugins"][0]["name"] == plugin
assert (ROOT.parents[1]/market["plugins"][0]["source"]).resolve() == ROOT
assert not (ROOT/"hooks").exists()
for file in ROOT.rglob("*"):
    if file.suffix in {".md",".json",".py",".mjs"}:
        data = file.read_text("utf-8")
        assert not re.search("content[ _-]?lab",data,re.I), file
        if file.suffix == ".json":
            json.loads(data)
        if "diazverso" not in file.parts and file.name != "README.md":
            assert not re.search(r"\bnox\b",data,re.I), file
assert not (ROOT.parents[1]/"historico").exists()
for canal in (ROOT/"canais").iterdir():
    if canal.is_dir():
        assert not (canal/"skills").exists()
        assert (canal/(canal.name+"_contexto.md")).is_file()
for nome in ("diascode", "diasanimations", "diazverso"):
    assert (ROOT/"canais"/nome).is_dir()
ROOT = ROOT/"canais/diazverso"
# Assets do canal: hash e tamanho registrados, e poses iguais ao catálogo.
manifesto = json.loads((ROOT / "assets/manifest.json").read_text("utf-8"))["assets"]
for item in manifesto:
    arq = ROOT / item["path"]
    if not arq.exists():
        erros.append(f"asset ausente: {item['path']}")
        continue
    dados = arq.read_bytes()
    git = hashlib.sha1(b"blob %d\0" % len(dados) + dados).hexdigest()
    if git != item.get("git_blob_sha1") or len(dados) != item.get("size_bytes"):
        erros.append(f"asset diferente do manifesto: {item['path']}")
poses = ROOT / "assets/brand/nox/poses"
catalogo = (poses / "catalogo.json").read_text("utf-8")
registrados = {i["path"] for i in manifesto}
assert len(list(poses.glob("*.png"))) >= 36
for png in poses.glob("*.png"):
    if f'"{png.name}"' not in catalogo:
        erros.append(f"pose fora do catálogo: {png.name}")
    if png.relative_to(ROOT).as_posix() not in registrados:
        erros.append(f"pose fora do manifesto: {png.name}")

if erros:
    print("\n".join(erros))
    sys.exit(1)
print(f"OK: {plugin}, {len(skills)} skills, {len(agentes)} agentes")
