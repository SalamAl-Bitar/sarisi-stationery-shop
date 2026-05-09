from flask import Blueprint

bp = Blueprint('order', __name__, template_folder='templates')

from apps.order import routes
