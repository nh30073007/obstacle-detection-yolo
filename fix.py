# fix.py
import os

# Delete old corrupted files
files_to_delete = [
    "src/train.py",
    "config/__init__.py",
    "config/settings.py",
    "config/logging_config.py",
    "config/data_config.yaml"
]
for f in files_to_delete:
    if os.path.exists(f):
        os.remove(f)

# Recreate train.py
train_content = '''import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from ultralytics import YOLO
from config import get_settings, setup_logging

def train():
    logger = setup_logging()
    settings = get_settings()

    logger.info(f"Starting YOLOv8 training on device: {settings.DEVICE}")
    model = YOLO(settings.MODEL_NAME)

    results = model.train(
        data="config/data_config.yaml",
        epochs=settings.EPOCHS,
        batch=settings.BATCH_SIZE,
        imgsz=settings.IMG_SIZE,
        device=settings.DEVICE,
        workers=settings.WORKERS,
        project="models",
        name=settings.PROJECT_NAME,
        exist_ok=True,
        pretrained=True,
        optimizer="auto",
        verbose=True
    )

    logger.info(f"Training completed. Best model saved at: {results.save_dir}/weights/best.pt")
    return results

if __name__ == "__main__":
    train()
'''
with open("src/train.py", "w") as f:
    f.write(train_content)

# Recreate config/__init__.py
init_content = '''from .settings import Settings, get_settings
from .logging_config import setup_logging

__all__ = ["Settings", "get_settings", "setup_logging"]
'''
with open("config/__init__.py", "w") as f:
    f.write(init_content)

# Recreate config/settings.py
settings_content = '''import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseModel
from functools import lru_cache

load_dotenv()

class Settings(BaseModel):
    DATA_ROOT: Path = Path(os.getenv("DATA_ROOT", "./data"))
    TRAIN_IMGS: str = os.getenv("TRAIN_IMGS", "data/train/images")
    VAL_IMGS: str = os.getenv("VAL_IMGS", "data/valid/images")
    TEST_IMGS: str = os.getenv("TEST_IMGS", "data/test/images")
    EPOCHS: int = int(os.getenv("EPOCHS", "100"))
    BATCH_SIZE: int = int(os.getenv("BATCH_SIZE", "16"))
    IMG_SIZE: int = int(os.getenv("IMG_SIZE", "640"))
    DEVICE: str = os.getenv("DEVICE", "cpu")
    WORKERS: int = int(os.getenv("WORKERS", "4"))
    CONF_THRESH: float = float(os.getenv("CONF_THRESH", "0.25"))
    IOU_THRESH: float = float(os.getenv("IOU_THRESH", "0.45"))
    MODEL_NAME: str = os.getenv("MODEL_NAME", "yolov8n.pt")
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "obstacle_detection")

    def ensure_directories(self):
        self.DATA_ROOT.mkdir(parents=True, exist_ok=True)
        Path("models").mkdir(exist_ok=True)
        Path("logs").mkdir(exist_ok=True)

@lru_cache()
def get_settings():
    settings = Settings()
    settings.ensure_directories()
    return settings
'''
with open("config/settings.py", "w") as f:
    f.write(settings_content)

# Recreate config/logging_config.py
log_content = '''import logging
import sys

def setup_logging(level=logging.INFO):
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("logs/training.log", mode='a')
        ]
    )
    return logging.getLogger(__name__)
'''
with open("config/logging_config.py", "w") as f:
    f.write(log_content)

# Recreate config/data_config.yaml
yaml_content = '''path: ./data
train: train/images
val: valid/images
test: test/images

nc: 25
names:
  - Bike
  - Building
  - Car
  - Person
  - Stairs
  - Traffic sign
  - Electrical Pole
  - Road
  - Motorcycle
  - Dustbin
  - Dog
  - Manhole
  - Tree
  - Guard rail
  - Pedestrian crosswalk
  - Truck
  - Bus
  - Bench
  - Traffic Cone
  - Fire hydrant
  - Traffic Barrel
  - Plant Pot
  - Electrical Box
  - Chair
  - Bicycle Rack
'''
with open("config/data_config.yaml", "w") as f:
    f.write(yaml_content)

print("✅ সব ফাইল সঠিকভাবে পুনরুদ্ধার করা হয়েছে। এখন ট্রেনিং চালান:")
print("python src/train.py")