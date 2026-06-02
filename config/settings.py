import os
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
