{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "52a313a4-fecb-479a-aa56-a4d240a080b7",
   "metadata": {},
   "outputs": [],
   "source": [
    ".PHONY: setup train predict eval test clean\n",
    "\n",
    "setup:\n",
    "\tpip install -r requirements.txt\n",
    "\tpip install -r requirements-dev.txt\n",
    "\tmkdir -p models logs notebooks tests docs\n",
    "\n",
    "train:\n",
    "\tpython src/train.py\n",
    "\n",
    "predict:\n",
    "\tpython src/predict.py --image $(IMAGE) --model models/best.pt\n",
    "\n",
    "eval:\n",
    "\tpython src/evaluate.py\n",
    "\n",
    "test:\n",
    "\tpytest tests/ -v\n",
    "\n",
    "clean:\n",
    "\trm -rf logs/* models/*.pt .pytest_cache __pycache__\n",
    "\tfind . -type d -name \"__pycache__\" -exec rm -rf {} + 2>/dev/null || true"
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
