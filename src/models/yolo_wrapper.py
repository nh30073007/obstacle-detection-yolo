{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a6262f6d-d17a-43a9-9720-d0f930f31ff1",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/models/yolo_wrapper.py\n",
    "import logging\n",
    "from ultralytics import YOLO\n",
    "from pathlib import Path\n",
    "from typing import Optional\n",
    "\n",
    "class YOLOWrapper:\n",
    "    def __init__(self, model_path: str = \"yolov8n.pt\", device: str = \"cpu\"):\n",
    "        self.logger = logging.getLogger(__name__)\n",
    "        self.model_path = model_path\n",
    "        self.device = device\n",
    "        self.model = None\n",
    "        self._load_model()\n",
    "    \n",
    "    def _load_model(self):\n",
    "        self.logger.info(f\"Loading YOLO model from {self.model_path} on device {self.device}\")\n",
    "        self.model = YOLO(self.model_path)\n",
    "        self.model.to(self.device)\n",
    "    \n",
    "    def train(self, data_yaml: str, epochs: int, batch: int, imgsz: int, **kwargs):\n",
    "        self.logger.info(f\"Starting training with {epochs} epochs, batch {batch}, imgsz {imgsz}\")\n",
    "        results = self.model.train(\n",
    "            data=data_yaml,\n",
    "            epochs=epochs,\n",
    "            batch=batch,\n",
    "            imgsz=imgsz,\n",
    "            device=self.device,\n",
    "            **kwargs\n",
    "        )\n",
    "        self.logger.info(f\"Training finished. Best model: {results.save_dir}/weights/best.pt\")\n",
    "        return results\n",
    "    \n",
    "    def predict(self, image_path: str, conf: float = 0.25, save: bool = False):\n",
    "        results = self.model.predict(image_path, conf=conf, save=save)\n",
    "        return results\n",
    "    \n",
    "    def evaluate(self, data_yaml: str):\n",
    "        results = self.model.val(data=data_yaml, device=self.device)\n",
    "        return results"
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
