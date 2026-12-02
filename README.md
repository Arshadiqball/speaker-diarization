# Speaker Diarization

Speaker diarization turns. Each turn has a speaker, a start time, and the words they said.

People look this up as `speaker diarization github` when they want source code they can run, read, and change.

## Features

- Turns need a speaker and text.
- Times must move forward.
- turns_for() filters one speaker.
- A missing speaker is rejected.

## Quick start

```bash
python speaker_diarization.py
python test_speaker_diarization.py
```

## Example

```python
from speaker_diarization import Timeline
print(Timeline().add("Ada", 0, 1, "Hello").turns_for("Ada")[0]["text"])
```

## How it fits together

Pass diarization output into Timeline. The same speaker can appear more than once.

## Limits

The clustering model is upstream. This file stores and checks the turns.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
