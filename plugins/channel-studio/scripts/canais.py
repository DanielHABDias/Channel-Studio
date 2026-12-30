"""Descobre os pacotes por metadados e abre apenas um contexto selecionado."""
import json
import hashlib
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
    arquivo = opcoes[ident]
    dados = arquivo.read_bytes()
    return {"acao": "continuar", "id": ident, "contexto": dados.decode("utf-8"),
            "caminho": arquivo.relative_to(root).as_posix(),
            "revisao": hashlib.sha256(dados).hexdigest()}


def lacunas_entrada(canal, *, formato_ambiguo=False, video_completo=False,
                    modo=None, precisa_ferramenta=False, ferramenta=None):
    """Campos interpretados pelo coordenador; não interpreta linguagem natural nem concede permissão."""
    lacunas = []
    if canal == "selecionar":
        lacunas.append("canal")
    elif canal == "localizar":
        lacunas.append("localizacao_contexto")
    if formato_ambiguo:
        lacunas.append("formato")
    if video_completo and modo not in ("normal", "automatico"):
        lacunas.append("modo")
    # A ferramenta pode ser definida pelo pacote ainda não selecionado.
    if precisa_ferramenta and canal == "continuar" and not ferramenta:
        lacunas.append("ferramenta")
    return lacunas

if __name__ == "__main__":
    print(json.dumps(selecionar(Path(__file__).resolve().parents[1], *sys.argv[1:]), ensure_ascii=False))
