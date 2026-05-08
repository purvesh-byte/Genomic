import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from utils.database import init_db
from routes.prediction_routes import prediction_bp
from config.config import Config

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Set Mongo URI explicitly if not in Config
    app.config["MONGO_URI"] = os.getenv("MONGO_URI", "mongodb://localhost:27017/genesight")

    # Initialize Extensions
    CORS(app)
    init_db(app)

    # Register Blueprints
    app.register_blueprint(prediction_bp, url_prefix="/api")

    return app

if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", 5000))
    print(f"\nGeneSight Modular API running on http://0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, debug=app.config.get("DEBUG", False))