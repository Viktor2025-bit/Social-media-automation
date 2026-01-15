import os
import random
import PIL.Image

if not hasattr(PIL.Image, 'ANTIALIAS'):
    PIL.Image.ANTIALIAS = PIL.Image.LANCZOS

from moviepy.editor import VideoFileClip, AudioFileClip, concatenate_videoclips

# Paths
ASSETS_DIR = r"c:\Users\Hp\Desktop\social media\Finance Channel\04_Video_Assets"
AUDIO_PATH = r"c:\Users\Hp\Desktop\social media\Finance Channel\03_Audio\full_video_1_voiceover.mp3"
OUTPUT_PATH = r"c:\Users\Hp\Desktop\social media\Finance Channel\04_Final_Exports\final_video_1.mp4"

def assemble_video():
    # 1. Load Audio
    print(f"Loading audio: {AUDIO_PATH}")
    if not os.path.exists(AUDIO_PATH):
        print("Error: Audio file not found!")
        return

    audio = AudioFileClip(AUDIO_PATH)
    target_duration = audio.duration
    print(f"Target Duration: {target_duration} seconds")

    # 2. Load Video Clips
    video_files = [f for f in os.listdir(ASSETS_DIR) if f.endswith(".mp4")]
    if not video_files:
        print("Error: No video clips found!")
        return
    
    # Shuffle to make it interesting
    random.shuffle(video_files)
    
    clips = []
    current_duration = 0
    
    print("Stitching clips...")
    
    # 3. Create Sequence
    idx = 0
    used_clips = set()
    
    while current_duration < target_duration:
        # Stop if we run out of unique clips to prevent repetition
        if idx >= len(video_files):
            print("Warning: Ran out of unique clips! Starting to reuse...")
            random.shuffle(video_files)
            idx = 0
            
        filename = video_files[idx]
        path = os.path.join(ASSETS_DIR, filename)
        
        try:
            clip = VideoFileClip(path)
            # Resize just in case (ensure 1080p)
            if clip.w != 1920 or clip.h != 1080:
                clip = clip.resize(newsize=(1920, 1080))
                
            # Remove audio from stock clip
            clip = clip.without_audio()
            
            # Trim if it's too long (keep clips dynamic, max 5 sec)
            if clip.duration > 5:
                clip = clip.subclip(0, 5)
                
            clips.append(clip)
            current_duration += clip.duration
            print(f"  Added: {filename} ({clip.duration}s)")
            
        except Exception as e:
            print(f"  Skipped bad clip {filename}: {e}")
            
        idx += 1

    # 4. Concatenate
    final_video = concatenate_videoclips(clips, method="compose")
    
    # 5. Trim to exact audio length
    final_video = final_video.subclip(0, target_duration)
    
    # 6. Add Audio
    final_video = final_video.set_audio(audio)
    
    # 7. Write File
    output_dir = os.path.dirname(OUTPUT_PATH)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    print(f"Rendering to {OUTPUT_PATH}...")
    # 'medium' preset is good balance of speed/quality
    final_video.write_videofile(OUTPUT_PATH, fps=24, preset="medium", codec="libx264", audio_codec="aac")

if __name__ == "__main__":
    assemble_video()
