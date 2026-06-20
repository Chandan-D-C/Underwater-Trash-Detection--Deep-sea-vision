"""
Backend Configuration
"""

from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent
MODEL_DIR = BASE_DIR / 'models' / 'underwater_trash_detection' / 'weights'
BEST_MODEL = MODEL_DIR / 'best.pt'
UPLOAD_FOLDER = BASE_DIR / 'backend' / 'uploads'
OUTPUT_FOLDER = BASE_DIR / 'backend' / 'outputs'

# Create folders
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# API Settings
API_HOST = '0.0.0.0'
API_PORT = 5000
DEBUG = True
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}

# Detection Settings
CONFIDENCE_THRESHOLD = 0.25  # Minimum confidence for detection
IOU_THRESHOLD = 0.45  # IoU threshold for NMS
MAX_DETECTIONS = 100  # Maximum number of detections per image

# Model Settings
DEVICE = 'cuda'  # Use 'cpu' if no GPU available
IMG_SIZE = 640  # Image size for inference
