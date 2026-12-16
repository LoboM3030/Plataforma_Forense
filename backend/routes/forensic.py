from flask import Blueprint, request, jsonify
from utils.file_analysis import analyze_file
import os

forensic_bp = Blueprint('forensic', __name__)

# Carpeta absoluta dentro de backend/static/uploads
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # routes/
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "static", "uploads")

# Crear carpeta si no existe
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@forensic_bp.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No se envió ningún archivo"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "El archivo está vacío"}), 400

    # Ruta completa donde se guardará
    save_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(save_path)

    # Analizar archivo
    analysis = analyze_file(save_path)

    return jsonify(analysis), 200
