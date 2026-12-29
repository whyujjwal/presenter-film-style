"""Counts the timeline in the recording's own pictures, so that none is shown twice: fps.py timeline.json voice.wav 25 out.json

Comet Edits plans at 30 a second. Where a film has cuts, each one moves to the quietest picture close by."""
import json, sys, wave
import numpy as np

src, voice, fps, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
t = json.load(open(src))
share = fps / t["fps"]
w = wave.open(voice)
rate, last = w.getframerate(), round(w.getnframes() / w.getframerate() * fps)
v = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1) / 32768
loud = lambda k: 20 * np.log10(np.sqrt((v[max(0, int(k * rate / fps) - 480):int(k * rate / fps) + 480] ** 2).mean()) + 1e-6)
quiet = lambda k, lo, hi: min(range(max(0, k + lo), k + hi + 1), key=lambda x: (max(loud(x), -55), abs(x - k)))
p = lambda n: round(n * share)
one = len(t["scenes"]) == 1
for s in t["scenes"]:
    old, voice_ = s["frames"], s["voice"]
    voice_.setdefault("from", 0)
    first = p(voice_["from"])
    a0 = 0 if one else quiet(first, -3, 2)
    b0 = p(voice_["from"] + old) if s is t["scenes"][-1] else quiet(p(voice_["from"] + old), -2, 3)
    b0 = min(b0, last)
    n, d = b0 - a0, first - a0
    q = lambda x: p(x) + (d if x > 0 else 0)
    s["frames"] = n
    voice_["from"], voice_["frames"] = a0, n
    for x in voice_["words"]:
        a, b = q(x["start"]), q(x["start"] + x["frames"])
        x["start"] = min(a, n - 1)
        x["frames"] = max(1, min(b, n) - x["start"])
    for l in s["layers"]:
        c = l["content"]
        a, b = q(l["start"]), q(l["start"] + l["frames"])
        if l["start"] + l["frames"] >= old:
            b = n
        l["start"], l["frames"] = a, max(1, b - a)
        if c["kind"] in ("video", "person"):
            c["from"] = a0 + a
            continue
        c["from"] = p(c["from"])
        c["of"] = max(p(c["of"]), c["from"] + l["frames"])
        c["show"]["cues"] = [p(x) for x in c["show"]["cues"]]
        if "from" in c["show"]["part"]:
            c["show"]["part"]["from"] = p(c["show"]["part"]["from"])
    for m in s["talk"]["moves"]:
        a, b = q(m["start"]), q(m["start"] + m["frames"])
        m["start"], m["frames"] = a, max(1, b - a)
    if s["talk"].get("face"):
        s["talk"]["face"]["frame"] = p(s["talk"]["face"]["frame"])
t["fps"] = fps
if "talk" in t["style"]:
    t["style"]["talk"]["cadence"] = fps
json.dump(t, open(out, "w"), ensure_ascii=False)
n = sum(s["frames"] for s in t["scenes"])
print(n, "pictures,", n / fps, "seconds")
