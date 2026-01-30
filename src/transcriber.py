"""Voice transcription module using faster-whisper."""

import sys
import numpy as np
from faster_whisper import WhisperModel
from .config import MODEL_SIZE, COMPUTE_TYPE, SAMPLE_RATE


class VoiceTranscriber:
    """Transcribes audio using the faster-whisper library."""

    def __init__(self):
        """Initialize the Whisper model."""
        print(f"Loading model '{MODEL_SIZE}'...")
        print("(First run will download the model, ~74MB)")

        try:
            self.model = WhisperModel(
                MODEL_SIZE,
                device="auto",
                compute_type=COMPUTE_TYPE
            )
            print(f"Model loaded: {MODEL_SIZE}\n")
        except Exception as e:
            raise RuntimeError(f"Failed to load Whisper model: {e}")

    def transcribe(self, audio_data: np.ndarray) -> str:
        """
        Transcribe audio data to text.

        Args:
            audio_data: Numpy array of audio samples (float32, mono).

        Returns:
            str: Transcribed text.

        Raises:
            RuntimeError: If transcription fails.
        """
        print("Transcribing...")

        try:
            # Transcribe the audio
            # faster-whisper expects float32 numpy array
            segments, info = self.model.transcribe(
                audio_data,
                language="en",
                vad_filter=True,  # Remove silence
                beam_size=5
            )

            # Combine all segments into a single string
            transcription = " ".join(segment.text.strip() for segment in segments)

            return transcription.strip()

        except Exception as e:
            error_msg = f"Transcription failed: {e}"
            print(error_msg, file=sys.stderr)
            raise RuntimeError(error_msg)
