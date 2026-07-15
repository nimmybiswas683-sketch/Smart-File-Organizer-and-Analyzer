# ========================================================
# PROJECT: SMART FILE ORGANIZER AND ANALYZER WEBSITE
# FILE: app.py (Main Application Entry Point and Backend Engine)
# ========================================================

from flask import Flask, render_template, request, jsonify
import os
import subprocess
import shutil

app = Flask(__name__)

# Base Directories Design configuration
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
STATIC_DIR = os.path.join(BASE_DIR, 'static')
PLOTS_DIR = os.path.join(STATIC_DIR, 'plots')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploaded_files')

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure target environment structural directories exist safely
for folder in [UPLOAD_FOLDER, PLOTS_DIR]:
    if not os.path.exists(folder):
        os.makedirs(folder)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/reports')
def reports():
    return render_template('reports.html')

@app.route('/about')
def about():
    return render_template('about.html')

# Core File logic function
def logic_organizer():
    if 'file' not in request.files:
        return jsonify({'status': 'malformed_request', 'message': 'No file payload'}), 400
    payload_file = request.files['file']
    if payload_file.filename == '':
        return jsonify({'status': 'empty_payload', 'message': 'Empty file reference'}), 400
    try:
        saved_file_path = os.path.join(app.config['UPLOAD_FOLDER'], payload_file.filename)
        payload_file.save(saved_file_path)
        file_extension = os.path.splitext(payload_file.filename)[1].lower()
        sub_category = "documents" if file_extension in ['.pdf', '.docx', '.txt', '.xlsx'] else "media" if file_extension in ['.png', '.jpg', '.mp4'] else "other"
        category_destination_path = os.path.join(app.config['UPLOAD_FOLDER'], sub_category)
        if not os.path.exists(category_destination_path):
            os.makedirs(category_destination_path)
        shutil.move(saved_file_path, os.path.join(category_destination_path, payload_file.filename))
        return jsonify({'status': 'transaction_complete', 'message': f'Routed into subsystem: {sub_category}'}), 200
    except Exception as e:
        return jsonify({'status': 'subsystem_failure', 'message': str(e)}), 500

# Endpoint 1: HTML templates agar 'upload_files' dhoondhein
@app.route('/upload_files', methods=['POST'])
@app.route('/api/upload', methods=['POST'])
def upload_files():
    return logic_organizer()

# Endpoint 2: HTML templates agar 'organize_files' dhoondhein
@app.route('/organize_files', methods=['POST'])
def organize_files():
    return logic_organizer()

@app.route('/api/analyze', methods=['POST'])
@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        r_script_runtime_path = os.path.join(BASE_DIR, 'analysis_script.R')
        execution_result = subprocess.run(['Rscript', r_script_runtime_path], capture_output=True, text=True, check=True)
        return jsonify({'status': 'pipeline_success', 'stdout': execution_result.stdout}), 200
    except Exception as e:
        return jsonify({'status': 'kernel_panic', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
