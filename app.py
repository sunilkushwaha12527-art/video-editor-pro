from flask import Flask, render_template_string, request, send_file, session, jsonify
import os, uuid, subprocess

app = Flask(__name__)
app.secret_key = "fast_editor_secret"

# Temp storage for users
BASE_USER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'user_data')
if not os.path.exists(BASE_USER_DATA): os.makedirs(BASE_USER_DATA)

@app.route('/')
def index():
    if 'user_id' not in session:
        session['user_id'] = str(uuid.uuid4())
    return render_template_string(html_code)

@app.route('/process', methods=['POST'])
def process_video():
    user_id = session.get('user_id')
    user_folder = os.path.join(BASE_USER_DATA, user_id)
    if not os.path.exists(user_folder): os.makedirs(user_folder)

    file = request.files.get('video_file')
    start = request.form.get('start')
    end = request.form.get('end')
    bright = request.form.get('bright', '0')
    sat = request.form.get('sat', '1')

    if file:
        in_p = os.path.join(user_folder, "in.mp4")
        out_filename = f"fast_{uuid.uuid4().hex[:5]}.mp4"
        out_p = os.path.join(user_folder, out_filename)
        file.save(in_p)

        # -- ULTRA FAST FFMPEG SETTINGS --
        # 1. '-preset ultrafast' se processing 5x tez ho jati hai
        # 2. '-c:v libx264' compatible hai har phone ke liye
        trim = f"-ss {start} -to {end}" if start and end else ""
        vf = f"-vf \"eq=brightness={bright}:saturation={sat}\""
        
        cmd = f'ffmpeg -y {trim} -i {in_p} {vf} -c:v libx264 -preset ultrafast -crf 23 -c:a copy -movflags +faststart {out_p}'
        subprocess.run(cmd, shell=True)

        return jsonify({"status": "done", "video_url": f"/download/{out_filename}"})
    return jsonify({"status": "error"})

@app.route('/download/<filename>')
def download(filename):
    user_folder = os.path.join(BASE_USER_DATA, session['user_id'])
    return send_file(os.path.join(user_folder, filename))

# --- ULTRA FAST HTML UI ---
html_code = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fast Editor</title>
    <style>
        body { font-family: sans-serif; background: #111; color: white; text-align: center; margin: 0; padding: 15px; }
        .app-container { max-width: 400px; margin: auto; background: #1a1a1a; padding: 20px; border-radius: 25px; box-shadow: 0 0 20px #e94560; }
        input { width: 90%; padding: 12px; margin: 8px 0; border-radius: 10px; border: 1px solid #333; background: #222; color: white; }
        .btn { width: 95%; padding: 15px; border: none; border-radius: 15px; font-weight: bold; background: #e94560; color: white; cursor: pointer; }
        #loading { display: none; color: #e94560; margin: 15px; font-weight: bold; }
        video { width: 100%; border-radius: 15px; margin-top: 15px; display: none; }
        .download-link { display: none; background: #4ade80; color: black; padding: 12px; border-radius: 10px; text-decoration: none; font-weight: bold; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="app-container">
        <h2>⚡ Fast Editor Pro</h2>
        <form id="editForm">
            <input type="file" name="video_file" id="video_file" required>
            <input type="text" name="start" placeholder="Start (00:00:00)">
            <input type="text" name="end" placeholder="End (00:00:10)">
            <input type="number" name="bright" step="0.1" placeholder="Brightness (0.1)">
            <button type="button" class="btn" onclick="processVideo()">🚀 Instant Process</button>
        </form>

        <div id="loading">Processing... ⌛</div>
        
        <video id="preview" controls></video>
        <a id="downloadBtn" href="#" class="download-link">⬇️ Save to Phone</a>
    </div>

    <script>
        async function processVideo() {
            const form = document.getElementById('editForm');
            const formData = new FormData(form);
            const loading = document.getElementById('loading');
            const preview = document.getElementById('preview');
            const dlBtn = document.getElementById('downloadBtn');

            loading.style.display = 'block';
            preview.style.display = 'none';
            dlBtn.style.display = 'none';

            const response = await fetch('/process', { method: 'POST', body: formData });
            const data = await response.json();

            if (data.status === 'done') {
                loading.style.display = 'none';
                preview.src = data.video_url;
                preview.style.display = 'block';
                dlBtn.href = data.video_url;
                dlBtn.style.display = 'block';
                preview.play();
            }
        }
    </script>
</body>
</html>
"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
