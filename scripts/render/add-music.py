"""Puts the finished score under the film: add-music.py film.json out.json. The score is media/score.wav."""
import json, sys
t = json.load(open(sys.argv[1]))
last = sum(s["frames"] for s in t["scenes"]) - 1
t["music"] = {"source": {"node": "file:score", "version": 1}, "volume": 1.0, "underSpeech": 1.0,
              "curve": [{"frame": 0, "volume": 1.0}, {"frame": last, "volume": 1.0}]}
json.dump(t, open(sys.argv[2], "w"), ensure_ascii=False)
