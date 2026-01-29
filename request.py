import requests

# url
url = "http://127.0.0.1:8000/ai/classify"

# image path
img_path = "/home/a/Programming/Python/Yolo-detect-classify/images/Snapchat-1700703094(1).jpg"

with open(img_path, 'rb') as f:
    files = {"file": f}

    response = requests.post(url,files=files)

print(response.status_code)
print(response.json())
