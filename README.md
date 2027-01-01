# Automatic Vehicle Number Plate Recognition Using Deep Learning

## Project Overview

This research project presents an Automatic Vehicle Number Plate Recognition (AVNPR) using the YOLOv8 deep learning model integrated into a Flask-based web application. The system supports vehicle number plate detection through uploaded images and real-time webcam processing.

A custom annotated dataset was used to train the model under varying environmental conditions, including different lighting conditions, weather conditions and vehicle types.

## Key Features

- YOLOv8-based vehicle number plate detection.
- Real-time webcam-based detection.
- Image-based number plate detection.
- Custom-trained deep learning model.
- Confidence-based prediction and bounding box visualization.
- Interactive web-based user interface.
- Local detection record management.

## Technologies and Frameworks

| Technology | Application |
|---|---|
| Python | Backend development |
| YOLOv8 | Deep learning and object detection |
| Flask | Web application framework |
| Flask-SocketIO | Real-time communication |
| OpenCV | Image and video processing |
| NumPy | Numerical computation |
| Pillow | Image processing |
| HTML, CSS and JavaScript | Frontend development |

## Research Results

- **Model:** YOLOv8
- **Training epochs:** 100
- **Reported accuracy:** 93.4%
- **Dataset:** Custom annotated vehicle dataset
- **Evaluation metrics:** Precision, recall, F1-score and confusion matrix

## Project Structure

```text
AVNPR/
├── client/
│   ├── static/
│   ├── index.html
│   ├── index.js
│   ├── style.css
│   ├── webcam.html
│   └── webcam.js
├── server/
│   ├── static/
│   │   └── License_plate.pt
│   ├── record/
│   └── index.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Execution

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the backend server:

```bash
cd server
python index.py
```

Open the frontend using a separate terminal from the project root:

```bash
cd client
python -m http.server 5500
```

Access the application at `http://localhost:5500`.

## Academic Information

**Authors:** Ahmad Ijaz and Tayyba Sarfraz

## Access and Confidentiality

This repository is private and intended for authorized academic and research purposes only.

Access to the source code, trained model weights and associated research materials is restricted to approved individuals. Unauthorized reproduction, redistribution or disclosure is not permitted.

All use and distribution remain subject to applicable institutional copyright, privacy and research permissions.
