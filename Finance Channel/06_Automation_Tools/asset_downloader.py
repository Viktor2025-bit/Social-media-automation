import os
import json
import requests
import sys
import random

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")

def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def download_video_assets(query, count=3):
    config = load_config()
    api_key = config.get("PEXELS_API_KEY")

    if not api_key or "your_" in api_key:
        print("ERROR: Please set your PEXELS_API_KEY in config.json")
        return

    url = f"https://api.pexels.com/videos/search?query={query}&per_page={count}&orientation=landscape"
    
    headers = {
        "Authorization": api_key
    }

    print(f"Searching Pexels for: '{query}'...")
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        videos = data.get("videos", [])
        
        if not videos:
            print("No videos found.")
            return

        save_dir = r"c:\Users\Hp\Desktop\social media\Finance Channel\04_Video_Assets"
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
        
        for i, vid in enumerate(videos):
            # Prefer HD quality
            video_files = vid.get("video_files", [])
            # Simple logic to find a good HD landscape file
            best_file = None
            for vf in video_files:
                if vf["quality"] == "hd" and vf["width"] >= 1920:
                    best_file = vf
                    break
            if not best_file and video_files: 
                best_file = video_files[0]
            
            if best_file:
                download_url = best_file["link"]
                filename = f"{query.replace(' ', '_')}_{i+1}.mp4"
                save_path = os.path.join(save_dir, filename)
                
                print(f"Downloading {filename}...")
                with requests.get(download_url, stream=True) as r:
                    r.raise_for_status()
                    with open(save_path, 'wb') as f:
                        for chunk in r.iter_content(chunk_size=8192):
                            f.write(chunk)
                print(f"Saved: {save_path}")
    else:
        print(f"ERROR: {response.text}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = "money counting"
        
    download_video_assets(query)
