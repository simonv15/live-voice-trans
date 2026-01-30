"""Configuration constants for the voice transcription tool."""

# Model configuration
MODEL_SIZE = "base.en"  # Fast and accurate for English
COMPUTE_TYPE = "auto"  # Let faster-whisper optimize for M4

# Audio recording configuration
SAMPLE_RATE = 16000  # Whisper's native sample rate (Hz)
CHANNELS = 1  # Mono audio for speech
