{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9b0e3ac8-f20b-4b58-ac31-ce4a6bce9df2",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/train.py\n",
    "from ultralytics import YOLO\n",
    "from pathlib import Path\n",
    "\n",
    "def train():\n",
    "    checkpoint_path = Path(\"models/obstacle_detection/weights/last.pt\")\n",
    "    \n",
    "    if checkpoint_path.exists():\n",
    "        print(f\"✅ চেকপয়েন্ট পাওয়া গেছে: {checkpoint_path}\")\n",
    "        print(\"রিজিউম করছি...\")\n",
    "        model = YOLO(str(checkpoint_path))\n",
    "        model.train(resume=True, device=0)\n",
    "    else:\n",
    "        print(\"🆕 চেকপয়েন্ট নেই। নতুন ট্রেনিং শুরু হচ্ছে...\")\n",
    "        model = YOLO(\"yolov8n.pt\")\n",
    "        model.train(\n",
    "            data=\"config/data_config.yaml\",\n",
    "            epochs=100,\n",
    "            batch=4,\n",
    "            imgsz=416,\n",
    "            device=0,\n",
    "            workers=4,\n",
    "            project=\"models\",\n",
    "            name=\"obstacle_detection\",\n",
    "            exist_ok=True,\n",
    "            pretrained=True,\n",
    "            verbose=True,\n",
    "            save_period=5\n",
    "        )\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    train()"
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
