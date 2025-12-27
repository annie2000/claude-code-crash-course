import pygame
import os


def play_sound():
    """Play the Stern-Ave-48.wav sound file."""
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    sound_file = os.path.join(script_dir, "Stern-Ave-48.wav")

    # Check if the sound file exists
    if not os.path.exists(sound_file):
        print(f"Error: Sound file not found at {sound_file}")
        return

    # Initialize pygame mixer
    pygame.mixer.init()

    try:
        # Load and play the sound
        pygame.mixer.music.load(sound_file)
        pygame.mixer.music.play()

        print(f"Playing sound: {sound_file}")

        # Wait for the sound to finish playing
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        print("Sound finished playing!")

    except Exception as e:
        print(f"Error playing sound: {e}")
    finally:
        pygame.mixer.quit()


def main():
    print("Hello from cursor!")
    play_sound()


if __name__ == "__main__":
    main()
