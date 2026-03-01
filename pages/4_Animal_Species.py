import streamlit as st
import numpy as np
import json
import os
import pandas as pd
import plotly.express as px
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# --- 1. ตั้งค่าหน้ากระดาษและสไตล์ ---
st.set_page_config(page_title="Animal Species Classifier", layout="wide", page_icon="🐾")

st.markdown("""
    <style>
    .prediction-card {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #4CAF50;
    }
    .species-tag {
        background-color: #262730;
        padding: 5px 15px;
        border-radius: 20px;
        border: 1px solid #4CAF50;
        display: inline-block;
        margin: 5px;
        font-size: 14px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🐾 Animal Species Classifier")
st.markdown("วิเคราะห์สายพันธุ์สัตว์ด้วยเทคนิค **Transfer Learning (MobileNetV2)**")

# --- 2. ฟังก์ชันโหลดโมเดลและรายชื่อสัตว์ ---
@st.cache_resource
def load_nn_resources():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    model_path = os.path.join(base_dir, 'Neural Network', 'animals_cnn_model.h5')
    label_path = os.path.join(base_dir, 'Neural Network', 'animal_labels.json')
    
    if not os.path.exists(model_path) or not os.path.exists(label_path):
        return f"ไม่พบไฟล์ที่: {model_path}", None

    try:
        model = load_model(model_path)
        with open(label_path, 'r', encoding='utf-8') as f:
            labels = json.load(f)
        return model, labels
    except Exception as e:
        return str(e), None

animal_model, animal_labels = load_nn_resources()

if isinstance(animal_model, str):
    st.error(f"💥 เกิดข้อผิดพลาด: {animal_model}")
else:
    # --- ส่วนที่เพิ่มใหม่: แสดงรายชื่อสัตว์ที่โมเดลรองรับ ---
    st.write("### 🐕 สัตว์ที่ระบบสามารถจำแนกได้")
    species_list = list(animal_labels.values())
    
    # แสดงเป็นแถบ Tags สวยงาม
    html_tags = "".join([f'<div class="species-tag">{s.upper()}</div>' for s in species_list])
    st.markdown(html_tags, unsafe_allow_html=True)
    st.divider()

    # --- 3. ส่วนการอัปโหลดและ Layout ---
    col1, col2 = st.columns([1, 1.2], gap="large")
    
    with col1:
        st.subheader("📸 Upload Image")
        uploaded_file = st.file_uploader("เลือกรูปภาพสัตว์...", type=["jpg", "jpeg", "png"])
        
        if uploaded_file:
            img = Image.open(uploaded_file)
            st.image(img, caption='รูปภาพที่คุณอัปโหลด', use_container_width=True)
            predict_btn = st.button("🚀 เริ่มการทำนายผล")

    with col2:
        st.subheader("🎯 Analysis Result")
        if uploaded_file and predict_btn:
            with st.spinner('AI กำลังวิเคราะห์รูปภาพ...'):
                # Preprocessing
                img_resized = img.resize((150, 150))
                img_array = image.img_to_array(img_resized)
                img_array = np.expand_dims(img_array, axis=0)
                img_array /= 255.0 
                
                prediction = animal_model.predict(img_array)
                result_idx = np.argmax(prediction)
                result_name = animal_labels.get(str(result_idx), "Unknown")
                confidence = np.max(prediction) * 100
                
                st.markdown(f"""
                    <div class="prediction-card">
                        <h2 style='color: #4CAF50; margin: 0;'>พันธุ์: {result_name.upper()}</h2>
                        <p style='font-size: 18px; color: #cfcfcf;'>สถานะ: วิเคราะห์เสร็จสิ้น</p>
                    </div>
                """, unsafe_allow_html=True)
                
                st.metric("ความมั่นใจ (Confidence Score)", f"{confidence:.2f}%")
                
                # กราฟความน่าจะเป็น
                df_prob = pd.DataFrame({
                    'Species': species_list, 
                    'Probability': prediction[0]
                }).sort_values('Probability', ascending=True)
                
                fig = px.bar(df_prob, x='Probability', y='Species', orientation='h',
                             color='Probability', color_continuous_scale='Greens',
                             template="plotly_dark")
                fig.update_layout(showlegend=False, height=400)
                st.plotly_chart(fig, use_container_width=True)