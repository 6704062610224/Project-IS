import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
import json
import os

st.set_page_config(page_title="Animal Species Classifier", layout="wide", page_icon="◈")

# --- CSS (shared design system) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 3rem; padding-bottom: 3rem; max-width: 1100px; }

    .page-hero {
        padding: 60px 0 50px 0;
        border-bottom: 1px solid #1e2533;
        margin-bottom: 56px;
    }
    .page-label { font-size: 11px; font-weight: 500; letter-spacing: 4px; text-transform: uppercase; color: #4a7fa5; margin-bottom: 20px; }
    .page-title { font-family: 'DM Serif Display', serif; font-size: clamp(32px, 5vw, 54px); color: #e8eaf0; line-height: 1.1; margin: 0 0 16px 0; font-weight: 400; }
    .page-title em { color: #4a7fa5; font-style: italic; }
    .page-subtitle { font-size: 15px; color: #8a94aa; font-weight: 300; line-height: 1.7; }

    .section-label { font-size: 10px; font-weight: 500; letter-spacing: 4px; text-transform: uppercase; color: #3d5570; margin-bottom: 6px; }
    .section-title { font-family: 'DM Serif Display', serif; font-size: 22px; color: #c8cdd8; font-weight: 400; margin: 0 0 24px 0; padding-bottom: 14px; border-bottom: 1px solid #1e2533; }

    /* Species grid */
    .species-grid {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 8px;
        margin-bottom: 48px;
    }
    .species-item {
        background: #0d1117; border: 1px solid #1e2533;
        border-radius: 8px; padding: 12px 10px;
        text-align: center; font-size: 13px;
        color: #7a8799; font-weight: 300;
        transition: border-color 0.2s, color 0.2s;
    }
    .species-item:hover { border-color: #4a7fa5; color: #a0aec0; }
    .species-emoji { font-size: 20px; display: block; margin-bottom: 6px; }

    /* Upload zone */
    .upload-label { font-size: 10px; letter-spacing: 3px; text-transform: uppercase; color: #3d5570; margin-bottom: 16px; }
    [data-testid="stFileUploader"] { background: #0d1117 !important; border: 1px dashed #1e2533 !important; border-radius: 12px !important; padding: 8px !important; }
    [data-testid="stFileUploader"] label { color: #4a5568 !important; font-size: 13px !important; }

    /* Back button */
    .stButton > button {
        background: transparent !important; border: 1px solid #1e2533 !important;
        color: #3d4a63 !important; border-radius: 8px !important;
        font-size: 12px !important; font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 0.5px !important; padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover { border-color: #4a7fa5 !important; color: #4a7fa5 !important; }

    /* Result panel */
    .result-panel { background: #0d1117; border: 1px solid #1e2533; border-radius: 12px; padding: 32px; height: 100%; }
    .result-panel-label { font-size: 10px; letter-spacing: 3px; text-transform: uppercase; color: #3d5570; margin-bottom: 24px; }
    .predicted-name {
        font-family: 'DM Serif Display', serif;
        font-size: 40px; color: #e8eaf0;
        font-weight: 400; line-height: 1.1;
        margin-bottom: 8px;
    }
    .predicted-name em { color: #4a7fa5; font-style: italic; }

    .conf-row { display: flex; align-items: center; gap: 12px; margin: 20px 0; }
    .conf-bar-bg { flex: 1; height: 4px; background: #131a24; border-radius: 2px; }
    .conf-bar-fill { height: 4px; background: #4a7fa5; border-radius: 2px; }
    .conf-pct { font-family: 'DM Serif Display', serif; font-size: 22px; color: #4a7fa5; min-width: 70px; text-align: right; }

    .top-preds { margin-top: 24px; border-top: 1px solid #1e2533; padding-top: 20px; }
    .pred-row { display: flex; justify-content: space-between; align-items: center; padding: 8px 0; border-bottom: 1px solid #0d1117; }
    .pred-row:last-child { border-bottom: none; }
    .pred-name { font-size: 13px; color: #7a8799; font-weight: 300; }
    .pred-score { font-size: 12px; color: #3d5570; font-weight: 400; letter-spacing: 1px; }

    /* Tip box */
    .tip-box { background: #0d1117; border: 1px solid #1e2533; border-radius: 10px; padding: 18px 24px; margin-top: 32px; }
    .tip-text { font-size: 13px; color: #4a5568; font-weight: 300; line-height: 1.7; }
    .tip-text b { color: #6a7a8f; }
    </style>
""", unsafe_allow_html=True)

# --- Backend ---
SPECIES_EMOJI = {
    "butterfly": "🦋", "cat": "🐱", "chicken": "🐔", "cow": "🐄",
    "dog": "🐶", "elephant": "🐘", "horse": "🐴", "sheep": "🐑",
    "spider": "🕷️", "squirrel": "🐿️"
}

@st.cache_resource
def load_model_and_labels():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    model_path = os.path.join(project_root, 'Neural Network', 'animals_cnn_model.h5')
    label_path = os.path.join(project_root, 'Neural Network', 'animal_labels.json')
    model = tf.keras.models.load_model(model_path)
    with open(label_path, 'r') as f:
        labels = json.load(f)
    return model, labels

try:
    animal_model, animal_labels = load_model_and_labels()
    model_loaded = True
except Exception as e:
    animal_labels = {str(i): name for i, name in enumerate(SPECIES_EMOJI.keys())}
    model_loaded = False

# --- Back nav ---
if st.button("← กลับหน้าหลัก"):
    st.switch_page("Home.py")
st.write("")

# --- Hero ---
st.markdown("""
<div class="page-hero">
    <div class="page-label">Prediction System · Project 02</div>
    <h1 class="page-title">Animal Species<br><em>Classifier</em></h1>
    <p class="page-subtitle">
        อัปโหลดภาพสัตว์เพื่อให้ระบบ Deep Learning จำแนกสายพันธุ์<br>รองรับ 10 สายพันธุ์ผ่านสถาปัตยกรรม MobileNetV2
    </p>
</div>
""", unsafe_allow_html=True)

# --- Species Grid ---
st.markdown('<div class="section-label">Supported Species</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">10 สายพันธุ์ที่รองรับ</div>', unsafe_allow_html=True)

species_list = list(animal_labels.values())
grid_html = '<div class="species-grid">'
for name in species_list:
    emoji = SPECIES_EMOJI.get(name.lower(), "◈")
    grid_html += f'<div class="species-item"><span class="species-emoji">{emoji}</span>{name.capitalize()}</div>'
grid_html += '</div>'
st.markdown(grid_html, unsafe_allow_html=True)

# --- Upload ---
st.markdown('<div class="section-label">Image Input</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">อัปโหลดรูปภาพสัตว์</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "วางหรือเลือกไฟล์ภาพ (JPG, JPEG, PNG)",
    type=["jpg", "jpeg", "png"],
    label_visibility="visible"
)

# --- Result ---
if uploaded_file is not None and model_loaded:
    image = Image.open(uploaded_file).convert('RGB')

    st.write("")
    st.markdown('<div class="section-label">Analysis Output</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">ผลการจำแนกสายพันธุ์</div>', unsafe_allow_html=True)

    img_col, result_col = st.columns([1, 1.2], gap="large")

    with img_col:
        st.image(image, use_container_width=True)

    with result_col:
        with st.spinner("กำลังวิเคราะห์..."):
            img_resized = image.resize((150, 150))
            img_array = np.expand_dims(np.array(img_resized).astype('float32') / 255.0, axis=0)
            prediction = animal_model.predict(img_array)[0]
            result_index = int(np.argmax(prediction))
            confidence = float(np.max(prediction)) * 100
            predicted_name = animal_labels[str(result_index)].capitalize()

            # Top 3
            top3_idx = np.argsort(prediction)[::-1][:3]

            emoji = SPECIES_EMOJI.get(animal_labels[str(result_index)].lower(), "◈")
            conf_int = int(confidence)

            st.markdown(f"""
            <div class="result-panel">
                <div class="result-panel-label">Predicted Species</div>
                <div style="font-size: 28px; margin-bottom: 4px;">{emoji}</div>
                <div class="predicted-name"><em>{predicted_name}</em></div>
                <div class="conf-row">
                    <div class="conf-bar-bg">
                        <div class="conf-bar-fill" style="width: {conf_int}%;"></div>
                    </div>
                    <div class="conf-pct">{confidence:.1f}%</div>
                </div>
                <div class="top-preds">
                    <div class="section-label" style="margin-bottom: 12px;">Top Predictions</div>
                    {''.join([
                        f'<div class="pred-row"><span class="pred-name">{animal_labels[str(i)].capitalize()}</span><span class="pred-score">{prediction[i]*100:.1f}%</span></div>'
                        for i in top3_idx
                    ])}
                </div>
            </div>
            """, unsafe_allow_html=True)

elif uploaded_file is not None and not model_loaded:
    st.markdown("""
    <div style="background: #1f0a0a; border: 1px solid #4a1a1a; border-radius: 12px; padding: 32px; text-align: center; margin-top: 24px;">
        <div style="color: #9a4a4a; font-size: 14px;">ไม่สามารถโหลดโมเดลได้ — กรุณาตรวจสอบไฟล์ <code>animals_cnn_model.h5</code></div>
    </div>
    """, unsafe_allow_html=True)

# --- Tip ---
st.markdown("""
<div class="tip-box">
    <div class="tip-text">
        <b>Tips for best results</b> — ใช้รูปภาพที่มีแสงสว่างเพียงพอ เห็นตัวสัตว์ชัดเจน และพื้นหลังไม่รกจนเกินไป
    </div>
</div>
""", unsafe_allow_html=True)