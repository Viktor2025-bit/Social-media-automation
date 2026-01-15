import re
import os
import asyncio
# Import the function from our existing bot
from voiceover_bot_edge import generate_voiceover_edge

SCRIPT_PATH = r"c:\Users\Hp\Desktop\social media\Finance Channel\02_Scripts\7_ai_tools_wealth_2026.md"

def clean_script(text):
    # Remove markdown headers (## HOOK)
    text = re.sub(r'#.*', '', text)
    # Remove visual cues inside parentheses ((Visual: ...))
    text = re.sub(r'\(Visual:.*?\)', '', text)
    text = re.sub(r'\*\*\(Visual:.*?\)\*\*', '', text)
    # Remove "Voiceover:" labels
    text = re.sub(r'\*\*Voiceover:\*\*', '', text)
    text = re.sub(r'Voiceover:', '', text)
    # Remove extra whitespace
    text = re.sub(r'\n+', '\n', text).strip()
    return text

async def main():
    if not os.path.exists(SCRIPT_PATH):
        print(f"Error: Script file not found at {SCRIPT_PATH}")
        return

    with open(SCRIPT_PATH, "r", encoding="utf-8") as f:
        raw_text = f.read()

    clean_text = clean_script(raw_text)
    print("--- TEXT TO SPEAK ---")
    print(clean_text[:200] + "...")
    print("---------------------")

    # Generate full audio
    await generate_voiceover_edge(clean_text, "full_video_1_voiceover.mp3")

if __name__ == "__main__":
    if os.name == "nt":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
