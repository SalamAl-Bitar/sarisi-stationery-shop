
from flask import Blueprint

bp = Blueprint('refunds', __name__, template_folder='templates')


from apps.refunds import routes
