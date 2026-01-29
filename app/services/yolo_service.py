from ultralytics import YOLO
import json

detector = YOLO("weights/yolov8n.pt")
classifier = YOLO("weights/yolov8n-cls.pt")

# Object detection
def detect(img):
    result = detector(img)[0]
    return json.loads(result.to_json())

# Image Classification
def classify(img):
    results = classifier(img)[0]

    top5 = results.probs.top5
    names = results.names
    scores = results.probs.top5conf

    output = []

    for idx, conf in zip(top5, scores):
        output.append({
            "label": names[int(idx)],
            "confidence": float(conf)
        })
        

    return output

# Keypoint Detection. (Details of the Images)

