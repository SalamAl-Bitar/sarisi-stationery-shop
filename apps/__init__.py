
import os
from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from importlib import import_module



db = SQLAlchemy()
login_manager = LoginManager()

def register_extensions(app):
    db.init_app(app)
    login_manager.init_app(app)

def register_blueprints(app):
    # Default modules
    for module_name in ('authentication', 'home', 'dyn_dt'):
        module = import_module(f'apps.{module_name}.routes')
        app.register_blueprint(module.blueprint)

    # CRUD blueprints
    from apps.customers import bp as customers_bp
    app.register_blueprint(customers_bp)

    from apps.warehouse import bp as warehouse_bp
    app.register_blueprint(warehouse_bp)

    from apps.staff import bp as staff_bp
    app.register_blueprint(staff_bp)

    from apps.sales import bp as sales_bp
    app.register_blueprint(sales_bp)
    print("📦 Registering refunds blueprint...")

    from apps.refunds import bp as refunds_bp
    app.register_blueprint(refunds_bp)

    from apps.supplier import bp as supplier_bp
    app.register_blueprint(supplier_bp)

    from apps.order import bp as order_bp
    app.register_blueprint(order_bp)

    from apps.Branch import bp as branch_bp
    app.register_blueprint(branch_bp)

    from apps.Product import bp as product_bp
    app.register_blueprint(product_bp)

    from apps.category import bp as category_bp
    app.register_blueprint(category_bp)

    from apps.purchase import bp as purchase_bp
    app.register_blueprint(purchase_bp)

    from apps.inventory import bp as inventory_bp
    app.register_blueprint(inventory_bp)

    from apps.manager import bp as manager_bp
    app.register_blueprint(manager_bp)

    from apps.reports import bp as reports_bp
    app.register_blueprint(reports_bp, url_prefix='/reports')

from apps.authentication.oauth import github_blueprint, google_blueprint

def create_app(config):

    # Contextual
    static_prefix = '/static'
    templates_dir = os.path.dirname(config.BASE_DIR)

    TEMPLATES_FOLDER = os.path.join(templates_dir,'templates')
    STATIC_FOLDER = os.path.join(templates_dir,'static')

    print(' > TEMPLATES_FOLDER: ' + TEMPLATES_FOLDER)
    print(' > STATIC_FOLDER:    ' + STATIC_FOLDER)

    app = Flask(__name__, static_url_path=static_prefix, template_folder=TEMPLATES_FOLDER, static_folder=STATIC_FOLDER)
    from flask import request

    @app.context_processor
    def inject_segment():
        segment = request.path.strip('/').split('/')[0] or 'dashboard'
        return dict(segment=segment)
    app.config.from_object(config)
    register_extensions(app)
    register_blueprints(app)
    app.register_blueprint(github_blueprint, url_prefix="/login")    
    app.register_blueprint(google_blueprint, url_prefix="/login")
    # Print all available routes
    for rule in app.url_map.iter_rules():
        print(f"ENDPOINT: {rule.endpoint} — URL: {rule}")

    from flask import url_for as flask_url_for
    import builtins

    def debug_url_for(endpoint, **values):
        print(f"DEBUG: url_for called with endpoint='{endpoint}'")
        return flask_url_for(endpoint, **values)

    builtins.url_for = debug_url_for

    from flask import url_for as flask_url_for
    import builtins

    def debug_url_for(endpoint, **values):
        if endpoint == "reports.branch_report":
            raise RuntimeError(f"🚨 url_for called with WRONG endpoint: '{endpoint}'")
        return flask_url_for(endpoint, **values)

    builtins.url_for = debug_url_for

    return app
