from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

# Set upload folder
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Allowed file extensions
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'tiff', 'dcm'}

# Create uploads folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Helper function to check file extension
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ----------- ROUTES FOR ALL PAGES -----------

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/disorders')
def disorders():
    return render_template('disorders.html')

@app.route('/faq')
def faq():
    return render_template('faq.html')

@app.route('/predict')
def predict():
    return render_template('predict.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        # handle image upload here
        file = request.files['file']
        # save and process the file...
        return redirect(url_for('predict'))  # or wherever you want to go
    return render_template('upload.html')


# ----------- IMAGE UPLOAD & ANALYSIS -----------

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'images' not in request.files:
        return jsonify({'error': 'No files part'}), 400

    files = request.files.getlist('images')
    image_type = request.form.get('imageType', 'unknown')
    
    saved_files = []

    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(save_path)
            saved_files.append(filename)
        else:
            return jsonify({'error': f'File {file.filename} is not allowed.'}), 400

    return jsonify({
        'message': f'{len(saved_files)} {image_type} image(s) uploaded successfully.',
        'files': saved_files
    })

# ----------- RUN THE FLASK APP -----------

if __name__ == '__main__':
    app.run(debug=True)

