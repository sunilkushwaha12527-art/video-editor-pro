import requests
import os
import shutil

# --- CONFIGURATION ---
# Aapki API Key (hf_...) yahan check kar lein
API_KEY =
headers = {"Authorization": f"Bearer {API_KEY}"}

# Sabse fast aur powerful Image Model
IMAGE_MODEL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"


def save_to_gallery(filename):
    """Photo ko Download folder mein move karne ke liye"""
    try:
        # Check if storage is setup
        if not os.path.exists("/sdcard"):
            print("⚠️ Storage permission nahi mili. 'termux-setup-storage' chalayein.")
            return

        destination = f"/sdcard/Download/{filename}"
        shutil.copy(filename, destination)
        print(f"\n🔥 MISSION ACCOMPLISHED: Photo gallery mein hai!")
        print(f"📍 Path: Internal Storage > Download > {filename}")
    except Exception as e:
        print(f"\n⚠️ File save hui par gallery mein nahi gayi: {e}")

# --- MAIN INTERFACE ---
os.system('clear')
print("="*45)
print("🕵️  CIA ADVANCED AI IMAGE ENGINE (FLUX.1)")
print("="*45)

prompt = input("\n📝 Kya tasveer banani hai? (Hindi ya English):\n> ")

print("\n⚙️  AI Engine processing... (Lagbhag 10 seconds)")

try:
    # API Request
    response = requests.post(IMAGE_MODEL, headers=headers, json={"inputs": prompt})

    if response.status_code == 200:
        with open("cia_result.jpg", "wb") as f:
            f.write(response.content)
        save_to_gallery("cia_result.jpg")
    elif response.status_code == 503:
        print("⏳ Server thoda busy hai, 15 second mein dobara try karein.")
    elif response.status_code == 401:
        print("🔑 API Key galat hai. HuggingFace se nayi key lein.")
    else:
        print(f"❌ Error Code: {response.status_code}")
        print(f"Server Message: {response.text}")

except Exception as e:
    print(f"❌ Connection Error: {e}")

print("="*45)
