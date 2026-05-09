from flask import Blueprint

bp = Blueprint('supplier', __name__, template_folder='templates')

from apps.supplier import routes
