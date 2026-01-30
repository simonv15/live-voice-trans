"""Audio recording module using sounddevice."""

import sys
import threading
import numpy as np
import sounddevice as sd
from .config import SAMPLE_RATE, CHANNELS


class AudioRecorder:
    """Records audio from the microphone until user presses Enter."""

    def __init__(self):
        """Initialize the audio recorder and check for available microphone."""
        try:
            # Check for available input devices
            devices = sd.query_devices()
            default_input = sd.query_devices(kind='input')
            if default_input is None:
                raise RuntimeError("No microphone found. Please check your audio settings.")
        except Exception as e:
            raise RuntimeError(f"Failed to initialize audio recorder: {e}")

    def record(self):
        """
        Record audio until user presses Enter.

        Returns:
            numpy.ndarray: Recorded audio data as a 1D array.

        Raises:
            RuntimeError: If recording fails or recording is too short.
        """
        audio_chunks = []
        recording_event = threading.Event()

        def callback(indata, frames, time, status):
            """Callback function to collect audio chunks."""
            if status:
                print(f"Recording status: {status}", file=sys.stderr)
            audio_chunks.append(indata.copy())

        def wait_for_enter():
            """Wait for user to press Enter to stop recording."""
            input()
            recording_event.set()

        print("\nRecording... Press ENTER to stop.")

        try:
            # Start the input thread to wait for Enter key
            input_thread = threading.Thread(target=wait_for_enter, daemon=True)
            input_thread.start()

            # Start recording
            with sd.InputStream(
                samplerate=SAMPLE_RATE,
                channels=CHANNELS,
                callback=callback,
                dtype=np.float32
            ):
                # Wait until Enter is pressed
                recording_event.wait()

            # Join the input thread
            input_thread.join(timeout=0.1)

        except KeyboardInterrupt:
            print("\nRecording cancelled.")
            raise
        except Exception as e:
            raise RuntimeError(f"Recording failed: {e}")

        # Combine all audio chunks
        if not audio_chunks:
            raise RuntimeError("No audio was recorded.")

        audio_data = np.concatenate(audio_chunks, axis=0).flatten()

        # Check if recording is too short (< 0.5 seconds)
        duration = len(audio_data) / SAMPLE_RATE
        if duration < 0.5:
            raise RuntimeError(f"Recording too short ({duration:.1f}s). Please record at least 0.5 seconds.")

        return audio_data
