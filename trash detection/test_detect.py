
import requests
import os
import json

url = 'http://localhost:5000/api/detect'
# Use an absolute path that definitely exists
image_path = r'frontend/assets/home_bg.jpg'

if not os.path.exists(image_path):
    print(f"Error: {image_path} does not exist.")
    exit(1)

print(f"Sending request to {url}...")
try:
    with open(image_path, 'rb') as f:
        files = {'file': f}
        data = {'confidence': 0.1, 'draw_boxes': 'true'} # Low confidence to ensure detection
        response = requests.post(url, files=files, data=data)
    
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        res_json = response.json()
        print("Detections found:", len(res_json.get('detections', [])))
        if res_json.get('detections'):
            first_det = res_json['detections'][0]
            print("First Detection Keys:", first_det.keys())
            if 'impact_factor' in first_det:
                print("Impact Factor Keys:", first_det['impact_factor'].keys())
                print("EIS Score:", first_det['impact_factor'].get('eis_score', 'MISSING'))
                print("SPS Info:", first_det['impact_factor'].get('sps_info', 'MISSING'))
    else:
        print("Error Response:", response.text)
        
except Exception as e:
    print(f"Request failed: {e}")
