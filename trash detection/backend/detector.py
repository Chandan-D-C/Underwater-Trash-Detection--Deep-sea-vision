"""
Detector Module
Handles model loading and inference
"""

import torch
from ultralytics import YOLO
from pathlib import Path
import cv2
import numpy as np
from config import BEST_MODEL, DEVICE, IMG_SIZE, CONFIDENCE_THRESHOLD, IOU_THRESHOLD
from impact_factors import get_impact_factor, get_impact_summary

class TrashDetector:
    """Underwater trash detection using YOLOv8"""
    
    def __init__(self, model_path=None):
        """Initialize detector with trained model"""
        self.model_path = model_path or BEST_MODEL
        self.device = DEVICE if torch.cuda.is_available() else 'cpu'
        self.model = None
        self.class_names = None
        
        self.load_model()
    
    def load_model(self):
        """Load the trained YOLO model"""
        if not Path(self.model_path).exists():
            raise FileNotFoundError(
                f"Model not found at {self.model_path}. "
                "Please train the model first: python scripts/train.py"
            )
        
        print(f"Loading model from {self.model_path}...")
        self.model = YOLO(self.model_path)
        self.class_names = self.model.names
        print(f"✓ Model loaded on {self.device}")
        print(f"✓ Classes: {list(self.class_names.values())}")
    
    def detect(self, image_path, conf_threshold=None, iou_threshold=None):
        """
        Detect trash in an image
        
        Args:
            image_path: Path to input image
            conf_threshold: Confidence threshold (default from config)
            iou_threshold: IoU threshold for NMS (default from config)
            
        Returns:
            Dictionary with detection results
        """
        conf = conf_threshold or CONFIDENCE_THRESHOLD
        iou = iou_threshold or IOU_THRESHOLD
        
        # Run inference
        results = self.model.predict(
            source=image_path,
            conf=conf,
            iou=iou,
            imgsz=IMG_SIZE,
            device=self.device,
            verbose=False
        )
        
        # Parse results
        detections = []
        result = results[0]  # First image
        
        if result.boxes is not None:
            boxes = result.boxes.xyxy.cpu().numpy()  # Bounding boxes
            confidences = result.boxes.conf.cpu().numpy()  # Confidence scores
            class_ids = result.boxes.cls.cpu().numpy().astype(int)  # Class IDs
            
            for box, conf, cls_id in zip(boxes, confidences, class_ids):
                class_name = self.class_names[cls_id]
                impact = get_impact_factor(class_name)
                
                detection = {
                    'class': class_name,
                    'class_id': int(cls_id),
                    'confidence': float(conf),
                    'bbox': {
                        'x1': float(box[0]),
                        'y1': float(box[1]),
                        'x2': float(box[2]),
                        'y2': float(box[3])
                    },
                    'impact_factor': {
                        'name': impact['name'],
                        'decomposition_time': impact['decomposition_time'],
                        'threat_level': impact['threat_level'],
                        'impact_score': impact['impact_score'],
                        'description': impact['description'],
                        'effects': impact['effects'],
                        # New Feature Fields
                        'eis_score': impact['eis_score'],
                        'sps_info': impact['sps_info']
                    }
                }
                detections.append(detection)
        
        # Get overall impact summary
        summary = get_impact_summary(detections)
        
        return {
            'detections': detections,
            'count': len(detections),
            'summary': summary
        }
    
    def draw_detections(self, image_path, detections, output_path):
        """
        Draw bounding boxes and labels on image
        
        Args:
            image_path: Path to input image
            detections: Detection results from detect()
            output_path: Path to save annotated image
        """
        # Read image
        image = cv2.imread(str(image_path))
        
        # Color map for threat levels
        threat_colors = {
            'Critical': (0, 0, 255),      # Red
            'High': (0, 140, 255),        # Orange
            'Moderate': (0, 255, 255),    # Yellow
            'Low': (0, 255, 0),           # Green
            'Unknown': (128, 128, 128)    # Gray
        }
        
        # Draw each detection
        for det in detections['detections']:
            bbox = det['bbox']
            x1, y1 = int(bbox['x1']), int(bbox['y1'])
            x2, y2 = int(bbox['x2']), int(bbox['y2'])
            
            # Custom Color Logic: Green for Bio (Low threat), Red for others
            threat = det['impact_factor']['threat_level']
            if threat == 'Low':  # Paper, Cardboard (Bio)
                color = (0, 255, 0)  # Green
            else:
                color = (0, 0, 255)  # Red
            
            # Draw bounding box
            cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)
            
            # Prepare label (Name/Class only)
            label = det['class'].replace("trash_", "").replace("_", " ").title()
            
            # Draw label background
            (label_width, label_height), _ = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )
            cv2.rectangle(
                image,
                (x1, y1 - label_height - 10),
                (x1 + label_width, y1),
                color,
                -1
            )
            
            # Draw label text
            cv2.putText(
                image,
                label,
                (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )
        
        # Summary text removed as requested
        
        # Save annotated image
        cv2.imwrite(str(output_path), image)
        
        return output_path
