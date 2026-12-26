"""Validar uma instalação isolada que contém apenas um canal temporário."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile

repo = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    plugin = root/"plugins/channel-studio"
    shutil.copytree(repo/"plugins/channel-studio", plugin, ignore=shutil.ignore_patterns("canais", "__pycache__"))
    shutil.copytree(repo/".claude-plugin", root/".claude-plugin")
    (root/"scripts").mkdir()
    script = root/"scripts/validar.py"
    shutil.copyfile(repo/"scripts/validar.py", script)
    channel = plugin/"canais/atlas-teste"
    channel.mkdir(parents=True)
    context = channel/"atlas-teste_contexto.md"
    context.write_text("# Atlas\nFrançais. Photographies fixes, coupes franches, sans voix ni personnage.", encoding="utf-8")
    subprocess.run([sys.executable, str(script)], check=True, cwd=root)
    sys.path.insert(0, str(plugin/"scripts"))
    from canais import selecionar
    extra = plugin/"canais/novo-teste"
    extra.mkdir()
    arquivo = extra/"novo-teste_contexto.md"
    arquivo.write_bytes(bytes([255]))  # leitura indevida falha em UTF-8
    assert selecionar(plugin) == {"acao":"selecionar", "opcoes":["atlas-teste","novo-teste"]}
    assert selecionar(plugin, ativo=channel.name)["contexto"] == context.read_text("utf-8")
    assert selecionar(plugin, "inexistente", channel.name)["acao"] == "selecionar"
    # Resolver pelo mesmo comando indicado pela entrada de auditoria instalada.
    entry = (plugin/"skills/conformidade-youtube/SKILL.md").read_text("utf-8")
    assert "${CLAUDE_PLUGIN_ROOT}/scripts/canais.py" in entry
    def resolver(*args):
        return json.loads(subprocess.check_output(
            [sys.executable, str(plugin/"scripts/canais.py"), *args], cwd=root))
    assert resolver(channel.name, extra.name)["contexto"] == context.read_text("utf-8")
    assert resolver("../novo-teste", channel.name)["acao"] == "selecionar"
    assert "contexto" not in resolver()
    try:
        selecionar(plugin, extra.name)
    except UnicodeDecodeError:
        pass
    else:
        raise AssertionError("O controle negativo precisa falhar quando selecionado")
    arquivo.write_text("Outro contexto", encoding="utf-8")
    assert selecionar(plugin,"NOVO-TESTE",channel.name)["contexto"] == "Outro contexto"
    context.rename(channel/"incorrect.md")
    result = subprocess.run([sys.executable, str(script)], cwd=root, capture_output=True, text=True)
    assert result.returncode and context.name in result.stderr
