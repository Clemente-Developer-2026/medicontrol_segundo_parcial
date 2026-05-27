from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, template_folder = 'templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///bd_clinica.db"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app,db)

    from blueprintapp.paciente.routes import bp_paciente
    from blueprintapp.medico.routes import bp_medico
    from blueprintapp.citas.routes import bp_cita
    from blueprintapp.core.routes import bp_core

    app.register_blueprint(bp_paciente, url_prefix="/pacientes")
    app.register_blueprint(bp_medico, url_prefix="/medicos")
    app.register_blueprint(bp_cita, url_prefix="/citas")
    app.register_blueprint(bp_core, url_prefix="/")

    return app