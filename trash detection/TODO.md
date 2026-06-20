# TODO

## Goal: Run the Underwater Trash Detection project end-to-end

### Step 1: Verify environment requirements
- [ ] Confirm Python version (recommend Python 3.12 as repo expects)
- [ ] Ensure internet access is stable OR retry dependency install

### Step 2: Install dependencies
- [ ] Run: pip install -r requirements.txt
- [ ] If connection resets persist, retry with lower parallelism / pip retry settings

### Step 3: Train or ensure model exists
- [ ] Confirm `models/underwater_trash_detection/weights/best.pt` exists
- [ ] If missing, run training: python scripts/train.py

### Step 4: Start backend and frontend
- [ ] Start backend: python backend/app.py
- [ ] Start frontend: serve `frontend/` via a simple static server (e.g., `python -m http.server 8000`)
- [ ] Open `http://localhost:8000`

### Step 5: Test detection API
- [ ] Run: python test_detect.py (or use UI upload)
- [ ] Confirm detections + impact_factor appear

### Step 6: Troubleshoot common issues
- [ ] Fix import/module path issues if any
- [ ] Fix device selection (cuda vs cpu) if GPU not available
- [ ] Handle missing `best.pt`

