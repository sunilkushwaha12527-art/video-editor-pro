from flask import Flask, render_template, send_file
import subprocess
import os

app = Flask(__name__)

@app.route('/')
def home():
    return '''
        <h1>AI Studio Web App</h1>
        <p>Aapki file: studio_output.mp3</p>
        <audio controls>
          <source src="/play_audio" type="audio/mpeg">
          Your browser does not support the audio element.
        </audio>
        <br><br>
        <form action="/generate" method="post">
            <button type="submit">Generate New Audio</button>
        </form>
    '''

@app.route('/generate', methods=['POST'])
def generate():
    # Aapka purana studio.py chalane ke liye
    subprocess.run(["python", "studio.py"])
    return "Audio Generate Ho Gaya! Piche jaakar refresh karein."

@app.route('/play_audio')
def play_audio():
    return send_file("studio_output.mp3")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
