"""Validar uma instalação isolada que contém apenas um canal temporário."""
from pathlib import Path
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
    context.rename(channel/"incorrect.md")
    result = subprocess.run([sys.executable, str(script)], cwd=root, capture_output=True, text=True)
    assert result.returncode and context.name in result.stderr
