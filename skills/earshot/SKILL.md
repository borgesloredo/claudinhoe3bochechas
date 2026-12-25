---
name: earshot
description: "Use when a video, app or game needs a sound effect made from words."
license: MIT
metadata:
  hermes:
    source: https://github.com/Leonxlnx/earshot
    related_skills: [sound-effects, media-use]
---

# earshot

Turns a request in words into a sound file. 922 designs, CPU only, no key, no model for making sounds. Output is free for commercial use without credit.

## Setup

`python3 -m venv .venv && .venv/bin/pip install "git+https://github.com/Leonxlnx/earshot"` (the name `earshot` on PyPI is another project). ffmpeg is needed for mp3, ogg and webm. On the Hermes server the command is `/opt/data/workspace/tools/earshot/.venv/bin/earshot`; use `EARSHOT_THREADS=2` and `nice -n 19`.

## Use

- One sound: `earshot make "a whoosh for a transition" -o whoosh.wav`
- Family for a video: `earshot make --set film -o sfx/`; own list: `earshot make --spec list.json -o sfx/`
- Search: `earshot sounds --search whoosh`; exact pick: `--sound whoosh/fast`
- Not in the catalogue: `earshot build "WORDS" -o x.wav --part "..." --part "..."`

## Rules

1. **Write the request in English.** Portuguese returns a guess.
2. Read the answer line. Use the file only if it says `clean`. `earshot makes no X` means the file is a stand-in, not the thing.
3. Sync on `peak at`: start the file at the cue time minus that value.
4. Two to five effects in a music-led video. Most cuts get no sound.
5. No speech, no songs. Do not claim how a sound sounds: a person listens before publishing.
6. The listening commands (`rank`, `timeline`, `critique`) need the `listen` extra, about 2.2 GB of models. Not installed on the Hermes server.
7. Never run `earshot llm`: it uploads audio to Google.

Full guide in `references/manual.md`; measured study of 39 motion videos in `references/motion-sfx-study.md`.
