Sentence lists: `th0.txt` and `ko0.txt` are the first batch, `th1.txt` and `ko1.txt` the second.
Format: `sentence with {hidden word}|English|meaning|word type|optional wrong choices`. Lines starting with `#` set the topic.

- `render_new.py`: records a list and checks each clip with speech recognition
- `fix.py`: re-records words that the voice misread
- `pack.py`: adds romanization and writes the site's JSON files

The scripts expect the voice and recognition models from the sherpa-onnx releases, and their paths are set in `common.py`.
