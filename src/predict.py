{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d463f8a7-61c2-4c53-9394-e489ebf48e54",
   "metadata": {},
   "outputs": [],
   "source": [
    "import argparse\n",
    "import cv2\n",
    "from ultralytics import YOLO\n",
    "from pathlib import Path\n",
    "\n",
    "def predict(image_path, model_path=\"models/best.pt\", conf=0.25):\n",
    "    model = YOLO(model_path)\n",
    "    results = model.predict(image_path, save=True, conf=conf)\n",
    "    results[0].show()\n",
    "    return results\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    parser = argparse.ArgumentParser()\n",
    "    parser.add_argument(\"--image\", required=True, help=\"Path to input image\")\n",
    "    parser.add_argument(\"--model\", default=\"models/best.pt\", help=\"Path to trained model\")\n",
    "    parser.add_argument(\"--conf\", type=float, default=0.25, help=\"Confidence threshold\")\n",
    "    args = parser.parse_args()\n",
    "    predict(args.image, args.model, args.conf)"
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
