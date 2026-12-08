import os
from ultralytics import YOLO

MODEL_PATH = "yolo11n.pt"

try:
  yolo_model = YOLO(MODEL_PATH)
  print("[INFO] YOLO Vision Engine initialized successfully.")
except Exception as e:
  print(f"[WARNING] Could not load YOLO model: {e}")
  yolo_model = None


def detect_civic_issues(image_path: str) -> list:
  if not yolo_model or not os.path.exists(image_path):
    return []

  results = yolo_model(image_path, conf=0.30)[0]
  detections = []
  for box in results.boxes:
    class_id = int(box.cls[0])
    class_name = yolo_model.names[class_id]
    confidence = float(box.conf[0])

    detections.append({
        "class": class_name,
        "confidence": round(confidence, 2),
        "bbox": [round(coord, 1) for coord in box.xyxy[0].tolist()],
    })

  return detections