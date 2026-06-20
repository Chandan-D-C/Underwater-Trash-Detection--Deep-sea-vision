import pandas as pd
try:
    df = pd.read_csv(r'c:\Users\PAVAN HAMBAR\OneDrive\Desktop\majortrash\models\underwater_trash_detection\results.csv')
    df.columns = [c.strip() for c in df.columns]
    row = df.iloc[-1]
    print(f"Epoch: {row['epoch']}")
    print(f"mAP50: {row['metrics/mAP50(B)']}")
    print(f"mAP50-95: {row['metrics/mAP50-95(B)']}")
    print(f"Precision: {row['metrics/precision(B)']}")
    print(f"Recall: {row['metrics/recall(B)']}")
    print(f"Box Loss: {row['val/box_loss']}")
except Exception as e:
    print(f"Error: {e}")
