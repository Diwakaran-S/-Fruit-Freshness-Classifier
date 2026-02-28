import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

IMG_SIZE = 128

st.set_page_config(page_title="Fruit Freshness Classifier", page_icon="🍎")

st.title("🍓 Fruit Freshness Classifier")
st.write("Upload a fruit image to check if it is Fresh or Rotten")

# Load model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("model/fruit_model.h5")

model = load_model()

# Upload image
uploaded_file = st.file_uploader("Choose an image...", type=["jpg","png","jpeg"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    img = image.resize((IMG_SIZE, IMG_SIZE))
    img_array = np.array(img)/255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    if prediction[0][0] > 0.5:
        st.error("❌ Rotten Fruit")
    else:
        st.success("✅ Fresh Fruit")