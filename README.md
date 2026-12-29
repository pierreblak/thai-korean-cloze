# Thai and Korean cloze

A fill-in-the-blank trainer for intermediate Thai and beginner Korean, with recorded audio, spaced review and a progress page.

Live site: https://pierreblak.github.io/thai-korean-cloze/

## What the files are

- `index.html`: the whole app
- `th.json`, `ko.json`: the sentences, one per line
- `th-g1.mp3`, `ko-g1.mp3` and so on: the recordings, in packs
- `qrcode.js`: draws the code for linking a phone (MIT license, Kazuhiko Arase)
- `source/`: the sentence lists and the scripts that record and check the audio

Study progress is stored in each visitor's browser and never sent to this repository. If a visitor turns on syncing, it is also kept in a secret gist in their own GitHub account.

The password screen is a light lock for casual visitors. It stores only a salted hash (`LOCK` in `index.html`), and the files in this repository are still public.

## Favorites

Tap Favorite after an answer (or press F), or next to any word in Words. Favorites can be practiced from the Topic menu and filtered in Words. They are saved in `m`, next to the progress, and sync with it.

## Look

The same cartoon style as Thai Vocab, with green skies for Thai and blue for Korean. The characters are drawn from the letters of the open-license Mali (Thai) and Jua (Korean) fonts.

## Sound effects

Drawn from plain tones in the browser, so there are no files to load. They can be turned off under Practice.

## Adding sentences without losing progress

Progress is tied to each sentence's `id`. Always add new sentences at the end, and never change or reuse an existing `id`. New recordings go in a new pack with a new file name, set in the sentence's `f` field. The two numbers after each clip in `a` are its start and length in bytes.

To retire a sentence, leave its `id` unused. Do not renumber the rest.

## Audio

Recorded with Google Cloud Text-to-Speech, Chirp 3 HD: Charon for Thai, Orus for Korean, both at 0.9 speed. Eleven very short words use an earlier voice: Paradee from PyThaiTTS (Thai) and Supertonic 3 by Supertone (Korean).
