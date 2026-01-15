import os
import sys
import asyncio
import edge_tts

# Voice options: "en-US-GuyNeural", "en-US-AriaNeural", "en-US-ChristopherNeural"
VOICE = "en-US-ChristopherNeural" 

async def generate_voiceover_edge(text, output_filename="voiceover.mp3"):
    output_path = os.path.join(r"c:\Users\Hp\Desktop\social media\Finance Channel\03_Audio", output_filename)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Generating voiceover using Edge TTS (Voice: {VOICE})...")
    
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(output_path)
    
    print(f"SUCCESS: Audio saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        text_input = " ".join(sys.argv[1:])
    else:
        text_input = "This is a test of the automated finance channel system."

    # Windows event loop policy fix for some environments
    if os.name == "nt":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    asyncio.run(generate_voiceover_edge(text_input))
