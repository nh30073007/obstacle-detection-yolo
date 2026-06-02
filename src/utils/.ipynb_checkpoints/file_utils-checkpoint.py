{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "37d95c7e-179d-4f8f-abf5-6b60fcfa72ec",
   "metadata": {},
   "outputs": [],
   "source": [
    "# src/utils/file_utils.py\n",
    "import os\n",
    "import shutil\n",
    "from pathlib import Path\n",
    "\n",
    "def ensure_dir(path: str):\n",
    "    Path(path).mkdir(parents=True, exist_ok=True)\n",
    "\n",
    "def list_files(path: str, extension: str = None):\n",
    "    files = []\n",
    "    for f in os.listdir(path):\n",
    "        if extension is None or f.endswith(extension):\n",
    "            files.append(os.path.join(path, f))\n",
    "    return files\n",
    "\n",
    "def copy_file(src: str, dst: str):\n",
    "    shutil.copy2(src, dst)"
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
