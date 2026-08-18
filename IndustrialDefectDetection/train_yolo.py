from ultralytics import YOLO

model = YOLO("yolo11n.pt")

results = model.train(
    data="NEU-YOLO/data.yaml",
    epochs=5,
    imgsz=416,
    batch=4,
    workers=0,
    project="models",
    name="industrial_defect_model"
)

print("Training completed successfully!")