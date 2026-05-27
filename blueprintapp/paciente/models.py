from blueprintapp.app import db

class Paciente(db.Model):
    __tablename__ = "pacientes"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    telefono = db.Column(db.Integer, nullable=False)
    citas = db.relationship('Cita',back_populates='paciente')

    def __repr__(self):
        return f"<Paciente : {self.nombre} - {self.telefono}>"