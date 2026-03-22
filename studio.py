import os

def final_studio_effect(input_file, output_file):
    # 1. afftdn: Noise hatane ke liye
    # 2. bass: Awaaz bhari karne ke liye (G=10)
    # 3. acompressor: Professional consistency ke liye
    # 4. aeasyr128: Loudness control
    # 5. aecho/reverb: Studio depth ke liye
    
    filters = (
        "afftdn=nr=25:nf=-20,"                   # Clean Noise
        "bass=g=10:f=100:w=0.5,"                 # Deep Voice (Bass)
        "treble=g=3:f=3000:w=1,"                 # Clarity (Taaki awaaz dabe nahi)
        "acompressor=threshold=-18dB:ratio=4,"   # Professional Punch
        "aecho=0.8:0.88:40:0.4,"                 # Subtle Studio Reverb
        "volume=1.8"                             # Final Volume Boost
    )
    
    cmd = f"ffmpeg -i {input_file} -af \"{filters}\" {output_file}"
    
    print("🎬 Studio Recording processing shuru...")
    os.system(cmd)
    print(f"🌟 Professional Voice Taiyar Hai: {output_file}")

# File Input
audio_in = input("Apni file ka naam (e.g., voice.mp3): ")
final_studio_effect(audio_in, "studio_output.mp3")
