from flask import redirect, request, render_template, url_for,Blueprint
from blueprintapp.app import db
from blueprintapp.medico.models import Medico

bp_medico = Blueprint('bp_medico',__name__,template_folder="templates")

@bp_medico.route("/")
def index():
    medicos = Medico.query.all()
    return render_template('medico/index.html', medicos= medicos)

@bp_medico.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('medico/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')
        medico = Medico(nombre=nombre, especialidad=especialidad)
        db.session.add(medico)
        db.session.commit()
        return redirect(url_for('bp_medico.index'))
    
@bp_medico.route("/edit/<int:id>",methods=['GET','POST'])
def edit(id):
    medico = Medico.query.filter_by(id=id).first()
    if request.method == 'GET':
        return render_template('medico/edit.html',medico=medico)
    elif request.method == 'POST':
        medico.nombre = request.form.get('nombre')
        medico.especialidad = request.form.get('especialidad')
        db.session.commit()
        return redirect(url_for('bp_medico.index'))
    
@bp_medico.route("/delete/<int:id>")
def delete(id):
    medico = Medico.query.filter_by(id=id).first()
    db.session.delete(medico)
    db.session.commit()
    return redirect(url_for('bp_medico.index'))