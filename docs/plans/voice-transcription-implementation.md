# Implementation Plan: Live Voice Transcription Tool

## Overview
Build a voice transcription tool for Mac M4 that records user speech and transcribes it using faster-whisper running locally.

## User Requirements
- Press ENTER to start/stop recording
- English language transcription
- Local processing (no cloud services)
- Modular code structure

## Architecture

### Project Structure
```
live-voice-trans/
├── src/
│   ├── __init__.py
│   ├── audio_recorder.py   # Recording logic with sounddevice
│   ├── transcriber.py      # Transcription with faster-whisper
│   └── config.py          # Configuration constants
├── main.py                # CLI entry point
├── pyproject.toml         # Dependencies
├── .gitignore
└── README.md
```

## Technology Stack
- **sounddevice**: Audio recording (cross-platform)
- **numpy**: Audio buffer handling
- **faster-whisper**: Whisper inference optimized for Apple Silicon
- **Model**: base.en (74MB, good balance of speed/accuracy for English)

## Implementation Steps

### 1. Update Dependencies (pyproject.toml)
Update the `dependencies` array in existing pyproject.toml to include:
- `sounddevice>=0.5.1`
- `numpy>=2.0.0`
- `faster-whisper>=1.1.0`

### 2. Create Configuration (src/config.py)
Define constants:
- `MODEL_SIZE = "base.en"` - Fast and accurate for English
- `SAMPLE_RATE = 16000` - Whisper's native sample rate
- `CHANNELS = 1` - Mono audio for speech
- `COMPUTE_TYPE = "auto"` - Let faster-whisper optimize for M4

### 3. Implement Audio Recorder (src/audio_recorder.py)
Class: `AudioRecorder`
- Method: `record()` - Records audio until user presses Enter
  - Uses sounddevice.InputStream with callback to collect audio chunks
  - Returns numpy array with recorded audio
  - Sample rate: 16kHz mono
  - Displays "Recording... Press ENTER to stop"

Error handling:
- Check for available microphone on initialization
- Handle empty recordings (< 0.5 seconds)
- Catch device errors during streaming
- Handle KeyboardInterrupt (Ctrl+C) gracefully

### 4. Implement Transcriber (src/transcriber.py)
Class: `VoiceTranscriber`
- Initialize WhisperModel in constructor (downloads model on first run)
- Optional: Add `warm_up()` method that runs dummy inference with 1s of silence
  - This pre-initializes Metal context on Mac M4
  - Reduces first real transcription latency by ~100-200ms
  - Trade-off: Adds 1-2s to startup time
  - **Recommendation: Skip warm-up** - the latency benefit is minimal for this use case
- Method: `transcribe(audio_data)` - Transcribes numpy audio array
  - Pass numpy array directly to faster-whisper (in-memory processing)
  - Use English language parameter
  - Enable VAD filter to remove silence
  - Return transcribed text as string

Error handling:
- Show "Downloading model..." on first run
- Handle transcription failures gracefully
- Log errors but keep app running

### 5. Update Main CLI (main.py)
Flow:
1. Initialize transcriber (loads model, shows progress)
2. Print instructions
3. Loop:
   - Wait for ENTER to start recording
   - Record audio
   - Transcribe audio
   - Display transcription with separator
   - Accept 'quit'/'q' to exit

Error handling:
- Wrap main loop in try/except to catch KeyboardInterrupt (Ctrl+C)
- Display clean exit message on interrupt
- Ensure graceful cleanup of resources

Display format:
```
=== Voice Transcription Tool ===
Model loaded: base.en

Press ENTER to record (or 'quit' to exit):
[User presses Enter]

Recording... Press ENTER to stop.
[User presses Enter]

Transcribing...

==================== TRANSCRIPTION ====================
This is the transcribed text from your speech.
========================================================
```

### 6. Create .gitignore
Exclude:
- `__pycache__/`
- `*.pyc`
- `.DS_Store`
- `*.wav` (any test audio files)

### 7. Update README.md
Sections:
- **Features**: Highlight local processing, fast transcription, Mac M4 optimized
- **Installation**: `uv sync` command
- **First Run**: Explain model download (~74MB)
- **Usage**: Step-by-step with screenshots of output
- **Model Options**: Table of available models (tiny, base, small, medium)
- **Troubleshooting**:
  - Microphone permissions on macOS
  - PortAudio dependency (usually bundled with sounddevice, but if issues arise: `brew install portaudio`)
  - Model download issues
  - Accuracy tips (speak clearly, reduce background noise)

## Critical Files to Create/Modify

1. `pyproject.toml` - Update dependencies array
2. `src/__init__.py` - Create empty file for package
3. `src/config.py` - Configuration constants
4. `src/audio_recorder.py` - Recording logic
5. `src/transcriber.py` - Transcription logic
6. `main.py` - Update CLI interface with full implementation
7. `.gitignore` - Exclude Python artifacts
8. `README.md` - Complete documentation

## Key Design Decisions

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Model | base.en | Best balance for English: ~4s per minute of audio on M4 |
| Audio format | 16kHz mono | Whisper's native format, reduces processing |
| Storage | In-memory numpy | No temp files, faster processing |
| Input | input() with ENTER | Maximum compatibility, no special permissions |
| Structure | Modular | Easier testing and future enhancements |
| Error handling | Graceful degradation | App stays running, clear error messages |

## Testing/Verification

After implementation, verify:

1. **Installation**
   ```bash
   uv sync
   uv run python main.py
   ```

2. **First run**
   - Model downloads automatically
   - Progress shown to user
   - Model cached for subsequent runs

3. **Basic flow**
   - Press Enter → recording starts
   - Speak: "This is a test of the transcription system"
   - Press Enter → recording stops
   - Transcription displays correctly

4. **Error scenarios**
   - Very short recording (< 1 second) - should handle gracefully
   - Silent recording - should transcribe as empty or minimal
   - Multiple recordings in one session - should work repeatedly
   - 'quit' command - should exit cleanly

5. **Quality check**
   - Clear speech transcribes accurately
   - Numbers and punctuation appear correctly
   - Long sentences (30+ seconds) work fine

## Success Criteria
- User can record and transcribe voice with 2 key presses (Enter to start, Enter to stop)
- Transcription accuracy > 90% for clear English speech
- Processing time < 5 seconds for 1 minute of audio on M4
- Clean error messages for common issues
- First-time setup takes < 5 minutes
