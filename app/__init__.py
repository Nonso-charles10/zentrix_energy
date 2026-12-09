from flask import Flask
from config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Make company config available in all Jinja templates
    @app.context_processor
    def inject_company_info():
        return dict(
            company_name=app.config["COMPANY_NAME"],
            phone=app.config["PHONE_PRIMARY"],
            email=app.config["EMAIL"],
            address=app.config["ADDRESS"],
        )

    from app.routes.main import main_bp
    from app.routes.api import api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    return app
