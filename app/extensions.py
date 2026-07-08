"""

Implementacion del patron Factory para crear instancias de extensiones de Flask
Implementation of the Factory pattern to create instances of Flask extensions

"""

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
csrf = CSRFProtect()



