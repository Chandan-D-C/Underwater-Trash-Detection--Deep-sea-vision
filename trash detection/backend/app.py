"""
Flask Backend API for Underwater Trash Detection
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
from pathlib import Path
import uuid
import os
import shutil

from config import (
    API_HOST, API_PORT, DEBUG, MAX_CONTENT_LENGTH,
    ALLOWED_EXTENSIONS, UPLOAD_FOLDER, OUTPUT_FOLDER
)

from detector import TrashDetector

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
CORS(app)

# Initialize detector
detector = None

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.before_request
def load_detector():
    """Load detector before first request"""
    global detector
    if detector is None:
        try:
            detector = TrashDetector()
        except FileNotFoundError as e:
            print(f"Warning: {e}")
            print("Model will be loaded after training completes.")

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': detector is not None,
        'message': 'Underwater Trash Detection API is running'
    })

@app.route('/api/classes', methods=['GET'])
def get_classes():
    """Get list of detectable classes"""
    if detector is None:
        return jsonify({
            'error': 'Model not loaded yet. Please train the model first.'
        }), 503
    
    return jsonify({
        'classes': list(detector.class_names.values()),
        'count': len(detector.class_names)
    })

@app.route('/api/detect', methods=['POST'])
def detect_trash():
    """
    Detect trash in uploaded image
    
    Request:
        - file: Image file (multipart/form-data)
        - confidence: Optional confidence threshold (0-1)
        - draw_boxes: Optional boolean to draw bounding boxes (default: true)
    
    Response:
        - detections: List of detected trash items with impact factors
        - count: Number of detections
        - summary: Overall impact summary
        - annotated_image_url: URL to download annotated image (if draw_boxes=true)
    """
    if detector is None:
        return jsonify({
            'error': 'Model not loaded yet. Please train the model first.',
            'message': 'Run: python scripts/train.py'
        }), 503
    
    # Check if file is present
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({
            'error': f'Invalid file type. Allowed: {", ".join(ALLOWED_EXTENSIONS)}'
        }), 400
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        file_id = str(uuid.uuid4())
        file_ext = filename.rsplit('.', 1)[1].lower()
        input_path = UPLOAD_FOLDER / f"{file_id}.{file_ext}"
        file.save(input_path)
        
        # Get optional parameters
        confidence = float(request.form.get('confidence', 0.25))
        draw_boxes = request.form.get('draw_boxes', 'true').lower() == 'true'
        
        # Run detection
        results = detector.detect(
            image_path=input_path,
            conf_threshold=confidence
        )
        
        # Draw bounding boxes if requested
        annotated_url = None
        if draw_boxes and results['count'] > 0:
            output_path = OUTPUT_FOLDER / f"{file_id}_annotated.{file_ext}"
            detector.draw_detections(input_path, results, output_path)
            annotated_url = f"/api/image/{file_id}_annotated.{file_ext}"
        
        # Clean up input file
        # os.remove(input_path)  # Keep for now for debugging
        
        # Prepare response
        response = {
            'success': True,
            'detections': results['detections'],
            'count': results['count'],
            'summary': results['summary'],
            'annotated_image_url': annotated_url
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({
            'error': 'Detection failed',
            'message': str(e)
        }), 500

@app.route('/api/image/<filename>', methods=['GET'])
def get_image(filename):
    """Serve annotated images"""
    file_path = OUTPUT_FOLDER / filename
    
    if not file_path.exists():
        return jsonify({'error': 'Image not found'}), 404
    
    return send_file(file_path, mimetype='image/jpeg')

@app.route('/', methods=['GET'])
def index():
    """Root endpoint"""
    return jsonify({
        'name': 'Underwater Trash Detection API',
        'version': '1.0.0',
        'endpoints': {
            'health': '/api/health',
            'classes': '/api/classes',
            'detect': '/api/detect (POST)',
            'image': '/api/image/<filename> (GET)'
        }
    })

if __name__ == '__main__':
    print("=" * 60)
    print("UNDERWATER TRASH DETECTION API")
    print("=" * 60)
    print(f"Starting server on http://{API_HOST}:{API_PORT}")
    print("=" * 60)
    
    app.run(
        host=API_HOST,
        port=API_PORT,
        debug=DEBUG
    )
