{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d25f2ec4-74fd-4238-8153-55c1f25c2e22",
   "metadata": {},
   "outputs": [],
   "source": [
    "from ultralytics import YOLO\n",
    "from config import get_settings\n",
    "\n",
    "def evaluate():\n",
    "    settings = get_settings()\n",
    "    model = YOLO(\"models/best.pt\")\n",
    "    results = model.val(data=\"config/data_config.yaml\", device=settings.DEVICE)\n",
    "    print(f\"mAP50: {results.box.map50:.4f}, mAP50-95: {results.box.map:.4f}\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    evaluate()"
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
