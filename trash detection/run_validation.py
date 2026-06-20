from ultralytics import YOLO
import pandas as pd
import sys

try:
    # Load model
    model_path = r'models/underwater_trash_detection/weights/best.pt'
    data_path = r'dataset/yolo_format/data.yaml'
    
    print(f"Loading model from {model_path}")
    model = YOLO(model_path)

    # Validate
    print("Starting validation...")
    metrics = model.val(data=data_path)

    print("\n--- CLASSIFICATION REPORT ---")
    print(f"Mean mAP50-95: {metrics.box.map:.4f}")
    print(f"Mean mAP50: {metrics.box.map50:.4f}")
    print(f"Mean mAP75: {metrics.box.map75:.4f}")

    print("\n--- PER CLASS METRICS ---")
    # metrics.box.maps contains mAP50-95 per class
    if hasattr(metrics.box, 'maps'):
        for i, m in enumerate(metrics.box.maps):
             name = metrics.names[i] if i in metrics.names else str(i)
             print(f"Class '{name}': mAP50-95={m:.4f}")
    
    # Try to access precision and recall if available in the object structure
    # Usually metrics.box.p and metrics.box.r are available (overall?)
    # For per class, it is often in metrics.box.p_curve or such, but kept simple here.

    print("\n--- RESULTS.CSV LATEST TRAINING METRICS ---")
    results_path = r'models/underwater_trash_detection/results.csv'
    df = pd.read_csv(results_path)
    # Strip whitespace from columns
    df.columns = [c.strip() for c in df.columns]
    last_row = df.iloc[-1]
    
    for col, val in last_row.items():
        print(f"{col}: {val}")

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
