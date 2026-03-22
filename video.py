import requests
import os

# 1. Folder Setup
os.system('rm -rf frames && mkdir frames')

print("="*45)
print("🚀 CIA VIDEO ENGINE - STARTING...")
print("="*45)

char = input("👤 Character (e.g. Iron Man in India): ")
# Sirf 3 scenes taaki jaldi test ho
scenes = ["standing on a busy street", "eating spicy street food", "flying over Taj Mahal"]

# 2. Download Frames
success_count = 0
for i, scene in enumerate(scenes):
    prompt = f"{char}, {scene}, cinematic style, 8k"
    # Pollinations URL
    url = f"https://pollinations.ai/p/{prompt.replace(' ', '%20')}?width=1280&height=720&seed={i+123}&model=flux"
    
    print(f"⏳ Downloading Scene {i+1}...")
    try:
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            with open(f"frames/f{i:03d}.jpg", "wb") as f:
                f.write(r.content)
            print(f"✅ Scene {i+1} saved!")
            success_count += 1
        else:
            print(f"❌ Server Error: {r.status_code}")
    except Exception as e:
        print(f"❌ Connection Error: {e}")

# 3. Create Video if frames exist
if success_count > 0:
    print(f"\n🎬 {success_count} frames found. Creating video...")
    output = "/sdcard/Download/ai_story_final.mp4"
    
    # FFmpeg Command
    cmd = f"ffmpeg -y -framerate 1 -i frames/f%03d.jpg -c:v libx264 -pix_fmt yuv420p {output} > /dev/null 2>&1"
    os.system(cmd)
    
    if os.path.exists(output):
        print("\n🔥 MISSION SUCCESS! Video Download folder mein hai.")
    else:
        print("\n⚠️ FFmpeg Error: Frames toh hain par video nahi bani.")
else:
    print("\n❌ Ek bhi frame download nahi hua. Internet check karein!")

print("="*45)
