from flask import Flask, render_template, request
import cv2
import numpy as np
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["leaf"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    img = cv2.imread(filepath)
    img = cv2.resize(img, (300,300))

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower_green = np.array([20,30,30])
    upper_green = np.array([100,255,255])

    mask = cv2.inRange(hsv, lower_green, upper_green)

    green_pixels = np.sum(mask > 0)
    total_pixels = mask.size

    ratio = green_pixels / total_pixels

    if ratio > 0.25:
        result = "Healthy Plant ✅"
    else:
        result = "Diseased Plant ⚠"

    return render_template("index.html",
                           prediction=result,
                           image=file.filename)


if __name__ == "__main__":
    app.run(debug=True)