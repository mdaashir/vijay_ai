from dotenv import load_dotenv
from pyht import Client, TTSOptions
from pydub import AudioSegment
import io
import os

# Load environment variables from .env file
load_dotenv()

# Fetch user ID and API key from environment variables
user_id = os.getenv('USER_ID')
api_key = os.getenv('USER_SECRET')

# Initialize the client
client = Client(user_id=user_id, api_key=api_key)

def talk(txt, output_file="output.wav"):
    try:
        options = TTSOptions(voice="s3://voice-cloning-zero-shot/084070b5-e3d8-431c-a0b6-edb09d7356d0/vijay-actor/manifest.json")

        # Request text-to-speech conversion
        audio_generator = client.tts(txt, options)

        # Convert the generator to a list of bytes
        audio_bytes = b''.join(audio_generator)

        # Create an AudioSegment directly from the bytes
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format='wav')

        # Save the audio to a file
        audio.export(output_file, format="wav")
        print(f"Audio successfully saved to {output_file}")
        exit()

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    talk("Hi nanba nanbi ellarukum vanakam", "try.wav")