# 🚧 Obstacle Detection using YOLOv8

> Production‑grade obstacle detection system with 25 classes.  
> Built on Ultralytics YOLOv8, optimized for real‑time inference and easy deployment.

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-8.3.246-green.svg)](https://github.com/ultralytics/ultralytics)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

---

## 📌 Key Features

- **25 obstacle classes** (Bike, Building, Car, Person, Stairs, Traffic sign, Electrical Pole, Road, Motorcycle, Dustbin, Dog, Manhole, Tree, Guard rail, Pedestrian crosswalk, Truck, Bus, Bench, Traffic Cone, Fire hydrant, Traffic Barrel, Plant Pot, Electrical Box, Chair, Bicycle Rack)
- **Automatic checkpoint resume** – stop and resume training anytime
- **GPU accelerated** (CUDA) – fast training & inference
- **Modular configuration** – Pydantic settings, YAML dataset config
- **Comprehensive logging** – training metrics, confusion matrix, F1 curves
- **Docker support** – easy deployment
- **Makefile** – simplified training & prediction commands

---

## 🗂 Project Structure 

obstacle-detection-yolo/
├── config/ # Configuration (settings, logging, data.yaml)
├── data/ # Dataset (ignored by git)
├── models/ # Trained weights (best.pt, last.pt)
├── src/ # Source code
│ ├── train.py # Training script (auto‑resume)
│ ├── predict.py # Single image prediction
│ ├── evaluate.py # Evaluate on test set
│ ├── data/ # Dataset loaders & converters
│ ├── models/ # YOLO wrapper
│ ├── utils/ # Visualization, metrics, logger
│ └── scripts/ # Utility scripts (split, check labels)
├── logs/ # Training logs
├── tests/ # Unit tests
├── docs/ # Documentation
├── requirements.txt
├── Makefile
├── Dockerfile
└── README.md



---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/nh30073007/obstacle-detection-yolo.git
cd obstacle-detection-yolo

2. Setup environment

python -m venv venv
source venv/bin/activate      # Linux/Mac
# or
venv\Scripts\activate         # Windows

pip install -r requirements.txt


3. Prepare dataset
Place your YOLO‑format dataset under data/:


data/
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
└── test/
    ├── images/
    └── labels/


Update config/data_config.yaml with your class names and paths.

4. Configure environment
Copy .env.example to .env and adjust settings (device, batch size, epochs, etc.).

bash
cp .env.example .env
5. Train the model

make train

# or
python src/train.py
Training automatically resumes from models/obstacle_detection/weights/last.pt if available.

Best model saved to models/obstacle_detection/weights/best.pt.

6. Run inference


make predict IMAGE=path/to/image.jpg
# or
python src/predict.py --image test.jpg --model models/best.pt

7. Evaluate on test set


make eval
# or
python src/evaluate.py


🧪 Customization

Parameter	Description
DEVICE	cpu or 0 (GPU)
EPOCHS	Number of training epochs
BATCH_SIZE	Batch size (adjust based on GPU memory)
IMG_SIZE	Input image size (e.g., 416, 640)
TOP_K_RESULTS	Number of retrieved chunks (for RAG)
All parameters can be set in .env or directly in config/settings.py.


📊 Dataset Format (YOLO)
Each label .txt file contains one line per bounding box:

text
<class_id> <x_center> <y_center> <width> <height>
Coordinates are normalized to [0, 1].

Class IDs must match the order in data_config.yaml.

🤝 Contributing

make test

📄 License
Distributed under the MIT License. See LICENSE for more information.

🙏 Acknowledgements
Ultralytics YOLOv8

FastAPI (for backend – separate project)