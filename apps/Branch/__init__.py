# apps/branch/__init__.py
from flask import Blueprint

bp = Blueprint('branch', __name__, template_folder='templates')
from apps.Branch import routes