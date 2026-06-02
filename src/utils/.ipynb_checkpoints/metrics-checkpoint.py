{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "17753ec5-c30f-40ea-8747-24babb577520",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/utils/metrics.py\n",
    "import numpy as np\n",
    "from sklearn.metrics import average_precision_score\n",
    "\n",
    "def calculate_map(y_true, y_scores, num_classes):\n",
    "    \"\"\"একাধিক ক্লাসের জন্য mAP গণনা করে (সরলীকৃত) – YOLO নিজে দেয়, তবু উদাহরণ।\"\"\"\n",
    "    aps = []\n",
    "    for c in range(num_classes):\n",
    "        y_true_c = (y_true == c).astype(int)\n",
    "        y_scores_c = y_scores[:, c]\n",
    "        ap = average_precision_score(y_true_c, y_scores_c)\n",
    "        aps.append(ap)\n",
    "    return np.mean(aps)\n",
    "\n",
    "def calculate_precision_recall(tp, fp, fn):\n",
    "    precision = tp / (tp + fp + 1e-6)\n",
    "    recall = tp / (tp + fn + 1e-6)\n",
    "    return precision, recall"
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
