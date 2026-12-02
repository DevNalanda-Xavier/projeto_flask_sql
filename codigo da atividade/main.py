#Imports
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

#Initializing the Flask App
app = Flask(__name__, template_folder='templates')
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/crm'

db = SQLAlchemy(app)

class Cliente(db.Model):
    cliente_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/clientes', methods=['GET', 'POST'])
def clientes():
    if request.method == 'POST':
        cliente_id = request.form['cliente_id']
        nome = request.form['nome']
        email = request.form['email']
        
        novo_cliente = Cliente(nome=nome, email=email)
        db.session.add(novo_cliente)
        db.session.commit()
        
    clientes = Cliente.query.all()
    return render_template('cliente.html', clientes=clientes)


if __name__ == '__main__':
    app.run(debug=True)
