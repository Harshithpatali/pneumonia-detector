import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Load model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("pneumonia_cnn.h5")

model = load_model()

# Preprocess function
def preprocess_image(image):
    img = image.resize((224, 224))   # same size used in training
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)  # batch dimension
    return img_array

# Streamlit UI
st.title("🩺 Pneumonia Detection from Chest X-ray")
st.write("Upload a chest X-ray image to check if it shows signs of **Pneumonia** or is **Normal**.")

uploaded_file = st.file_uploader("Upload X-ray Image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded X-ray", use_column_width=True)

    if st.button("Predict"):
        img_array = preprocess_image(image)
        prediction = model.predict(img_array)[0][0]

        if prediction > 0.5:
            st.error(f"⚠️ Pneumonia Detected with {prediction*100:.2f}% confidence")
        else:
            st.success(f"✅ Normal with {(1-prediction)*100:.2f}% confidence")
