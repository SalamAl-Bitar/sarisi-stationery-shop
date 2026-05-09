from flask import Blueprint

bp = Blueprint('order_details', __name__, template_folder='templates')

from apps.order_details import routes