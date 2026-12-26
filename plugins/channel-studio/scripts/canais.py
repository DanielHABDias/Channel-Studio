"""Descobre os pacotes por metadados e abre apenas um contexto selecionado."""
import json
from pathlib import Path
import sys

def selecionar(root, pedido=None, ativo=None):
    pasta = root / "canais"
    opcoes = {}
    if pasta.is_dir():
        for d in sorted(pasta.iterdir()):
            if d.is_symlink() or not d.is_dir():
                continue
            arquivo = d / (d.name + "_contexto.md")
            if not arquivo.is_symlink() and arquivo.is_file():
                opcoes[d.name] = arquivo
    escolha = pedido if pedido is not None else ativo
    ids = [i for i in opcoes if escolha and i.casefold() == escolha.casefold()]
    if len(ids) != 1:
        return {"acao": "selecionar" if opcoes else "localizar", "opcoes": list(opcoes)}
    ident = ids[0]
    return {"acao": "continuar", "id": ident, "contexto": opcoes[ident].read_text("utf-8")}

if __name__ == "__main__":
    print(json.dumps(selecionar(Path(__file__).resolve().parents[1], *sys.argv[1:]), ensure_ascii=False))
