# apps/category/__init__.py
from flask import Blueprint

bp = Blueprint('category', __name__, template_folder='templates')

from apps.category import routes