# The edit plan

A plan is one file that says what stands beside the person, from which word to which word. The real one is [example/plan.json](../example/plan.json), its words are in [example/about.json](../example/about.json).

Words are counted from 0. `from` and `to` are the first and last word during which it is on screen. `cues` are the words on which its pieces appear.

```json
{
  "id": "d4",
  "from": { "node": "file:recording", "word": 72 },
  "to":   { "node": "file:recording", "word": 87 },
  "depth": "full",
  "part": { "part": "moment", "lead": "एक आदमी, 10 साल से", "text": "कपड़ों की दुकान", "close": "", "items": [], "motif": "shop" },
  "cues": [ { "node": "file:recording", "word": 72 }, { "node": "file:recording", "word": 77 }, { "node": "file:recording", "word": 77 } ]
}
```

`depth` is `full` when the person goes into the box (or away, for a big line), and `front` when it stands in front of the full frame. Do not use `behind` in this style.

## The parts of this style

| Part | Depth | Fields | Cues | In the film |
| --- | --- | --- | --- | --- |
| `moment` | full | `lead` small words, `text` the big phrase, `close` small words after it, `items` up to four `{text, icon}`, `motif` the drawing | lead, text, close, then each item | 27 |
| `chart` | full | `kind` `dots` or `bars`, `title`, `unit`, `points` `[{label, value}]`, `mark` the one that counts | each point | 7 |
| `quote` | full | `text`, `by` | none | 7 |
| `list` | front | `title`, `rows` `[{text, mark}]`, mark is `cross`, `tick` or `number` | each row | 6 |
| `media` | full | `source`, `moving` true, `from` the frame it starts at, `fit` `full`, `caption` | none | 5 |
| `chips` | front | `items` `[{text, icon}]` | each item | 4 |
| `word` | front | `text` big, `lead` small | **text first**, then lead | 4 |
| `end` | full | `text`, `action`, `motif` | text, action | 2 |

For dots, the first point is the few and the second is all of them: 4 of 10,000.

Icons: check cross arrow star heart bell mail chat phone search play camera clock calendar money chart up down user users home globe pin book bolt fire leaf sun moon lock key gear code cloud music mic gift flag idea warning.

Drawings: bell bicycle coins exchange factory founder handshake investor ledger locked machine phone planting pump sapling school shed ship shop suitcase temple workers, and `chairs` for the founder and the investor side by side.

## The settings around them

| Field | Value | Why |
| --- | --- | --- |
| `look` | `collage-room` | This style |
| `shape` | `16:9` | YouTube |
| `energy` | `calm` | Soft movement, no punch zooms, no sound effects |
| `captions` | `none` | |
| `cuts` | each with `"kept": true` | Nothing is cut out |
| `chapters` | `[{at, title, motif}]`, 3 to 8 | The title says what one learns there |
| `fixes` | `[{word, text}]` | Words the transcript got wrong |
| `sounds` | `[]` | |

## Writing one

1. Read the whole transcript. Mark the 3 to 8 places where a new subject starts, and the 5 to 8 sentences the talk turns on.
2. Go thought by thought. For each, choose from "What to show for what" in [style.md](style.md).
3. Take the numbers only from what the person says. If something sounds wrong, tell them, do not correct it on screen.
4. Set each cue to the word where that thing is said.
5. Run `scripts/plan/pace.py`. It holds things longer where there is room and lists what is still too short. Take something out rather than hurry.
