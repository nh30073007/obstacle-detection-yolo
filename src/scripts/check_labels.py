{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c1a669ff-be72-4347-9dfa-fd5d8316c0c6",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/scripts/check_labels.py\n",
    "import os\n",
    "import glob\n",
    "\n",
    "def check_labels(labels_dir, num_classes=25):\n",
    "    \"\"\"YOLO লেবেল ফাইলের ফরম্যাট ও ক্লাস আইডি যাচাই করে।\"\"\"\n",
    "    label_files = glob.glob(os.path.join(labels_dir, \"*.txt\"))\n",
    "    errors = []\n",
    "    for lf in label_files:\n",
    "        with open(lf, 'r') as f:\n",
    "            lines = f.readlines()\n",
    "            for line in lines:\n",
    "                parts = line.strip().split()\n",
    "                if len(parts) != 5:\n",
    "                    errors.append(f\"{lf}: Invalid line length {len(parts)}\")\n",
    "                    continue\n",
    "                try:\n",
    "                    class_id = int(parts[0])\n",
    "                    if class_id < 0 or class_id >= num_classes:\n",
    "                        errors.append(f\"{lf}: Class id {class_id} out of range\")\n",
    "                except ValueError:\n",
    "                    errors.append(f\"{lf}: Class id not integer\")\n",
    "                # coordinates should be float between 0-1\n",
    "                for coord in parts[1:]:\n",
    "                    try:\n",
    "                        val = float(coord)\n",
    "                        if val < 0 or val > 1:\n",
    "                            errors.append(f\"{lf}: Coordinate {coord} out of [0,1]\")\n",
    "                    except ValueError:\n",
    "                        errors.append(f\"{lf}: Coordinate not a number\")\n",
    "    if errors:\n",
    "        for err in errors:\n",
    "            print(err)\n",
    "    else:\n",
    "        print(\"All labels are valid.\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    check_labels(\"data/train/labels\", num_classes=25)"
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
