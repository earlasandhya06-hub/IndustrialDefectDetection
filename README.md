# Industrial Defect Detection Using YOLO

## 📌 Project Overview

Industrial Defect Detection is a deep learning-based computer vision project that automatically detects defects in industrial surface images.

The project uses the **YOLO object detection algorithm** to identify defects such as cracks and surface irregularities. A Flask web application provides a simple interface where users can upload an image and receive the detected defect type along with its confidence score.

## 🎯 Objectives

* Detect defects automatically from industrial surface images.
* Train a YOLO object detection model on industrial defect data.
* Identify the location and type of defects using bounding boxes.
* Display detection confidence scores.
* Provide a user-friendly web interface using Flask.
* Demonstrate a complete deep learning workflow from dataset preparation to deployment.

## 🧠 Technologies Used

* **Python**
* **YOLO**
* **Ultralytics**
* **OpenCV**
* **Flask**
* **HTML/CSS**
* **PyTorch**
* **NumPy**
* **NEU-DET Dataset**

## 🗂️ Defect Classes

The project is based on the NEU surface defect dataset and includes industrial defect categories such as:

* Crazing
* Inclusion
* Patches
* Pitted Surface
* Rolled-in Scale
* Scratches

## 📁 Project Structure

```text
IndustrialDefectDetection/
│
├── app.py
├── train_yolo.py
├── yolo11n.pt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── uploads/
│
├── NEU-DET/
│   ├── training/
│   └── validation/
│
└── NEU-YOLO/
    ├── images/
    └── labels/
```

## ⚙️ How the Project Works

```text
Input Industrial Image
        ↓
Image Upload
        ↓
Flask Web Application
        ↓
YOLO Detection Model
        ↓
Defect Detection
        ↓
Bounding Boxes + Confidence
        ↓
Detection Result
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/earlasandhya06-hub/IndustrialDefectDetection.git
```

### 2. Open the project

```bash
cd IndustrialDefectDetection
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, you can activate the environment using:

```powershell
venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
pip install ultralytics flask opencv-python numpy
```

## 🏋️ Model Training

The YOLO model can be trained using:

```bash
python train_yolo.py
```

The trained model weights are generated during the training process.

The best-performing model can then be used for defect detection.

## 🌐 Run the Flask Application

Start the application with:

```bash
python app.py
```

You should see a local address similar to:

```text
http://127.0.0.1:5000
```

Open the address in a web browser.

## 🖼️ Using the Application

1. Open the Flask web application.
2. Upload an industrial surface image.
3. Click **Detect Defects**.
4. The YOLO model processes the image.
5. Detected defects are displayed with confidence scores.
6. The uploaded/detected image can be viewed through the application.

Example result:

```text
Defect: crazing
Confidence: 29.45%
```

## 📊 Model Output

The detector provides:

* Defect class
* Confidence score
* Location of the detected defect
* Bounding box around the detected region

## 🔬 Dataset

This project uses the **NEU Surface Defect Database (NEU-DET)**, a commonly used dataset for research on steel surface defect detection.

The dataset contains images representing different types of surface defects in steel materials.

## 💡 Applications

Industrial defect detection can be used for:

* Steel manufacturing
* Automated quality inspection
* Manufacturing quality control
* Surface inspection systems
* Production-line monitoring
* Automated visual inspection

## ✅ Advantages

* Automated defect inspection
* Faster than manual inspection
* Consistent detection
* Real-time or near-real-time inference is possible
* Easy-to-use web interface
* Can be extended to additional defect categories

## 🔮 Future Improvements

* Improve model accuracy with more training data.
* Add real-time webcam/video defect detection.
* Deploy the application to a cloud platform.
* Add defect statistics and analytics.
* Improve the web interface.
* Add more industrial defect categories.
* Optimize the model for faster inference.

## 👩‍💻 Author

**Sandhya**

GitHub:
https://github.com/earlasandhya06-hub

## 📄 License

This project is intended for educational and research purposes.
# IndustrialDefectDetection
