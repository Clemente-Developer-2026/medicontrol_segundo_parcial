from flask import request, render_template, redirect, url_for, Blueprint
from blueprintapp.app import db
from blueprintapp.paciente.models import Paciente

bp_paciente = Blueprint('bp_paciente',__name__,template_folder='templates')

@bp_paciente.route("/")
def index():
    pacientes = Paciente.query.all()
    return render_template('paciente/index.html', pacientes=pacientes)

@bp_paciente.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('paciente/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        telefono = request.form.get('telefono')
        paciente = Paciente(nombre=nombre,telefono=telefono)
        db.session.add(paciente)
        db.session.commit()
        return redirect(url_for('bp_paciente.index'))
    
@bp_paciente.route("/edit/<int:id>", methods=['GET','POST'])
def edit(id):
    paciente = Paciente.query.filter_by(id=id).first()
    if request.method == 'GET':
        return render_template('paciente/edit.html',paciente=paciente)
    elif request.method == 'POST':
        paciente.nombre = request.form.get('nombre')
        paciente.telefono = request.form.get('telefono')
        db.session.commit()

        return redirect(url_for('bp_paciente.index'))
    
@bp_paciente.route("/delete/<int:id>")
def delete(id):
    paciente = Paciente.query.filter_by(id=id).first()
    db.session.delete(paciente)
    db.session.commit()

    return redirect(url_for('bp_paciente.index'))