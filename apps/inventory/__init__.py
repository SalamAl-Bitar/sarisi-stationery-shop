from flask import Blueprint

bp = Blueprint('inventory', __name__, template_folder='templates')
from apps.inventory import routes
