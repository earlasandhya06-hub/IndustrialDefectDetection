import os
import xml.etree.ElementTree as ET

# Dataset paths
BASE_DIR = "NEU-DET"

TRAIN_ANNOTATIONS = os.path.join(
    BASE_DIR, "train", "annotations"
)

TRAIN_LABELS = os.path.join(
    BASE_DIR, "train", "labels"
)

VAL_ANNOTATIONS = os.path.join(
    BASE_DIR, "validation", "annotations"
)

VAL_LABELS = os.path.join(
    BASE_DIR, "validation", "labels"
)

# Six defect classes
CLASSES = [
    "crazing",
    "inclusion",
    "patches",
    "pitted_surface",
    "rolled-in_scale",
    "scratches"
]


def convert_xml_to_yolo(xml_file, output_file):

    tree = ET.parse(xml_file)
    root = tree.getroot()

    # Image dimensions
    size = root.find("size")

    image_width = int(size.find("width").text)
    image_height = int(size.find("height").text)

    yolo_lines = []

    for obj in root.findall("object"):

        class_name = obj.find("name").text.strip()

        if class_name not in CLASSES:
            continue

        class_id = CLASSES.index(class_name)

        bbox = obj.find("bndbox")

        xmin = float(bbox.find("xmin").text)
        ymin = float(bbox.find("ymin").text)
        xmax = float(bbox.find("xmax").text)
        ymax = float(bbox.find("ymax").text)

        # Convert VOC coordinates to YOLO format
        x_center = ((xmin + xmax) / 2) / image_width
        y_center = ((ymin + ymax) / 2) / image_height

        width = (xmax - xmin) / image_width
        height = (ymax - ymin) / image_height

        yolo_lines.append(
            f"{class_id} {x_center:.6f} {y_center:.6f} "
            f"{width:.6f} {height:.6f}"
        )

    with open(output_file, "w") as file:
        file.write("\n".join(yolo_lines))


def convert_dataset(annotation_folder, label_folder):

    os.makedirs(label_folder, exist_ok=True)

    xml_files = [
        file
        for file in os.listdir(annotation_folder)
        if file.endswith(".xml")
    ]

    print(f"\nFound {len(xml_files)} XML files")

    for xml_file in xml_files:

        xml_path = os.path.join(annotation_folder, xml_file)

        txt_file = os.path.splitext(xml_file)[0] + ".txt"

        txt_path = os.path.join(label_folder, txt_file)

        convert_xml_to_yolo(xml_path, txt_path)

    print(f"Converted labels saved to: {label_folder}")


print("======================================")
print(" XML TO YOLO CONVERSION")
print("======================================")

print("\nConverting training annotations...")
convert_dataset(TRAIN_ANNOTATIONS, TRAIN_LABELS)

print("\nConverting validation annotations...")
convert_dataset(VAL_ANNOTATIONS, VAL_LABELS)

print("\n======================================")
print(" CONVERSION COMPLETED")
print("======================================")