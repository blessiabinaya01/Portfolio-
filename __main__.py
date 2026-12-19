import os
from flask import Flask, jsonify
from flask_cors import CORS
from .db import initialize_database
from .routes import api

def create_app():
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": os.getenv("CLIENT_ORIGIN", "http://localhost:8080")}})
    app.register_blueprint(api)

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify(message="Route not found."), 404

    @app.errorhandler(500)
    def server_error(_error):
        return jsonify(message="An unexpected server error occurred."), 500

    return app

app = create_app()
initialize_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
