"""Gives the recording its short name in the words file: words.py about.json"""
import json, sys
text = open(sys.argv[1]).read()
about = json.loads(text)
about = json.loads(text.replace(about["source"]["node"], "file:recording"))
about["people"] = []  # The person is never cut out in this style.
json.dump(about, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(about["words"]), "words")
print(" ".join(f"[{i}] {w['text']}" if i % 10 == 0 else w["text"] for i, w in enumerate(about["words"])))
