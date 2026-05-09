from flask import Blueprint

bp = Blueprint('warehouse', __name__, template_folder='templates')

from apps.warehouse import routes
