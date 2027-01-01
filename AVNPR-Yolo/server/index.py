from flask import Flask, Response, request, jsonify
from flask_socketio import SocketIO
from PIL import Image
import time

import numpy as np
import cv2
import os, base64, io
from ultralytics import YOLO
from flask_cors import CORS, cross_origin  # Import the CORS extension

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

video = None

# below is the path of train model file, adjust path according to the folder
model = YOLO("C:/Users/PMYLS/Desktop/LP2/server/static/License_plate.pt")
threshold = 0.5

@app.route('/upload', methods=['GET', 'POST'])
@cross_origin(origin='*')
def upload_file():
    if request.method == 'POST':
        # print(request.files['image'])
        img_str = request.files['image']
        print(request.files) 
        # return "hello world"
        imgo = cv2.imdecode(np.frombuffer(img_str.read(), np.uint8), cv2.IMREAD_UNCHANGED)

        # plate detection starting
        results = model(imgo)[0]
        images = []
        for result in results.boxes.data.tolist():
            x1, y1, x2, y2, score, class_id = result
            
            if score > threshold:
                cv2.rectangle(imgo, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0),2)
                cv2.putText(imgo, results.names[int(class_id)].upper(), (int(x1), int(y1 - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1, cv2.LINE_AA)
                imgo = imgo[ int(y1-30):int(y2), int(x1):int(x2)]
                t = time.localtime()
                current_time = time.strftime(r"%H-%M-%S-%d-%m-%Y", t)                
                cv2.imwrite( os.getcwd() + "\\record\\" + current_time+".jpg" , imgo)
              
        

        
        # plate detection closing
        img = Image.fromarray(imgo.astype("uint8"))
        img_rgb = img.convert("RGB")
        

        rawBytes = io.BytesIO()
        
        img_rgb.save(rawBytes, "JPEG")
        rawBytes.seek(0)
        img_base64 = base64.b64encode(rawBytes.read())
        return jsonify({'status':str(img_base64)})
    

@app.route('/upload', methods=['GET', 'POST'])
def index():
    global streamFlag
    streamFlag = False 
    return "Default Message"

streamFlag = False

def gen(video):
    global streamFlag
    while streamFlag: 
        success, frame = video.read()
        results = model(frame)[0]
        for result in results.boxes.data.tolist():
            x1, y1, x2, y2, score, class_id = result
            if score > threshold:
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 4)
                cv2.putText(frame, results.names[int(class_id)].upper(), (int(x1), int(y1 - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3, cv2.LINE_AA)

     

        ret, jpeg = cv2.imencode('.jpg', frame)

        frame = jpeg.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')
    


@app.route('/webcam')
def video_feed():
    global video, streamFlag
    streamFlag = True
    video = cv2.VideoCapture(0)
    return Response(gen(video),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@socketio.on('connect')
def connect():
    print("Connected")

@socketio.on('release_cam')
def test(data):
    global streamFlag, video
    streamFlag = False 
    video.release()
    print("Tested") 

@socketio.on('test')
def test(data):
    global streamFlag, video
    streamFlag = False 
    
    video.release()
    print("Tested")

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)