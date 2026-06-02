{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "74e10d33-801f-4289-8581-9ec1930a2329",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/scripts/split_dataset.py\n",
    "import os\n",
    "import random\n",
    "import shutil\n",
    "from sklearn.model_selection import train_test_split\n",
    "\n",
    "def split_dataset(images_dir, labels_dir, output_root, train_ratio=0.7, val_ratio=0.2, test_ratio=0.1):\n",
    "    \"\"\"ইমেজ ও লেবেল ফাইলগুলোকে train/valid/test সেটে ভাগ করে।\"\"\"\n",
    "    images = [f for f in os.listdir(images_dir) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]\n",
    "    train_imgs, temp_imgs = train_test_split(images, test_size=val_ratio+test_ratio, random_state=42)\n",
    "    val_imgs, test_imgs = train_test_split(temp_imgs, test_size=test_ratio/(val_ratio+test_ratio), random_state=42)\n",
    "    \n",
    "    for split, img_list in zip(['train', 'valid', 'test'], [train_imgs, val_imgs, test_imgs]):\n",
    "        img_out = os.path.join(output_root, split, 'images')\n",
    "        lbl_out = os.path.join(output_root, split, 'labels')\n",
    "        os.makedirs(img_out, exist_ok=True)\n",
    "        os.makedirs(lbl_out, exist_ok=True)\n",
    "        for img in img_list:\n",
    "            shutil.copy(os.path.join(images_dir, img), img_out)\n",
    "            label_file = os.path.splitext(img)[0] + '.txt'\n",
    "            if os.path.exists(os.path.join(labels_dir, label_file)):\n",
    "                shutil.copy(os.path.join(labels_dir, label_file), lbl_out)\n",
    "    print(\"Dataset split completed.\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    split_dataset(\n",
    "        images_dir=\"data/raw/images\",\n",
    "        labels_dir=\"data/raw/labels\",\n",
    "        output_root=\"data\"\n",
    "    )"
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
