
import os
import yaml
import pandas as pd

models_dir = r"models/underwater_trash_detection"
args_path = os.path.join(models_dir, "args.yaml")
results_path = os.path.join(models_dir, "results.csv")

print("--- ARGS.YAML ---")
try:
    with open(args_path, 'r') as f:
        print(f.read())
except Exception as e:
    print(e)

print("\n--- RESULTS.CSV HEADER ---")
try:
    with open(results_path, 'r') as f:
        header = f.readline().strip()
        print(header)
        
        # Read last line
        for line in f:
            pass
        last_line = line.strip()
        
        print("\n--- RESULTS.CSV LAST LINE ---")
        print(last_line)
        
        # Parse for cleaner output
        cols = header.split(',')
        vals = last_line.split(',')
        print("\n--- PARSED METRICS ---")
        for c, v in zip(cols, vals):
            print(f"{c.strip()}: {v.strip()}")
            
except Exception as e:
    print(e)
