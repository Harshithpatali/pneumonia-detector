# # Pneumonia Detector 🩻🤖

This is a deep learning web app that detects pneumonia from chest X-ray images.  

## 🚀 Features
- Upload chest X-ray images
- Model predicts **Pneumonia** or **Normal**
- Deployed on **Google Cloud Run**

## 🛠️ Tech Stack
- Python, TensorFlow/Keras
- Flask / FastAPI
- Docker
- Google Cloud Run

## 📦 How to Run Locally
```bash
# Clone the repository
git clone https://github.com/Harshithpatali/pneumonia-detector.git
cd pneumonia-detector

# Build Docker
docker build -t pneumonia-detector .

# Run locally
docker run -p 8080:8080 pneumonia-detector


---

