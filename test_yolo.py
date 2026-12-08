from ultralytics import YOLO

print("=== Testing YOLO Setup for CivicSense AI ===")
model = YOLO('yolo11n.pt')
results = model('https://ultralytics.com/images/bus.jpg')

for result in results:
  print(f"[SUCCESS] Detected {len(result.boxes)} objects!")