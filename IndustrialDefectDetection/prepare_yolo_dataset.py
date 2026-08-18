import os
import shutil

BASE_DIR = "NEU-DET"
OUTPUT_DIR = "NEU-YOLO"


def prepare_split(source_split, output_split):

    source_images = os.path.join(
        BASE_DIR, source_split, "images"
    )

    source_labels = os.path.join(
        BASE_DIR, source_split, "labels"
    )

    output_images = os.path.join(
        OUTPUT_DIR, "images", output_split
    )

    output_labels = os.path.join(
        OUTPUT_DIR, "labels", output_split
    )

    os.makedirs(output_images, exist_ok=True)
    os.makedirs(output_labels, exist_ok=True)

    image_count = 0
    label_count = 0

    for root, dirs, files in os.walk(source_images):

        for filename in files:

            if not filename.lower().endswith(
                (".jpg", ".jpeg", ".png")
            ):
                continue

            image_path = os.path.join(root, filename)

            destination_image = os.path.join(
                output_images,
                filename
            )

            shutil.copy2(
                image_path,
                destination_image
            )

            image_count += 1

            label_name = os.path.splitext(filename)[0] + ".txt"

            label_path = os.path.join(
                source_labels,
                label_name
            )

            if os.path.exists(label_path):

                destination_label = os.path.join(
                    output_labels,
                    label_name
                )

                shutil.copy2(
                    label_path,
                    destination_label
                )

                label_count += 1

    print()
    print(output_split.upper())
    print("----------------------")
    print("Images:", image_count)
    print("Labels:", label_count)


print("Preparing YOLO dataset...")
print()

prepare_split("train", "train")
prepare_split("validation", "val")

print()
print("Dataset preparation completed!")