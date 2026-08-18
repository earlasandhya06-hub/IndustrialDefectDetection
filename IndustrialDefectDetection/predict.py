from ultralytics import YOLO

# ==============================
# LOAD TRAINED MODEL
# ==============================

model_path = "runs/detect/models/industrial_defect_model-3/weights/best.pt"

model = YOLO(model_path)

# ==============================
# TEST IMAGE
# ==============================

image_path = "NEU-YOLO/images/val/crazing_241.jpg"

print("======================================")
print(" INDUSTRIAL DEFECT DETECTION")
print("======================================")
print()
print("Model:", model_path)
print("Image:", image_path)
print()

# ==============================
# RUN PREDICTION
# ==============================

results = model.predict(
    source=image_path,
    conf=0.25,
    save=True
)

# ==============================
# DISPLAY RESULTS
# ==============================

detected = False

for result in results:

    if result.boxes is None or len(result.boxes) == 0:
        print("No defect detected.")
        continue

    for box in result.boxes:

        detected = True

        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        class_name = model.names[class_id]

        print("Defect     :", class_name)
        print("Confidence :", f"{confidence * 100:.2f}%")
        print()

# ==============================
# FINAL MESSAGE
# ==============================

print("======================================")

if detected:
    print("Defect detection completed successfully!")
else:
    print("No defect was detected.")

print("======================================")

print()
print("The result image with bounding boxes")
print("has been saved inside the runs/detect folder.")