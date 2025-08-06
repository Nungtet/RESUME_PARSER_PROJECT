from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
from resume_utils import extract_text, extract_name, extract_email, extract_phone, extract_skills

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/extract', methods=['POST'])
def extract_info():
    file = request.files['file']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    text = extract_text(filepath)

    data = {}
    options = request.form.getlist('options[]')
    
    if "name" in options:
        data["name"] = extract_name(text)
    if "email" in options:
        data["email"] = extract_email(text)
    if "phone" in options:
        data["phone"] = extract_phone(text)
    if "skills" in options:
        data["skills"] = extract_skills(text)

    return jsonify(data)

if __name__ == '__main__':
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)
