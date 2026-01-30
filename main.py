"""Main CLI entry point for the voice transcription tool."""

import sys
from src.audio_recorder import AudioRecorder
from src.transcriber import VoiceTranscriber


def main():
    """Main application loop."""
    print("=== Voice Transcription Tool ===")

    try:
        # Initialize components
        transcriber = VoiceTranscriber()
        recorder = AudioRecorder()

        print("Press ENTER to record (or 'quit' to exit):")

        # Main loop
        while True:
            try:
                # Wait for user input
                user_input = input().strip().lower()

                # Check for quit command
                if user_input in ['quit', 'q']:
                    print("\nExiting. Goodbye!")
                    break

                # Record audio
                audio_data = recorder.record()

                # Transcribe audio
                transcription = transcriber.transcribe(audio_data)

                # Display transcription
                print("\n" + "=" * 20 + " TRANSCRIPTION " + "=" * 20)
                print(transcription)
                print("=" * 54 + "\n")

                print("Press ENTER to record (or 'quit' to exit):")

            except RuntimeError as e:
                # Handle recoverable errors
                print(f"\nError: {e}")
                print("Press ENTER to try again (or 'quit' to exit):")
                continue
            except KeyboardInterrupt:
                # Handle Ctrl+C gracefully
                print("\n\nInterrupted. Exiting...")
                break

    except Exception as e:
        # Handle initialization errors
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
