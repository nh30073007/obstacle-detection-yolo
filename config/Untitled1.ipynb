{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0718499a-db38-4f82-939a-764a7f0cd95f",
   "metadata": {},
   "outputs": [],
   "source": [
    "import os\n",
    "from pathlib import Path\n",
    "from dotenv import load_dotenv\n",
    "from pydantic import BaseModel, Field\n",
    "\n",
    "load_dotenv()\n",
    "\n",
    "class Settings(BaseModel):\n",
    "    # Paths\n",
    "    DATA_ROOT: Path = Path(os.getenv(\"DATA_ROOT\", \"./data\"))\n",
    "    TRAIN_IMGS: str = os.getenv(\"TRAIN_IMGS\", \"data/train/images\")\n",
    "    VAL_IMGS: str = os.getenv(\"VAL_IMGS\", \"data/valid/images\")\n",
    "    TEST_IMGS: str = os.getenv(\"TEST_IMGS\", \"data/test/images\")\n",
    "\n",
    "    # Training\n",
    "    EPOCHS: int = int(os.getenv(\"EPOCHS\", \"100\"))\n",
    "    BATCH_SIZE: int = int(os.getenv(\"BATCH_SIZE\", \"16\"))\n",
    "    IMG_SIZE: int = int(os.getenv(\"IMG_SIZE\", \"640\"))\n",
    "    DEVICE: str = os.getenv(\"DEVICE\", \"cpu\")\n",
    "    WORKERS: int = int(os.getenv(\"WORKERS\", \"4\"))\n",
    "    CONF_THRESH: float = float(os.getenv(\"CONF_THRESH\", \"0.25\"))\n",
    "    IOU_THRESH: float = float(os.getenv(\"IOU_THRESH\", \"0.45\"))\n",
    "\n",
    "    # Model\n",
    "    MODEL_NAME: str = os.getenv(\"MODEL_NAME\", \"yolov8n.pt\")\n",
    "    PROJECT_NAME: str = os.getenv(\"PROJECT_NAME\", \"obstacle_detection\")\n",
    "\n",
    "    def ensure_directories(self):\n",
    "        self.DATA_ROOT.mkdir(parents=True, exist_ok=True)\n",
    "        Path(\"models\").mkdir(exist_ok=True)\n",
    "        Path(\"logs\").mkdir(exist_ok=True)\n",
    "\n",
    "@staticmethod\n",
    "def get_settings():\n",
    "    return Settings()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
