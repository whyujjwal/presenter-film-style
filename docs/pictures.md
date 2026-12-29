# The drawings

Black and white objects that look like fine stipple engravings cut out of an old magazine. The colour comes from the disc behind them, never from the drawing.

![](../example/stills/drawing-pump.jpg)

## How they were made

| | |
| --- | --- |
| Tool | Codex 0.179 (`codex exec`), with its built-in image generation. No API key, a ChatGPT plan |
| Model | `gpt-6.3-astra`, as Codex showed it at the time |
| Style | Two example pictures sent along with every prompt |
| Background | Flat magenta `#FF00FF`, taken away afterwards |
| Result | Grey webp with transparency, at most 1000 px |

**The example pictures matter most.** They keep all drawings looking like one set. Always send the same two: [bell](../pictures/reference/bell.png) and [shed](../pictures/reference/shed.png). (The very first drawings used two other pictures of the same kind. These two came out of that and replace them.)

## The prompt

It is in [pictures/prompt-engraving.txt](../pictures/prompt-engraving.txt). Only `{WHAT}` changes:

> Draw this one object: **{WHAT}**. No coloured disc, no paper, no arrows, no words, no logos, no people's faces.

All 22 descriptions of the film are in [pictures/objects.txt](../pictures/objects.txt).

## Writing a good description

- One object, said plainly: what it is, its material, its age, and from which side it is seen. "a vintage 1950s petrol pump with a round globe on top and a hose, front view"
- Make it belong to the country: "a small Indian cloth shop front ... kurtas on hangers", "an old Indian roadster bicycle".
- Say **blank signboard** or **no lettering anywhere** where a sign would be. Otherwise it writes nonsense.
- No faces. People from behind, or only their hands.
- An idea needs an object that means it:

| Idea | Object |
| --- | --- |
| Money that is stuck | Banknotes in a chain with a padlock |
| Growth | A sapling out of a heap of coins |
| Going public (IPO) | The brass bell |
| Founder and investor | A wooden office chair and a leather armchair |
| Leaving home for work | A metal trunk with bedding on top |
| Starting small | A bicycle with sacks, a tin-roof shed |
| A partner | A handshake, one kurta sleeve and one suit sleeve |

## Making new ones

One, into `drawn/tractor/out.png`:

```bash
scripts/picture/draw.sh tractor "an old Indian farm tractor, three-quarter view"
```

A whole list, six at a time (a line is `name|what to draw`):

```bash
scripts/picture/draw-all.sh pictures/objects.txt
```

Then take the magenta away:

```bash
python3 scripts/picture/cutout.py drawn pictures/drawings
```

Look at every one before using it: is it whole, is it grey, are there strange letters, are the hands right? Draw it again if not.

## Using them in a plan

The 22 here are built into Comet Edits. Write their name as the `motif`: `"motif": "shop"`. For a new one, put the file in the film's media folder as `drawing-tractor.webp` and write this in the moment:

```json
"motif": "none",
"picture": { "node": "file:drawing-tractor", "version": 1 }
```

Comet Edits can also draw them itself, in the library of a project. It uses the same way, with six styles to choose from. Engraved is this one.
