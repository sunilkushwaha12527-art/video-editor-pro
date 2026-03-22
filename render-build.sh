#!/usr/bin/env bash
# Exit on error
set -o errexit

pip install -r requirements.txt

# FFmpeg install karne ki koshish (Agar Render permission de toh)
# Note: Render ke 'Free Tier' par kabhi-kabhi FFmpeg direct install nahi hota.
