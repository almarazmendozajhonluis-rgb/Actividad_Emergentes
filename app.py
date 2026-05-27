from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# MODELO
class Persona(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(100), nullable=False)

# LISTAR
@app.route('/')
def index():
    personas = Persona.query.all()
    return render_template('index.html', personas=personas)

# CREAR
@app.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']

        nueva_persona = Persona(
            nombre=nombre,
            correo=correo
        )

        db.session.add(nueva_persona)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('form.html')

# EDITAR
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    persona = Persona.query.get_or_404(id)

    if request.method == 'POST':

        persona.nombre = request.form['nombre']
        persona.correo = request.form['correo']

        db.session.commit()

        return redirect(url_for('index'))

    return render_template('form.html', persona=persona)

# ELIMINAR
@app.route('/eliminar/<int:id>')
def eliminar(id):

    persona = Persona.query.get_or_404(id)

    db.session.delete(persona)
    db.session.commit()

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)