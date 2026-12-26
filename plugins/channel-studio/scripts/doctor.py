import argparse, os, platform, shutil, subprocess
profiles = {"video":["ffmpeg","ffprobe"], "web":["node","npm"], "voz":["whisper","whisper-cli"], "3d":["blender"]}
parser = argparse.ArgumentParser()
parser.add_argument("profiles", nargs="*")
args = parser.parse_args()
print(platform.system(), platform.machine(), "CPU", os.cpu_count(), "livre GiB", shutil.disk_usage(".").free // 2**30)
for profile in args.profiles:
    if profile not in profiles:
        parser.error("perfil desconhecido")
    for tool in profiles[profile]:
        path = shutil.which(tool)
        print(tool, path or "fora do PATH")
        if path and not tool.startswith("whisper"):
            try:
                r = subprocess.run([path, "-version" if profile=="video" else "--version"], capture_output=True, timeout=10, text=True, errors="replace")
                print(r.returncode, (r.stdout or r.stderr)[:120].split("\n")[0])
            except (OSError, subprocess.TimeoutExpired) as error:
                print(str(error)[:120])
