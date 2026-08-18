from flask import Flask, render_template, request
from ultralytics import YOLO
import os
import cv2
import uuid

app = Flask(__name__)

# Load trained YOLO model
MODEL_PATH = "runs/detect/models/industrial_defect_model-3/weights/best.pt"
model = YOLO(MODEL_PATH)

# Folders
UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        # Check uploaded file
        if "image" not in request.files:
            return "No image was uploaded."

        file = request.files["image"]

        if file.filename == "":
            return "No image was selected."

        # Create unique filename
        filename = uuid.uuid4().hex + "_" + file.filename

        upload_path = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        # Save uploaded image
        file.save(upload_path)

        print("Image uploaded:", upload_path)

        # Run YOLO detection
        results = model.predict(
            source=upload_path,
            conf=0.25
        )

        result = results[0]

        # Create annotated image
        annotated_image = result.plot()

        result_filename = "result_" + filename

        result_path = os.path.join(
            RESULT_FOLDER,
            result_filename
        )

        # Save result
        cv2.imwrite(
            result_path,
            annotated_image
        )

        print("Result saved:", result_path)

        # Get detections
        detections = []

        for box in result.boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            detections.append({
                "class": model.names[class_id],
                "confidence": round(confidence * 100, 2)
            })

        return render_template(
            "index.html",
            result_image=result_filename,
            detections=detections
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8000,
        debug=False
    )