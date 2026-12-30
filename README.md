# Presenter film style

Everything needed to edit another video the way "Founder ki kursi" was edited: one person talking to the camera, engraved drawings, a few big words in Hindi and English, and quiet music.

![A drawing beside the presenter](example/stills/drawing-shed.jpg)

| Read this | For |
| --- | --- |
| [docs/style.md](docs/style.md) | The rules: layout, colours, letters, pace, words, what to avoid |
| [docs/plan.md](docs/plan.md) | How an edit is written down, part by part |
| [docs/pictures.md](docs/pictures.md) | The Codex drawings: exact prompts, settings, cutting out |
| [docs/sound.md](docs/sound.md) | Voice and music: exact prompts, levels |
| [docs/thumbnail.md](docs/thumbnail.md) | Thumbnails, titles, description with timestamps |
| [AGENTS.md](AGENTS.md) | Hand this repo to Claude or Codex and it knows what to do |
| [example/](example) | The real plan of the film, its words with times, stills and thumbnails |

## The quick way

Open [Comet Edits](https://github.com/whyujjwal/comet-edits), add the recording to a project, and choose the style **Engraved teacher**. It holds the same rules, looks and drawings. Then change what you like in the editor.

The rest of this page is the way the film itself was made, with full control.

## What you need

- A Mac with `ffmpeg`, ImageMagick, Python 3, Rust, Node and Xcode's command line tools
- A copy of [comet-edits](https://github.com/whyujjwal/comet-edits), set up as its README says. It draws the film. Tell the scripts where it is: `export COMET=~/Developer/comet-edits`
- Codex, signed in with a ChatGPT plan, for new drawings (no API key)
- ACE-Step 1.5 for new music (here through [media-studio](https://github.com/whyujjwal/media-studio), `ms music gen`)
- The Python parts, in this folder: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`

## Step by step

Keep each film in `films/<name>/`. Git leaves that folder out, so recordings are never uploaded.

**1. Prepare the recording.** Always start from the best quality file there is.

```bash
scripts/render/prepare.sh ~/Downloads/recording.mp4 films/new
```

**2. Get the words with their times.** From the comet-edits folder. The first line prints a hash, the second uses it.

```bash
cargo run -p superedit-footage -- add ~/Developer/presenter-film-style/films/new/media/recording.mp4
```

```bash
cargo run -p superedit-footage -- about HASH > ~/Developer/presenter-film-style/films/new/about.json
```

Then give the recording its short name. This also prints the transcript with word numbers, for the next step.

```bash
python3 scripts/plan/words.py films/new/about.json
```

**3. Write the plan.** Read the whole transcript first. Then write `films/new/plan.json` like [example/plan.json](example/plan.json), following [docs/style.md](docs/style.md) and [docs/plan.md](docs/plan.md). An AI can do this step with [AGENTS.md](AGENTS.md).

**4. Check the pace.** Holds everything long enough to be read, and lists what is still too short.

```bash
python3 scripts/plan/pace.py films/new/about.json films/new/plan.json films/new/paced.json
```

**5. Draw what is missing.** 22 drawings are here already. See [docs/pictures.md](docs/pictures.md).

**6. Find footage.** Real clips from the country the person talks about, free to reuse (Pexels, Pixabay, CC0, CC BY). Save as `films/new/media/footage-<name>.mp4`, 1920x1080, and write down who made each one.

**7. Make the timeline**, counted in the recording's own pictures (25 a second here).

```bash
scripts/plan/timeline.sh films/new/about.json films/new/paced.json films/new/t30.json
```

```bash
python3 scripts/plan/fps.py films/new/t30.json films/new/voice.wav 25 films/new/t25.json
```

**8. Make the music** and put it under the voice. See [docs/sound.md](docs/sound.md).

```bash
python3 scripts/music/mix.py films/new/t25.json films/new/voice.wav music films/new/score.json films/new/media/score.wav
```

```bash
python3 scripts/render/add-music.py films/new/t25.json films/new/film.json
```

**9. Render.** First a draft, look at it, then the real one in 4K.

```bash
python3 scripts/render/files.py films/new/film.json films/new/media
```

```bash
scripts/render/render.sh films/new/film.json films/new/media films/new/draft.mp4 draft
```

```bash
scripts/render/render.sh films/new/film.json films/new/media "films/new/final 4K.mp4"
```

**10. Check it.** Loudness, whether the voice still fits, and 30 frames on one sheet. Look at the sheet.

```bash
scripts/render/check.sh "films/new/final 4K.mp4" films/new/voice.wav
```

**11. Thumbnail, title, description.** See [docs/thumbnail.md](docs/thumbnail.md).

## Render settings of the film

| | |
| --- | --- |
| Size | 3840x2160, 25 pictures a second, H.264 yuv420p bt709 |
| Quality | crf 14, at most 110 Mbit/s (it came out at 61), jpeg frames at 98 |
| Set by | `RENDER_FINE=1 RENDER_SCALE=2` in comet-edits |
| Sound | -14 LUFS, peaks at -2 dB |
| Length | 12:33, nothing cut from the recording |
| File | 5.8 GB, and a 236 MB 1080p copy for sending |

A long 4K render takes hours in one go. Three workers side by side are quicker: apply [patches/share-render.patch](patches/share-render.patch) in comet-edits with `git apply`, then put `WORKERS=3` in front of `render.sh`. A stopped render goes on where it was.

## What is not here

The recording, the finished film and the stock clips. The clips may be used in a film but not handed on as files, so [example/credits.txt](example/credits.txt) links to them instead.

The program that draws the film, comet-edits, is a private repo for now, so the timeline and render steps need access to it. The style rules, prompts, drawings, music and thumbnail steps work without it.
