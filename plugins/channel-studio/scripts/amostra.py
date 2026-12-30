"""Folha 4x3 e candidatos a corte para arquivos locais confiáveis."""
import argparse, hashlib, json, math, re, subprocess, sys, tempfile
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

def full_frames(src, cache):
    """Decode all frames of first video stream, no sampling or FPS conversion."""
    src = src.resolve(strict=True)
    if not src.is_file():
        raise ValueError("arquivo local obrigatório")
    sha = hashlib.sha256()
    with src.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            sha.update(block)
    cache.mkdir(parents=True, exist_ok=True)
    folder = cache / ("all-v1-" + sha.hexdigest())
    manifest = folder / "manifesto.json"
    if manifest.is_file():
        old = json.loads(manifest.read_text(encoding="utf8"))
        if old.get("frames") and all((folder / f["arquivo"]).is_file() for f in old["frames"]):
            return manifest
        raise ValueError("cache integral incompleto: use outro diretório de cache")
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        work = Path(tmp) / "result"
        work.mkdir()
        log = run("ffmpeg","-nostdin","-hide_banner","-nostats",
                  "-protocol_whitelist","file","-i",str(src),"-map","0:v:0","-an",
                  "-vf","scale='min(512,iw)':-2,showinfo","-fps_mode","passthrough",
                  "-start_number","0",str(work/"quadro-%08d.png")).stderr
        records = [{"index":int(i), "pts":int(pts), "segundos":float(t),
                    "arquivo":f"quadro-{int(i):08d}.png"}
                   for i, pts, t in re.findall(r"\bn:\s*(\d+)\s+pts:\s*(-?\d+)\s+pts_time:\s*([0-9.eE+-]+)",log)]
        if not records or [r["index"] for r in records] != list(range(len(records))):
            raise ValueError("índice de quadros decodificados incompleto")
        images = list(work.glob("quadro-*.png"))
        if len(images) != len(records) or not all((work/r["arquivo"]).is_file() for r in records):
            raise ValueError("quadros e PTS não correspondem")
        (work/"manifesto.json").write_text(json.dumps(
            {"sha256":sha.hexdigest(), "modo":"todos", "total_quadros":len(records),
             "frames":records, "analise_visual_concluida":False}, indent=2),encoding="utf8")
        work.rename(folder)
    return manifest

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo",type=Path)
    parser.add_argument("cache",type=Path)
    parser.add_argument("--todos-quadros", action="store_true")
    args=parser.parse_args()
    print((full_frames if args.todos_quadros else sample)(args.arquivo,args.cache))
