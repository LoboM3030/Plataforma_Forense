from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from utils.db import init_db
from routes.auth import auth_bp
from routes.forensic import forensic_bp
from routes.admin import admin_bp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'
CORS(app)
JWTManager(app)

init_db(app)
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(forensic_bp, url_prefix='/api/forensic')
app.register_blueprint(admin_bp, url_prefix='/api/admin')

@app.route('/')
def home():
    return jsonify({"message": "Bienvenido a la Plataforma Forense Wolf"})

if __name__ == '__main__':
    app.run(debug=True)
