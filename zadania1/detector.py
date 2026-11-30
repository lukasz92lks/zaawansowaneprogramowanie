import threading
from pathlib import Path

import cv2
import numpy as np
import requests


MODEL_DIR = Path(__file__).parent / "model"
net = cv2.dnn.readNetFromTensorflow(
    str(MODEL_DIR / "frozen_inference_graph.pb"),
    str(MODEL_DIR / "config.pbtxt"),
)
lock = threading.Lock()


def download_image(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    data = np.frombuffer(response.content, np.uint8)
    return cv2.imdecode(data, cv2.IMREAD_COLOR)


def count_people(image):
    blob = cv2.dnn.blobFromImage(image, size=(300, 300), swapRB=True)
    with lock:
        net.setInput(blob)
        detections = net.forward()

    people = 0
    for detection in detections[0, 0]:
        class_id = int(detection[1])
        confidence = detection[2]
        if class_id == 1 and confidence > 0.5:
            people += 1
    return people
