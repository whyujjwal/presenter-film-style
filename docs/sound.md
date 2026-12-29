# Sound

The voice, and one quiet score. Nothing else: no whooshes, pops, thuds or stamps.

## The voice

As recorded, uncut and in step with the picture. The whole film is brought to -14 LUFS with peaks at -2 dB, which is what YouTube wants.

## The music

Four pieces of two minutes, made with ACE-Step 1.5. All have the same speed and key, so they join without a bump. [scripts/music/generate.sh](../scripts/music/generate.sh) makes them.

Every prompt ends with:

> 80 bpm, D major, instrumental background score for a teacher explaining, steady even volume from start to end, soft and unobtrusive, no drums hits, no risers, no drops, no vocals, clean warm studio recording

| Piece | Seed | Starts with | Plays in chapters |
| --- | --- | --- | --- |
| s1 | 11 | gentle felt piano arpeggios with a soft warm string pad and light plucked acoustic guitar, curious and hopeful documentary | 1 and 4 |
| s2 | 22 | soft pizzicato strings and marimba over a warm cello drone, light fingertip percussion, thoughtful business documentary | 2, 3 and 5 |
| s3 | 33 | warm santoor and felt piano over soft tanpura drone and gentle strings, light tabla, Indian documentary, homely and sincere | 6 and 7 |
| s4 | 44 | slow hopeful piano and warm swelling strings with soft acoustic guitar, sincere uplifting documentary ending | 8 |

## Under the voice

[scripts/music/mix.py](../scripts/music/mix.py) does this. Which piece plays from which chapter is in a small file like [example/score.json](../example/score.json).

- **28 dB below the voice.** 17 was too loud. For another level: `UNDER=24 python3 scripts/music/mix.py ...`
- The same loudness from start to end. It changes only where a chapter opens, in a slow join of 6 seconds that falls on the beat.
- Room for speech: a little less between 900 and 3400 Hz, nothing under 55 Hz, sharp attacks softened.
- 1 dB louder while nobody speaks, and 0.8 dB where a chapter opens. So slow that it is never heard.
- Fades in over 1.2 seconds and out over the last 3.2.

Listen on phone speakers and on headphones before you finish. Every word has to be clear without trying.
