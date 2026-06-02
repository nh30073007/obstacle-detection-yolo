{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "cad5a225-a0d3-43d9-be04-b95a2db38580",
   "metadata": {},
   "outputs": [],
   "source": [
    "import os\n",
    "import yaml\n",
    "\n",
    "def test_data_config():\n",
    "    with open(\"config/data_config.yaml\", \"r\") as f:\n",
    "        cfg = yaml.safe_load(f)\n",
    "    assert cfg[\"nc\"] == 25\n",
    "    assert len(cfg[\"names\"]) == 25\n",
    "\n",
    "def test_dataset_folders():\n",
    "    for split in ['train', 'valid', 'test']:\n",
    "        img_dir = f\"data/{split}/images\"\n",
    "        lbl_dir = f\"data/{split}/labels\"\n",
    "        assert os.path.exists(img_dir), f\"{img_dir} missing\"\n",
    "        assert os.path.exists(lbl_dir), f\"{lbl_dir} missing\""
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
