import streamlit as st
import pandas as pd

# --- 1. Page Config ---
st.set_page_config(page_title="Animal Model Development", layout="wide", page_icon="◈")

# --- 2. CSS (shared design system) ---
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
    .page-label {
        font-size: 11px; font-weight: 500; letter-spacing: 4px;
        text-transform: uppercase; color: #4a7fa5; margin-bottom: 20px;
    }
    .page-title {
        font-family: 'DM Serif Display', serif;
        font-size: clamp(32px, 5vw, 54px);
        color: #e8eaf0; line-height: 1.1; margin: 0 0 16px 0; font-weight: 400;
    }
    .page-title em { color: #4a7fa5; font-style: italic; }
    .page-subtitle { font-size: 15px; color: #8a94aa; font-weight: 300; line-height: 1.7; }

    .section-wrap { margin-bottom: 56px; }
    .section-label {
        font-size: 10px; font-weight: 500; letter-spacing: 4px;
        text-transform: uppercase; color: #3d5570; margin-bottom: 6px;
    }
    .section-title {
        font-family: 'DM Serif Display', serif;
        font-size: 24px; color: #c8cdd8; font-weight: 400;
        margin: 0 0 28px 0; padding-bottom: 16px; border-bottom: 1px solid #1e2533;
    }

    .card {
        background: #0d1117; border: 1px solid #1e2533;
        border-radius: 12px; padding: 32px; margin-bottom: 16px;
    }
    .card-title {
        font-size: 12px; font-weight: 500; letter-spacing: 2px;
        text-transform: uppercase; color: #4a7fa5; margin-bottom: 16px;
    }
    .card p, .card li { font-size: 14px; color: #8a94aa; line-height: 1.8; font-weight: 300; }
    .card b { color: #a0aec0; font-weight: 500; }
    .card ul { padding-left: 20px; margin: 0; }
    .card li { margin-bottom: 8px; }

    .card-warning {
        background: #0d1009; border: 1px solid #2a2200;
        border-radius: 12px; padding: 28px 32px; margin-bottom: 16px;
    }
    .card-warning .card-title { color: #b89010; }
    .card-warning p, .card-warning li { font-size: 14px; color: #8a7020; line-height: 1.8; font-weight: 300; }
    .card-warning b { color: #9a7a10; }

    /* Steps */
    .step {
        display: flex; gap: 20px; padding: 20px 0;
        border-bottom: 1px solid #131a24; align-items: flex-start;
    }
    .step:last-child { border-bottom: none; }
    .step-num {
        font-family: 'DM Serif Display', serif;
        font-size: 32px; color: #1e2533; line-height: 1; min-width: 36px; padding-top: 2px;
    }
    .step-name { font-size: 13px; font-weight: 500; color: #a0aec0; margin-bottom: 4px; }
    .step-desc { font-size: 14px; color: #7a8799; font-weight: 300; line-height: 1.7; }

    /* Algo grid */
    .algo-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 8px; }
    .algo-item { background: #0a0f16; border: 1px solid #1a2535; border-radius: 8px; padding: 16px 20px; }
    .algo-name { font-size: 12px; font-weight: 500; color: #4a7fa5; letter-spacing: 1px; margin-bottom: 6px; }
    .algo-desc { font-size: 13px; color: #7a8fa5; font-weight: 300; line-height: 1.6; }

    /* Metrics row */
    .metrics-row { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; margin-top: 24px; }
    .metric-box {
        background: #0a0f16; border: 1px solid #1a2535;
        border-radius: 8px; padding: 20px; text-align: center;
    }
    .metric-label { font-size: 10px; letter-spacing: 2px; text-transform: uppercase; color: #3d5570; margin-bottom: 10px; }
    .metric-value {
        font-family: 'DM Serif Display', serif;
        font-size: 32px; color: #c8cdd8; font-weight: 400; line-height: 1;
    }
    .metric-value.highlight { color: #4a7fa5; }

    /* Ref */
    .ref-card { background: #0d1117; border: 1px solid #1e2533; border-radius: 12px; padding: 28px 32px; }
    .ref-row { display: flex; gap: 16px; padding: 10px 0; border-bottom: 1px solid #131a24; font-size: 14px; }
    .ref-row:last-child { border-bottom: none; }
    .ref-key { font-size: 10px; letter-spacing: 2px; text-transform: uppercase; color: #3d5570; min-width: 130px; padding-top: 1px; }
    .ref-val { color: #8a94aa; font-weight: 300; }
    .ref-val a { color: #4a7fa5; text-decoration: none; }
    .ref-val a:hover { text-decoration: underline; }

    .stButton > button {
        background: transparent !important; border: 1px solid #1e2533 !important;
        color: #3d4a63 !important; border-radius: 8px !important;
        font-size: 12px !important; font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 0.5px !important; padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover { border-color: #4a7fa5 !important; color: #4a7fa5 !important; }
    </style>
""", unsafe_allow_html=True)

# --- 3. Back nav ---
if st.button("← กลับหน้าหลัก"):
    st.switch_page("Home.py")
st.write("")

# --- 4. Page Hero ---
st.markdown("""
<div class="page-hero">
    <div class="page-label">Model Documentation · Project 02</div>
    <h1 class="page-title">Animal Species <em>AI</em><br>Model Development</h1>
    <p class="page-subtitle">
        รายละเอียดเชิงลึกเกี่ยวกับกระบวนการสร้าง AI จำแนกสายพันธุ์สัตว์<br>ด้วยเทคโนโลยี Deep Learning และ Transfer Learning
    </p>
</div>
""", unsafe_allow_html=True)

# --- Section 1: Data Preparation ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 01</div>
    <div class="section-title">การเตรียมข้อมูล — Data Preparation</div>
    <div class="card">
        <div class="card-title">Image Data Pipeline</div>
        <ul>
            <li><b>Image Resizing</b> — ปรับขนาดรูปภาพทั้งหมดให้เป็น 150×150 pixels เพื่อให้เข้ากับโครงสร้างโมเดล</li>
            <li><b>Data Normalization</b> — Rescale ค่าพิกเซลให้อยู่ในช่วง 0.0–1.0 เพื่อความเสถียรของการฝึก</li>
            <li><b>Data Augmentation</b> — เพิ่มความหลากหลายของข้อมูล (flip, rotate, zoom) เพื่อป้องกัน Overfitting</li>
        </ul>
    </div>
    <div class="card-warning">
        <div class="card-title">⚠ Data Imperfection</div>
        <ul>
            <li><b>Variety & Noise</b> — ภาพถ่ายมีสภาพแสงและมุมมองที่หลากหลาย รวมถึงมีสิ่งรบกวนในฉากหลัง</li>
            <li><b>Resolution Variation</b> — รูปภาพต้นฉบับมีขนาดไม่เท่ากัน ต้องใช้เวลาในกระบวนการปรับแต่ง</li>
            <li><b>Class Distribution</b> — ปริมาณภาพในสัตว์บางชนิดอาจมีความแตกต่างกันเล็กน้อย</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Section 2: Algorithm Theory ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 02</div>
    <div class="section-title">ทฤษฎีของอัลกอริทึม — Algorithm Theory</div>
    <div class="card">
        <div class="card-title">MobileNetV2 & Transfer Learning</div>
        <p style="margin-bottom: 20px;">
            เลือกใช้สถาปัตยกรรม <b>MobileNetV2</b> ที่โดดเด่นด้านความเร็วและการใช้ทรัพยากรน้อย
            เหมาะสำหรับการ Deploy บน Edge Device และงาน Real-time Classification
        </p>
        <div class="algo-grid">
            <div class="algo-item">
                <div class="algo-name">Depthwise Separable Conv</div>
                <div class="algo-desc">ลดภาระการคำนวณลงอย่างมีนัยสำคัญโดยยังรักษาความแม่นยำไว้</div>
            </div>
            <div class="algo-item">
                <div class="algo-name">Transfer Learning</div>
                <div class="algo-desc">นำ weight จาก ImageNet มาเป็นฐาน ให้โมเดลเรียนรู้ feature ใหม่ได้เร็ว</div>
            </div>
            <div class="algo-item">
                <div class="algo-name">Fine-tuning</div>
                <div class="algo-desc">ปลด layer บนสุดออกและเพิ่ม Dense Layer ใหม่ให้ตรงกับ 10 สายพันธุ์</div>
            </div>
            <div class="algo-item">
                <div class="algo-name">Softmax Output</div>
                <div class="algo-desc">คำนวณค่าความน่าจะเป็นของแต่ละ class เพื่อสรุปสายพันธุ์ที่ถูกต้อง</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Section 3: Development Steps ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 03</div>
    <div class="section-title">ขั้นตอนการพัฒนาโมเดล — Development Steps</div>
    <div class="card">
        <div class="step">
            <div class="step-num">1</div>
            <div class="step-content">
                <div class="step-name">Environment Setup</div>
                <div class="step-desc">ติดตั้ง Library ที่จำเป็น เช่น TensorFlow, Keras และกำหนด GPU configuration</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">2</div>
            <div class="step-content">
                <div class="step-name">Architecture Design</div>
                <div class="step-desc">กำหนดโครงสร้างโดยใช้ MobileNetV2 เป็น base และต่อ Dense Layer สำหรับ classification</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">3</div>
            <div class="step-content">
                <div class="step-name">Training Process</div>
                <div class="step-desc">ฝึกฝนด้วย Optimizer 'Adam' และ Loss Function 'Categorical Crossentropy' พร้อม Early Stopping</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">4</div>
            <div class="step-content">
                <div class="step-name">Evaluation & Results</div>
                <div class="step-desc">วัดประสิทธิภาพด้วยชุดข้อมูล Validation และบันทึกโมเดลที่ดีที่สุด</div>
            </div>
        </div>
        <div class="metrics-row">
            <div class="metric-box">
                <div class="metric-label">Training Accuracy</div>
                <div class="metric-value">83.0<span style="font-size:16px; color:#3d5570">%</span></div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Validation Accuracy</div>
                <div class="metric-value highlight">86.6<span style="font-size:16px; color:#3d5570">%</span></div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Final Loss</div>
                <div class="metric-value">0.527</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Section 4: How it Works ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 04</div>
    <div class="section-title">กลไกการทำงาน — How the Model Works</div>
    <div class="card">
        <div class="step">
            <div class="step-num">①</div>
            <div class="step-content">
                <div class="step-name">Feature Extraction</div>
                <div class="step-desc">สกัดคุณลักษณะเด่นจากภาพ เช่น รูปทรงหู ลายบนตัว และโครงสร้างร่างกาย</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">②</div>
            <div class="step-content">
                <div class="step-name">Information Compression</div>
                <div class="step-desc">ลดมิติข้อมูลผ่าน Convolutional layer ต่างๆ ของ MobileNetV2 จนเหลือ feature vector</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">③</div>
            <div class="step-content">
                <div class="step-name">Classification</div>
                <div class="step-desc">เปรียบเทียบ feature กับสัตว์ 10 ชนิดที่โมเดลเรียนรู้มา ผ่าน Dense Layer</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">④</div>
            <div class="step-content">
                <div class="step-name">Output Confidence</div>
                <div class="step-desc">แสดงชื่อสัตว์และระดับความมั่นใจเป็นเปอร์เซ็นต์ผ่าน Softmax probability</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Section 5: References ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 05</div>
    <div class="section-title">แหล่งอ้างอิงข้อมูล — Data References</div>
    <div class="ref-card">
        <div class="ref-row">
            <span class="ref-key">Dataset</span>
            <span class="ref-val">Animals-10 Dataset</span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Source</span>
            <span class="ref-val"><a href='https://www.kaggle.com/datasets/alessiocorrado99/animals10' target='_blank'>Kaggle — alessiocorrado99/animals10 ↗</a></span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Records</span>
            <span class="ref-val">~28,000 รูปภาพ</span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Classes</span>
            <span class="ref-val">10 สายพันธุ์สัตว์</span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Usage</span>
            <span class="ref-val">Training & Testing แบบจำลอง MobileNetV2</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)