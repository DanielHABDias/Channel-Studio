#!/usr/bin/env python3
"""Valida a integridade do acervo 2D e o catálogo; inspeção de identidade é visual."""
from pathlib import Path
from PIL import Image
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
CHANNEL = ROOT.parents[2]
EXPECTED = set(["acenando","analisando-provas","apontando","apontando-b","apontando-cima","apontando-diagonal-baixo-direita","apontando-diagonal-baixo-esquerda","apontando-diagonal-cima-direita","apontando-diagonal-cima-esquerda","apontando-esquerda","arminha","assustado","bracos-abertos","bracos-cruzados","cabeca-quente","calma","chocado-silencio","cochichando","comemorando","contando-historia","desconfiado","detetive-chapeu","detetive-pista","digitando","emocionado","esgotado","explicando","explicando-b","explicando-centro","facepalm","high-five","ideia","investigativo","joinha","julgando","mao-na-cabeca","maos-na-cintura","ombros","parado","pensando","pensando-b","rindo","segurando-emocao","triste"])
DIRECTIONS = {
    "apontando-diagonal-cima-esquerda": "cima-esquerda",
    "apontando-diagonal-cima-direita": "cima-direita",
    "apontando-diagonal-baixo-esquerda": "baixo-esquerda",
    "apontando-diagonal-baixo-direita": "baixo-direita",
    "apontando-esquerda": "esquerda",
    "apontando-cima": "cima",
}


def assert_png(path, dimensions, require_alpha):
    with Image.open(path) as image:
        assert image.format == "PNG", path
        image.verify()
    with Image.open(path) as image:
        assert image.size == (dimensions["width"], dimensions["height"]), path
        if require_alpha:
            assert "A" in image.getbands() or "transparency" in image.info, path
            alpha = image.convert("RGBA").getchannel("A")
            assert alpha.getextrema()[0] == 0 and alpha.getextrema()[1] >= 240, path
            hist = alpha.histogram()
            # Exige fundo efetivamente transparente e personagem preenchido,
            # não apenas um pixel vazio ou imagem quase invisível.
            assert hist[0] > image.width * image.height * 0.01, path
            assert sum(hist[240:]) > image.width * image.height * 0.01, path
            assert alpha.getbbox(), path


def main():
    catalog = json.loads((ROOT / "poses/catalogo.json").read_text("utf-8"))
    poses = catalog["poses"]
    actual = {p.stem for p in (ROOT / "poses").glob("*.png")}
    assert EXPECTED <= actual == set(poses), (EXPECTED - actual, actual ^ set(poses))
    assert catalog["canonica"] == "parado.png"
    for pose, entry in poses.items():
        assert re.fullmatch(r"[a-z0-9-]+", pose), pose
        assert entry["arquivo"] == pose + ".png", pose
        assert entry["gesto"].strip() and entry["tons"], pose
        assert set(entry["tons"]) <= set(catalog["tons"]), pose
        if pose in DIRECTIONS:
            assert entry["direcao_tela"] == DIRECTIONS[pose], pose
    manifest = json.loads((CHANNEL / "assets/manifest.json").read_text("utf-8"))["assets"]
    paths = [x["path"] for x in manifest]
    assert len(paths) == len(set(paths))
    entries = {x["path"]: x for x in manifest}
    ref = [x for x in manifest if x["kind"] == "mascot-reference" and x["id"].endswith(".canonical")]
    assert len(ref) == 1 and Path(ref[0]["path"]).name == catalog["canonica"]
    pose_files = {p.relative_to(CHANNEL).as_posix() for p in (ROOT / "poses").glob("*.png")}
    manifest_poses = {x["path"] for x in manifest if x["kind"] in ("mascot-reference", "mascot-pose")}
    assert pose_files == manifest_poses
    hashes = set()
    for p in sorted(pose_files):
        item = entries[p]
        path = CHANNEL / p
        raw = path.read_bytes()
        assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == item["git_blob_sha1"], path
        assert len(raw) == item["size_bytes"], path
        assert item["mime_type"] == "image/png" and item["alpha_supported"] is True
        assert item["git_blob_sha1"] not in hashes, f"Pose duplicada: {path}"
        hashes.add(item["git_blob_sha1"])
        assert_png(path, item["dimensions"], require_alpha=True)
    sheet = (ROOT / "prancha-poses.png").relative_to(CHANNEL).as_posix()
    entry = entries[sheet]
    assert entry["kind"] == "mascot-pose-sheet"
    assert_png(CHANNEL / sheet, entry["dimensions"], require_alpha=False)
    assert entry["poses"] == sorted(poses), "Prancha desatualizada"
    print(f"OK: {len(actual)} poses PNG sem duplicatas, catálogo, referência e prancha. Identidade depende de inspeção visual.")

if __name__ == "__main__":
    main()
