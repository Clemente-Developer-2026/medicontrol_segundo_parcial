from flask import request, render_template, redirect, url_for, Blueprint
from blueprintapp.app import db
from blueprintapp.citas.models import Cita
from blueprintapp.medico.models import Medico
from blueprintapp.paciente.models import Paciente
from datetime import datetime

bp_cita = Blueprint('bp_cita',__name__,template_folder='templates')

@bp_cita.route("/")
def index():
    citas = Cita.query.all()
    return render_template('cita/index.html', citas=citas)

@bp_cita.route("/create", methods=['GET','POST'])
def create():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    if request.method == 'GET':
        return render_template('cita/create.html',medicos=medicos,pacientes=pacientes)
    elif request.method == 'POST':
        fecha = datetime.strptime(request.form.get('fecha'),'%Y-%m-%d').date()
        hora = datetime.strptime(request.form.get('hora'),'%H:%M').time()
        medico_id = request.form.get('medico')
        paciente_id = request.form.get('paciente')
        cita = Cita(fecha=fecha, hora=hora, medico_id=medico_id,paciente_id=paciente_id)
        db.session.add(cita)
        db.session.commit()
        return redirect(url_for('bp_cita.index'))
    
@bp_cita.route("/edit/<int:id>", methods=['GET','POST'])
def edit(id):
    cita = Cita.query.filter_by(id=id).first()
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    if request.method == 'GET':
        return render_template('cita/edit.html',cita=cita, medicos=medicos, pacientes=pacientes)
    elif request.method == 'POST':
        cita.fecha = datetime.strptime(request.form.get('fecha'),'%Y-%m-%d').date()
        cita.hora = datetime.strptime(request.form.get('hora'),'%H:%M').time()
        cita.medico_id = request.form.get('medico')
        cita.paciente_id = request.form.get('paciente')
        db.session.commit()

        return redirect(url_for('bp_cita.index'))
    
@bp_cita.route("/delete/<int:id>")
def delete(id):
    cita = Cita.query.filter_by(id=id).first()
    db.session.delete(cita)
    db.session.commit()

    return redirect(url_for('bp_cita.index'))