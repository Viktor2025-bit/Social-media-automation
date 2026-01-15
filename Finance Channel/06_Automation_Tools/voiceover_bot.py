import os
import json
import requests
import sys

# Load Config
CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")

def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def generate_voiceover(text, output_filename="voiceover.mp3"):
    config = load_config()
    api_key = config.get("ELEVENLABS_API_KEY")
    voice_id = config.get("VOICE_ID", "21m00Tcm4TlvDq8ikWAM") # Default voice

    if not api_key or "your_" in api_key:
        print("ERROR: Please set your ELEVENLABS_API_KEY in config.json")
        return

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": api_key
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.5
        }
    }

    print(f"Generating voiceover for: '{text[:30]}...'")
    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        # Save audio
        output_path = os.path.join(r"c:\Users\Hp\Desktop\social media\Finance Channel\03_Audio", output_filename)
        with open(output_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
        print(f"SUCCESS: Audio saved to {output_path}")
    else:
        print(f"ERROR: {response.text}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        text_input = " ".join(sys.argv[1:])
    else:
        # Default text for testing
        text_input = "This is a test of the automated finance channel voiceover system. We are using AI to generate wealth."
    
    generate_voiceover(text_input)
