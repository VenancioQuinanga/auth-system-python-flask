from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

# Pasta para uploads
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Página inicial (login)
@app.route('/')
def login():
    return render_template('login.html')

# Página de saudação após login
@app.route('/hello', methods=['POST'])
def hello():
    nome = request.form.get('nome')
    return render_template('hello.html', nome=nome)

# Página de upload de arquivos
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'GET':
        return render_template('upload.html')
    elif request.method == 'POST':
        file = request.files.get('foto')
        if not file or file.filename == '':
            return 'Nenhum arquivo válido enviado', 400
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        return render_template('upload_success.html', filename=filename)

if __name__ == '__main__':
    app.run(debug=True)
