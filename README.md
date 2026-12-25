# Thai and Korean cloze

A fill-in-the-blank trainer for intermediate Thai and beginner Korean, with recorded audio, spaced review and a progress page.

Live site: https://pierreblak.github.io/thai-korean-cloze/

## What the files are

- `index.html`: the whole app
- `th.json`, `ko.json`: the sentences, one per line
- `th.mp3`, `th-1.mp3`, `ko.mp3`, `ko-1.mp3` and so on: the recordings, in packs
- `source/`: the sentence lists and the scripts that record and check the audio

Study progress is stored in each visitor's browser. It is never sent to this repository.

## Adding sentences without losing progress

Progress is tied to each sentence's `id`. Always add new sentences at the end, and never change or reuse an existing `id`. New recordings go in a new pack with the next number, set in the sentence's `f` field. The two numbers after each clip in `a` are its start and length in bytes.

To retire a sentence, leave its `id` unused. Do not renumber the rest.

## Audio credits

Thai voice: Paradee, from PyThaiTTS (Apache 2.0). Korean voice: Supertonic 3 by Supertone.
