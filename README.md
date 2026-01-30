# Live Voice Transcription Tool

Local voice transcription for Mac using faster-whisper. Press ENTER to record, press ENTER to transcribe.

## Setup

```bash
uv sync
uv run python main.py
```

First run downloads the model (~74MB).

## Usage

1. Press ENTER to start recording
2. Speak into your microphone
3. Press ENTER to stop
4. View your transcription
5. Type 'quit' to exit

## Requirements

- Mac with Apple Silicon
- Python 3.13+
- Microphone permissions enabled

## Model Options

Edit `MODEL_SIZE` in `src/config.py`:

- `tiny.en` - 39MB, fastest
- `base.en` - 74MB, good balance (default)
- `small.en` - 244MB, better accuracy
- `medium.en` - 769MB, best accuracy

## Troubleshooting

**No microphone found**: Enable microphone permissions in System Settings > Privacy & Security > Microphone

**Audio errors**: Install PortAudio with `brew install portaudio`
