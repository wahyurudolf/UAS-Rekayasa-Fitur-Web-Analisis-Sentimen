from flask import Blueprint, render_template, request, jsonify
from .utils import extract_app_id
from .services import analyze_google_play_app

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    raw_input = data.get('app_id', '')
    count = int(data.get('count', 50))
    
    app_id = extract_app_id(raw_input)
    
    if not app_id:
        return jsonify({"status": "error", "message": "ID Aplikasi tidak valid"}), 400

    result, error = analyze_google_play_app(app_id, count)
    
    if error:
        return jsonify({"status": "error", "message": error}), 500
        
    return jsonify({"status": "success", "data": result})