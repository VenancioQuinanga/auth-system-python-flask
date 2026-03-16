from flask import request

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        f = request.files['the_file']
        f.save('/var/www/uploads/uploaded_file.txt')
        
# If you want to know how the file was named on the client before it was uploaded to your application, you can access the filename attribute. However please keep in mind that this value can be forged so never ever trust that value. If you want to use the filename of the client to store the file on the server, pass it through the secure_filename() function that Werkzeug provides for you:

from werkzeug.utils import secure_filename

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['the_file']
        file.save(f"/var/www/uploads/{secure_filename(file.filename)}")

# my test
from flask import Flask, render_template, request

app = Flask(__name__)

# Routing
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/congratulations', methods=['POST'])
def saudacao():
    nome = request.form['nome']
    return render_template('hello.html', nome=nome)

from werkzeug.utils import secure_filename

import os

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'GET':
        return render_template('upload.html')
    elif request.method == 'POST':
        if 'foto' not in request.files:
            return 'Nenhum arquivo enviado', 400
        file = request.files['foto']
        if file.filename == '':
            return 'Arquivo sem nome', 400
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        return 'Upload realizado com sucesso!'

if __name__ == '__main__':
    app.run(debug=True)
