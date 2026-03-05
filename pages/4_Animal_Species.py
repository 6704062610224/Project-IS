import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
import json
import os

# 1. ตั้งค่าหน้ากระดาษให้ดูโปร่งและกว้าง
st.set_page_config(page_title="Animal Classifier AI", layout="wide", page_icon="🐾")

# 2. Advanced Custom CSS for modern look & feel
st.markdown("""
    <style>
        /* Main background and overall look */
        .main { background-color: #0d1117; color: #c9d1d9; }
        
        /* Header styling */
        h1 { color: #58a6ff; font-family: 'Inter', sans-serif; font-weight: 800; }
        
        /* Species Grid Section (Gradient Box) */
        .species-highlight-container {
            background: linear-gradient(135deg, #1f4037 0%, #295c52 100%);
            padding: 30px; border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            margin-bottom: 25px; border: 1px solid rgba(255,255,255,0.1);
        }
        .species-highlight-title {
            color: #ffffff; font-size: 1.5rem;
            font-weight: bold; margin-bottom: 20px;
            text-align: center; text-transform: uppercase; letter-spacing: 2px;
        }
        .species-grid {
            display: grid; grid-template-columns: repeat(5, 1fr);
            gap: 15px; text-align: center;
        }
        .species-item {
            background-color: rgba(255,255,255,0.1);
            color: #ffffff; padding: 12px;
            border-radius: 10px; font-weight: 500;
            backdrop-filter: blur(5px); border: 1px solid rgba(255,255,255,0.1);
            transition: transform 0.2s ease;
        }
        .species-item:hover { transform: translateY(-3px); background-color: rgba(255,255,255,0.2); }

        /* File Uploader styling */
        .uploadedFile { background-color: #161b22; border-radius: 10px; border: 2px dashed #30363d; padding: 20px; }
        .stButton>button {
            background-color: #2ea44f; color: white;
            border-radius: 8px; border: none;
            padding: 10px 20px; font-weight: bold;
        }

        /* Result Section */
        .result-container {
            background-color: #161b22; padding: 25px;
            border-radius: 15px; border: 1px solid #30363d;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }
        .result-header { color: #58a6ff; font-size: 1.3rem; margin-bottom: 15px; }
        .predicted-class { color: #ffeb3b; font-size: 2rem; font-weight: 800; margin: 10px 0; }
        
        /* Image Preview styling */
        .image-preview {
            border-radius: 15px; border: 3px solid #30363d;
            box-shadow: 0 4px 15px rgba(0,0,0,0.5);
        }
        
        /* Analysis Metrics styling */
        .metric-box {
            background-color: #0d1117; padding: 15px;
            border-radius: 10px; border: 1px solid #30363d;
            margin-bottom: 10px; text-align: center;
        }
        
        /* Radial Progress Bar implementation */
        .radial-progress {
            width: 120px; height: 120px;
            border-radius: 50%;
            background: radial-gradient(closest-side, #161b22 79%, transparent 80% 100%),
                        conic-gradient(#4caf50 var(--progress), #30363d 0);
            display: grid; place-items: center; margin: 0 auto;
        }
        .radial-progress::before {
            content: attr(data-progress) '%';
            color: #c9d1d9; font-size: 1.5rem; font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# 3. โหลดโมเดลและ Label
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
except Exception as e:
    st.error(f"ไม่สามารถโหลดโมเดลได้: {e}")
    animal_labels = None

# --- UI MAIN SECTION ---
st.markdown("<h1>🐾 Animal Species Classifier AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #8b949e; font-size: 1.1rem;'>สัมผัสพลังแห่งการจำแนกสายพันธุ์สัตว์ด้วยปัญญาประดิษฐ์ (Deep Learning)</p>", unsafe_allow_html=True)

# --- ส่วนที่ 1: Highlight Card แสดงรายชื่อสัตว์ (Gradients & Grid) ---
if animal_labels:
    species_list = list(animal_labels.values())
    st.markdown("""
        <div class="species-highlight-container">
            <div class="species-highlight-title">🎯 Supported Species (10 Types)</div>
            <div class="species-grid">
                {}
            </div>
        </div>
    """.format("".join([f'<div class="species-item">{species}</div>' for species in species_list])), unsafe_allow_html=True)

st.divider()

# --- ส่วนที่ 2: File Uploader Section ---
uploaded_file = st.file_uploader("อัปโหลดรูปภาพสัตว์ของคุณ (JPG, JPEG, PNG)...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Preprocessing: บังคับเป็น RGB
    image = Image.open(uploaded_file).convert('RGB') 
    
    # --- ส่วนที่ 3: Result Dashboard Section (modern layout) ---
    col1, col2 = st.columns([1, 1.2]) # สัดส่วน [ภาพ : ข้อมูล]

    with col1:
        # แสดงรูปภาพในกรอบดีไซน์สวยงาม
        st.markdown("<div class='image-preview'>", unsafe_allow_html=True)
        st.image(image, caption="รูปภาพที่อัปโหลด", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        with st.spinner('🧬 กำลังวิเคราะห์ลักษณะเด่นของสัตว์...'):
            img_resized = image.resize((150, 150))
            img_array = np.array(img_resized)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = img_array.astype('float32') / 255.0
            
            prediction = animal_model.predict(img_array)
            result_index = np.argmax(prediction)
            confidence = np.max(prediction) * 100
            
            # --- Analysis Result Dashboard ---
            st.markdown("""
                <div class="result-container">
                    <div class="result-header">📊 AI Analysis Result</div>
                    <div class="metric-box">
                        <div style="color: #8b949e;">Predicted Species:</div>
                        <div class="predicted-class">{}</div>
                    </div>
                    <div style="display: flex; gap: 15px; margin-top: 15px;">
                        <div class="metric-box" style="flex: 1;">
                            <div style="color: #8b949e;">Confidence Score:</div>
                            <div style="color: #4caf50; font-size: 1.5rem; font-weight: bold;">{:.2f}%</div>
                        </div>
                        <div class="metric-box" style="flex: 1; padding: 10px;">
                            <div class="radial-progress" data-progress="{}" style="--progress: {}%;"></div>
                        </div>
                    </div>
                </div>
            """.format(animal_labels[str(result_index)], confidence, int(confidence), int(confidence)), unsafe_allow_html=True)

st.divider()
st.markdown("""
    <div style='background-color: #161b22; padding: 15px; border-radius: 10px; border: 1px solid #30363d; text-align: center; color: #8b949e;'>
        💡 <b>Tip:</b> เพื่อความแม่นยำสูงสุด ควรใช้รูปภาพที่มีแสงสว่างเพียงพอและเห็นตัวสัตว์ชัดเจนครับ
    </div>
""", unsafe_allow_html=True)