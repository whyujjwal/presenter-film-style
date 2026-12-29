# Thumbnail, title, description

![](../example/thumbnails/1%20-%2010,000%20mein%20sirf%204.jpg)

## The thumbnail

One idea, readable at phone size: the presenter large at one side, two to four words, one strong picture behind.

- 1920x1080 jpg, under 2 MB.
- The person comes from a sharp frame of the film, with a clear look on their face. Cut out on the Mac, **never redrawn or changed by an AI**, with a soft glow in the colour of the picture.
- Words in the lower part, white and one strong colour (`#FFD21F`), with a thick black edge. Same letters as in the film.
- The words add to the title, they do not repeat it.
- Keep the lower right corner free: YouTube puts the length there.

The background is made with Codex, like the drawings but without example pictures. The prompt is in [pictures/prompt-thumbnail.txt](../pictures/prompt-thumbnail.txt), the three used are in [pictures/thumbnail-plates.txt](../pictures/thumbnail-plates.txt). Always say which part of the picture stays empty for the person, and no words in it.

```bash
scripts/thumbnail/plate.sh sea "an endless sea of identical empty grey plastic chairs ... The left 45 percent is calm and dark, because a presenter will be placed in front of it."
```

Then put it together. 533.6 is the second in the film where the person looks best:

```bash
scripts/thumbnail/make.sh plates/sea/out.png "film.mp4" 533.6 "10,000 में" "सिर्फ़ 4" thumbnail.jpg
```

Two more settings can follow: the colour of the glow (`'#ffc02a'`) and of the big line (`FFD21F`). This makes the layout of number 1. All six are in [example/thumbnails](../example/thumbnails).

Make several, look at them side by side at phone size, and let YouTube test the best three.

## The title

Under about 60 letters, the strongest words first, a question or a surprising number the film really answers. Hindi and English mixed as people search for it.

## The description

1. Two lines that say what one learns, because only these show before "more".
2. Timestamps. The first is 0:00, at least three, each at least 10 seconds long. YouTube makes chapters of them.
3. The question from the end of the film, so people comment.
4. Credits for footage and music, from the film's credits file.

The film's timestamps: 0:00, 1:19, 2:01, 2:44, 3:02, 3:43, 4:03, 5:05, 5:31, 6:00, 6:51, 8:05, 9:06, 10:46, 11:43.
