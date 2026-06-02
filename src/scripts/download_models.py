{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "cd14396a-1b4b-4a61-9be9-a779176cfb5e",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/scripts/download_models.py\n",
    "from ultralytics import YOLO\n",
    "\n",
    "def download_pretrained(model_name=\"yolov8n.pt\"):\n",
    "    \"\"\"প্রি-ট্রেইনড YOLOv8 মডেল ডাউনলোড করে models/ ফোল্ডারে সেভ করে।\"\"\"\n",
    "    import os\n",
    "    os.makedirs(\"models\", exist_ok=True)\n",
    "    model = YOLO(model_name)  # it will download automatically\n",
    "    model.model.save(f\"models/{model_name}\")\n",
    "    print(f\"Downloaded {model_name} to models/\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    download_pretrained(\"yolov8n.pt\")"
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
