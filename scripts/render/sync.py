"""Whether the voice in an uncut film still falls where it was recorded: sync.py film.mp4 voice.wav"""
import subprocess, sys
import numpy as np
from scipy.signal import correlate
R = 16000
def part(f, at, n):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(at), "-t", str(n), "-i", f, "-vn", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float); return x - x.mean()
length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sys.argv[2]], capture_output=True, text=True).stdout)
off = []
for at in np.linspace(5, length - 15, 18):
    a, b = part(sys.argv[1], at, 6), part(sys.argv[2], at, 6)
    n = min(len(a), len(b)); c = correlate(a[:n], b[:n], method="fft")
    off.append((np.argmax(c) - (n - 1)) / R * 1000)
print("voice against the recording, at 18 places: at most", round(max(map(abs, off)), 1), "ms apart", "" if max(map(abs, off)) < 20 else "LOOK AT THIS (expected when the film has cuts)")
