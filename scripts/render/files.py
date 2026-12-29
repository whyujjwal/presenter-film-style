"""Lists the media a timeline uses: files.py timeline.json media-folder

"file:recording" in the timeline is the file media/recording.mp4, "file:footage-market" is media/footage-market.mp4.
Writes media/files.json, which the renderer checks every file against."""
import hashlib, json, subprocess, sys
from pathlib import Path

timeline, media = json.load(open(sys.argv[1])), Path(sys.argv[2])
fps, nodes = timeline["fps"], {}

def look(x):
    if isinstance(x, dict):
        if isinstance(x.get("node"), str) and x["node"].startswith("file:"):
            nodes.setdefault(x["node"], set()).add(str(x.get("version", 1)))
        for v in x.values(): look(v)
    elif isinstance(x, list):
        for v in x: look(v)

look(timeline)
files, missing = {}, []
for node, versions in sorted(nodes.items()):
    found = [f for f in sorted(media.glob(node[5:] + ".*")) if f.suffix in (".mp4", ".mov", ".wav", ".webp", ".png", ".jpg")]
    if not found:
        missing.append(node[5:]); continue
    f = found[0]
    sha = hashlib.sha256()
    with open(f, "rb") as r:
        while part := r.read(1 << 22): sha.update(part)
    frames = 1
    if f.suffix in (".mp4", ".mov", ".wav"):
        s = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout
        frames = round(float(s) * fps)
    files[node] = {v: {"hash": sha.hexdigest(), "url": f.name, "frames": frames, "loudness": None} for v in versions}
    print(f.name, frames)
if missing:
    sys.exit("Missing in " + str(media) + ": " + ", ".join(missing))
json.dump(files, open(media / "files.json", "w"), indent=1)
