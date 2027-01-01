# Automatic Vehicle Number Plate Recognition Using Deep Learning

## Overview
A YOLOv8-based vehicle number plate detection and recognition
prototype developed using Python, Flask and OpenCV. The system
supports image uploads and real-time webcam detection.

## Features
- YOLOv8-based number plate detection
- Custom-trained deep learning model
- Real-time webcam detection
- Image-based detection
- Interactive web interface
- Local detection record storage

## Technologies
- Python
- YOLOv8
- Flask
- Flask-SocketIO
- OpenCV
- NumPy
- HTML, CSS and JavaScript

## Research Results
- Training epochs: 100
- Custom annotated vehicle dataset

## Installation
Install the required dependencies:

    pip install -r requirements.txt

Place the authorized trained model in server/static/.

Start the backend:

    cd server
    python index.py

In a separate terminal, open the client folder:

    cd client
    python -m http.server 5500

Open http://localhost:5500 in your browser.


## Privacy
Private datasets and detection records are not distributed.
Model weights are subject to publication permission.