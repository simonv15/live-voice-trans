# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Live voice transcription tool for Mac M4 that records user speech and transcribes it locally using faster-whisper. English language only, optimized for Apple Silicon.

## Development Commands

### Setup
```bash
# Install dependencies
uv sync

# Run the application
uv run python main.py
```

### Package Management
This project uses `uv` for dependency management. All dependencies are defined in `pyproject.toml`.

## Architecture

### Technology Stack
- **sounddevice**: Audio recording with callback-based streaming
- **numpy**: Audio buffer handling (in-memory processing)
- **faster-whisper**: Whisper inference using CTranslate2 (optimized for Apple Silicon)
- **Model**: base.en (74MB, downloads automatically on first run to `~/.cache/huggingface/hub/`)

### Module Structure
```
src/
├── audio_recorder.py   # AudioRecorder class - handles microphone input via sounddevice
├── transcriber.py      # VoiceTranscriber class - manages WhisperModel and inference
└── config.py          # Configuration constants (MODEL_SIZE, SAMPLE_RATE, CHANNELS, etc.)

main.py                # CLI entry point - coordinates recording and transcription loop
```

### Key Design Decisions

**Audio Processing**
- Sample rate: 16kHz mono (Whisper's native format)
- In-memory numpy arrays (no temporary WAV files)
- VAD (Voice Activity Detection) filter enabled to remove silence

**User Interaction**
- Uses `input()` for ENTER key detection (maximum compatibility, no special permissions)
- Recording flow: Press ENTER → record → Press ENTER → transcribe → display

**Model Loading**
- Model initialization happens once at startup
- First run downloads model automatically (~74MB for base.en)
- No warm-up needed (first inference ~100-200ms slower, negligible for this use case)

**Error Handling**
- Graceful degradation: app stays running on errors
- Check for microphone availability on initialization
- Handle empty/short recordings (< 0.5 seconds)
- Display user-friendly messages, log technical details

## Code Conventions

### Core Principles

#### YAGNI (You Aren't Gonna Need It)
- Build features when needed, not speculatively
- Avoid premature optimization
- Keep components simple and focused
- Don't add functionality for hypothetical future requirements

#### KISS (Keep It Simple, Stupid)
- Prefer simple solutions over complex ones
- Clear code over clever code
- Minimal dependencies
- Straightforward logic over abstraction layers

#### DRY (Don't Repeat Yourself)
- Extract reusable components into utility modules
- Use centralized configuration via `src/config.py`
- Avoid duplicating business logic across modules

### Project-Specific Rules

**No Emojis**
- Never use emojis in code, comments, or user-facing messages
- Use plain text for all output (e.g., "Recording..." not "🎤 Recording...")

**Modular Structure**
- Keep audio recording logic separate from transcription logic
- Configuration constants belong in `src/config.py`
- Main CLI loop stays in `main.py`

## Platform-Specific Notes

**macOS Permissions**
- Application requires microphone access
- On first run, user may need to grant permissions via System Settings > Privacy & Security > Microphone
- Use `sounddevice.query_devices()` to check for available microphones

**Apple Silicon Optimization**
- faster-whisper automatically uses Metal via CTranslate2
- `compute_type="auto"` lets the library choose optimal settings for M-series chips
- Expected performance: ~4 seconds to transcribe 1 minute of audio on M4

## Model Configuration

Default model: `base.en`

Available models (change in `src/config.py`):
- `tiny.en` - 39MB, fastest but less accurate
- `base.en` - 74MB, good balance (default)
- `small.en` - 244MB, better accuracy
- `medium.en` - 769MB, excellent accuracy but slower

English-only models (.en suffix) are 10-15% faster and more accurate for English than multilingual variants.
