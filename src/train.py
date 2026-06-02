from ultralytics import YOLO
from pathlib import Path

def train():
    checkpoint_path = Path("models/obstacle_detection/weights/last.pt")
    
    if checkpoint_path.exists():
        print(f"✅ চেকপয়েন্ট পাওয়া গেছে: {checkpoint_path}")
        print("রিজিউম করছি...")
        model = YOLO(str(checkpoint_path))
        model.train(resume=True, device=0)
    else:
        print("🆕 চেকপয়েন্ট নেই। নতুন ট্রেনিং শুরু হচ্ছে...")
        model = YOLO("yolov8n.pt")
        model.train(
            data="config/data_config.yaml",
            epochs=100,
            batch=4,
            imgsz=416,
            device=0,
            workers=4,
            project="models",
            name="obstacle_detection",
            exist_ok=True,
            pretrained=True,
            verbose=True,
            save_period=5
        )

if __name__ == "__main__":
    train()