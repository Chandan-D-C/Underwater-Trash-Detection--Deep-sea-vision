from ultralytics import YOLO
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

def validate():
    # Path to the best trained model
    model_path = Path('models/underwater_trash_detection/weights/best.pt')
    
    if not model_path.exists():
        print(f"Error: Model not found at {model_path}")
        return

    print(f"Loading model from {model_path}...")
    model = YOLO(model_path)

    print("\nStarting Validation...")
    # Validate on the test/val set defined in data.yaml
    metrics = model.val(data='dataset/yolo_format/data.yaml')
    
    print("\nValidation Results:")
    print(f"mAP50: {metrics.box.map50}")
    print(f"mAP50-95: {metrics.box.map}")
    
if __name__ == "__main__":
    validate()
