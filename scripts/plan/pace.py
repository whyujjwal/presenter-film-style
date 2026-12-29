"""Holds everything long enough to be read, and says where it cannot: pace.py about.json plan.json out.json

Counted in pictures at 30 a second, as the plan is. A thing stays 4.5 s, a full-screen line 3.5 s, and the last word
to appear on it 2.6 s. It never runs into the next thing or over the start of a chapter."""
import json, sys

HOLD, LINE, READ = 135, 105, 78
about, plan = (json.load(open(p)) for p in sys.argv[1:3])
words = about["words"]
start = lambda i: words[i]["start"]
end = lambda i: words[i]["start"] + words[i]["frames"]
shows = sorted(plan["shows"], key=lambda s: s["from"]["word"])
chapters = [c["at"]["word"] for c in plan["chapters"]][1:]
longer, sooner = [], []
for i, s in enumerate(shows):
    a, b = s["from"]["word"], s["to"]["word"]
    line = s["part"]["part"] == "quote"
    stops = [x["from"]["word"] for x in shows[i + 1:i + 2]] + [c for c in chapters if c > b]
    limit = min([start(x) for x in stops] or [end(len(words) - 1) + 99])
    gap, was = (20 if line else 40), b
    while b + 1 < len(words) and end(b) - start(a) < (LINE if line else HOLD) and end(b + 1) <= limit - gap:
        b += 1
    cues = [c["word"] for c in s["cues"]]
    if cues:
        while b + 1 < len(words) and end(b) - start(cues[-1]) < READ and end(b + 1) <= limit:
            b += 1
        if end(b) - start(cues[-1]) < READ:
            before = list(cues)
            for k in range(len(cues) - 1, -1, -1):
                stop = end(b) - READ - (len(cues) - 1 - k) * 14
                while cues[k] > a and start(cues[k]) > stop:
                    cues[k] -= 1
            if cues != before:
                sooner.append(s["id"])
        for c, k in zip(s["cues"], cues):
            c["word"] = k
    s["to"]["word"] = b
    if b != was:
        longer.append(s["id"])
plan["shows"] = shows
json.dump(plan, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
minutes = end(len(words) - 1) / 30 / 60
print(f"{len(shows)} things in {minutes:.1f} minutes, {len(shows) / minutes:.1f} a minute (aim for 5 to 6)")
print("held longer:", longer or "none", "| brought forward:", sooner or "none")
short = [(s["id"], round((end(s["to"]["word"]) - start(s["from"]["word"])) / 30, 1)) for s in shows
         if end(s["to"]["word"]) - start(s["from"]["word"]) < (LINE if s["part"]["part"] == "quote" else 120)]
print("still short, look at these:", short or "none")
row = [s["part"]["part"] for s in shows]
print("same part three times in a row at:", [shows[i]["id"] for i in range(2, len(row)) if row[i] == row[i - 1] == row[i - 2]] or "none")
