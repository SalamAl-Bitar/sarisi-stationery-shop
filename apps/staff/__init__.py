from flask import Blueprint

bp = Blueprint('staff', __name__, template_folder='templates')

from apps.staff import routes
