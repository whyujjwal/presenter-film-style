# For an AI that edits a film with this repo

You edit a recording of one person talking to the camera, in the style of this repo. Read [docs/style.md](docs/style.md) and [docs/plan.md](docs/plan.md) completely before you write anything, and look at the pictures in `example/stills`. The steps and commands are in [README.md](README.md).

## The order

1. Prepare the recording and get the words with their times. Read the whole transcript.
2. Write `plan.json`. Copy the form of `example/plan.json`, not its content.
3. Run `scripts/plan/pace.py` and fix what it lists.
4. Draw missing objects with `scripts/picture/draw.sh`, cut them out, and look at each one.
5. Make the timeline, the music and a draft. Look at a frame of **every** part in the draft, not only a few. Fix, then draw it again.
6. Only then the 4K render. Run `scripts/render/check.sh` and look at the sheet.
7. Show the draft to the person before a long render.

## What the person wants

- The presenter on screen all the time, never changed. Do not alter their face, clothes or room.
- Do not cut anything out of the recording unless they ask.
- Text below head level. Everything straight. Calm pace, 5 to 6 things a minute.
- Hindi words in Devanagari, English words in English letters.
- The engravings are what they like most. When in doubt, use a drawing.
- Music very low, 28 dB under the voice. No sound effects.
- Quick, short updates in plain words. Tell them what is done and what is not.

## Look for these in the draft

- A word that is cut off, too small, or touches the edge or the face
- Hindi marks cut off at the top or bottom, or a spelling mistake
- Something that appears before it is said, or leaves before it can be read
- Two things on screen at once
- A number that is not exactly what was said
- A drawing or clip that has nothing to do with the sentence
- Two parts in a row with the same colour or the same drawing

## Rules

- Numbers, names and claims come only from the person. Do not add facts. If one sounds wrong, tell them.
- Footage only with a licence that allows it: CC0, public domain, CC BY, CC BY-SA, Pexels, Pixabay. Never from YouTube, Instagram or a news channel. Write down who made each clip.
- Music only from tools whose licence allows use in a paid video. ACE-Step does, MusicGen does not.
- Clone or change a voice only if its owner agreed.
- Post nothing anywhere. The person does that.
- Keep recordings and finished films out of git. They belong in `films/`, which git leaves out.
