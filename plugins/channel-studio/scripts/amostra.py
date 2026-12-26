"""Folha 4x3 e candidatos a corte para arquivos locais confiáveis."""
import hashlib, json, math, re, subprocess, sys, tempfile
from pathlib import Path

def run(*args):
    return subprocess.run(args, check=True, capture_output=True, timeout=1800, text=True, errors="replace")

def sample(src, cache):
    src = src.resolve(strict=True)
    if not src.is_file():
        raise ValueError("arquivo local obrigatório")
    digest = hashlib.sha256()
    with src.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            digest.update(block)
    folder = cache / ("v1-" + digest.hexdigest())
    manifest = folder / "manifesto.json"
    if manifest.is_file() and (folder / "folha.jpg").is_file():
        return manifest
    cache.mkdir(parents=True, exist_ok=True)
    meta = json.loads(run("ffprobe","-v","error","-protocol_whitelist","file","-select_streams","v:0","-show_entries","format=duration:stream=width,height,avg_frame_rate","-of","json",str(src)).stdout)
    length = float(meta["format"]["duration"])
    if not meta["streams"] or not math.isfinite(length) or length <= 0:
        raise ValueError("vídeo sem duração válida")
    cmd = ["ffmpeg","-nostdin","-hide_banner","-nostats","-protocol_whitelist","file","-i",str(src),"-an"]
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        work = Path(tmp) / "result"
        work.mkdir()
        vf = f"fps=12/{length}:start_time=0,scale=256:-2,tile=4x3"
        run(*cmd,"-vf",vf,"-frames:v","1",str(work / "folha.jpg"))
        cuts = run(*cmd,"-vf","scale=256:-2,select='gt(scene,0.35)',showinfo","-f","null","-").stderr
        times = re.findall(r"pts_time:\s*([0-9.eE+-]+)", cuts)
        meta.update(sha256=digest.hexdigest(), amostras_s=[round(i*length/12,3) for i in range(12)], cortes_s=[float(t) for t in times[:200]], total_candidatos=len(times))
        (work / "manifesto.json").write_text(json.dumps(meta,indent=2),encoding="utf8")
        if not (work / "folha.jpg").stat().st_size:
            raise ValueError("folha vazia")
        work.rename(folder)
    return manifest

if __name__ == "__main__":
    print(sample(Path(sys.argv[1]),Path(sys.argv[2])))
