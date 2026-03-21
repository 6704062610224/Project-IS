import streamlit as st
import pandas as pd

# --- 1. Page Config ---
st.set_page_config(page_title="Water Model Development", layout="wide", page_icon="◎")

# --- 2. CSS (same design system as Home.py) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 3rem; padding-bottom: 3rem; max-width: 1100px; }

    /* ─── Page Hero ─── */
    .page-hero {
        padding: 60px 0 50px 0;
        border-bottom: 1px solid #1e2533;
        margin-bottom: 56px;
    }
    .page-label {
        font-size: 15px;
        font-weight: 500;
        letter-spacing: 4px;
        text-transform: uppercase;
        color: #4a7fa5;
        margin-bottom: 20px;
    }
    .page-title {
        font-family: 'DM Serif Display', serif;
        font-size: clamp(32px, 5vw, 54px);
        color: #e8eaf0;
        line-height: 1.1;
        margin: 0 0 16px 0;
        font-weight: 400;
    }
    .page-title em { color: #4a7fa5; font-style: italic; }
    .page-subtitle {
        font-size: 15px;
        color: #8a94aa;
        font-weight: 300;
        line-height: 1.7;
    }

    /* ─── Section ─── */
    .section-wrap {
        margin-bottom: 56px;
    }
    .section-label {
        font-size: 15px;
        font-weight: 500;
        letter-spacing: 4px;
        text-transform: uppercase;
        color: #3d5570;
        margin-bottom: 6px;
    }
    .section-title {
        font-family: 'DM Serif Display', serif;
        font-size: 24px;
        color: #c8cdd8;
        font-weight: 400;
        margin: 0 0 28px 0;
        padding-bottom: 16px;
        border-bottom: 1px solid #1e2533;
    }

    /* ─── Content Card ─── */
    .card {
        background: #0d1117;
        border: 1px solid #1e2533;
        border-radius: 12px;
        padding: 32px;
        margin-bottom: 16px;
    }
    .card-title {
        font-size: 20px;
        font-weight: 500;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #4a7fa5;
        margin-bottom: 16px;
    }
    .card p, .card li {
        font-size: 14px;
        color: #8a94aa;
        line-height: 1.8;
        font-weight: 300;
    }
    .card b { color: #a0aec0; font-weight: 500; }
    .card ul { padding-left: 20px; margin: 0; }
    .card li { margin-bottom: 8px; }

    /* ─── Warning card ─── */
    .card-warning {
        background: #0d1009;
        border: 1px solid #2a2200;
        border-radius: 12px;
        padding: 28px 32px;
        margin-bottom: 16px;
    }
    .card-warning .card-title { color: #b89010; }
    .card-warning p, .card-warning li {
        font-size: 14px;
        color: #8a7020;
        line-height: 1.8;
        font-weight: 300;
    }
    .card-warning b { color: #9a7a10; }

    /* ─── Workflow Steps ─── */
    .step {
        display: flex;
        gap: 20px;
        padding: 20px 0;
        border-bottom: 1px solid #131a24;
        align-items: flex-start;
    }
    .step:last-child { border-bottom: none; }
    .step-num {
        font-family: 'DM Serif Display', serif;
        font-size: 32px;
        color: #1e2533;
        line-height: 1;
        min-width: 36px;
        padding-top: 2px;
    }
    .step-content {}
    .step-name {
        font-size: 13px;
        font-weight: 500;
        color: #a0aec0;
        margin-bottom: 4px;
    }
    .step-desc {
        font-size: 14px;
        color: #7a8799;
        font-weight: 300;
        line-height: 1.7;
    }

    /* ─── Algorithm pills ─── */
    .algo-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
        margin-top: 8px;
    }
    .algo-item {
        background: #0a0f16;
        border: 1px solid #1a2535;
        border-radius: 8px;
        padding: 16px 20px;
    }
    .algo-name {
        font-size: 20px;
        font-weight: 500;
        color: #4a7fa5;
        letter-spacing: 1px;
        margin-bottom: 6px;
    }
    .algo-desc {
        font-size: 13px;
        color: #7a8fa5;
        font-weight: 300;
        line-height: 1.6;
    }

    /* ─── Reference card ─── */
    .ref-card {
        background: #0d1117;
        border: 1px solid #1e2533;
        border-radius: 12px;
        padding: 28px 32px;
    }
    .ref-row {
        display: flex;
        gap: 16px;
        padding: 10px 0;
        border-bottom: 1px solid #131a24;
        font-size: 14px;
    }
    .ref-row:last-child { border-bottom: none; }
    .ref-key {
        font-size: 20px;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #3d5570;
        min-width: 130px;
        padding-top: 1px;
    }
    .ref-val {
        color: #8a94aa;
        font-weight: 300;
    }
    .ref-val a { color: #4a7fa5; text-decoration: none; }
    .ref-val a:hover { text-decoration: underline; }

    /* back button */
    .stButton > button {
        background: transparent !important;
        border: 1px solid #1e2533 !important;
        color: #3d4a63 !important;
        border-radius: 8px !important;
        font-size: 12px !important;
        font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 0.5px !important;
        padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        border-color: #4a7fa5 !important;
        color: #4a7fa5 !important;
    }
    </style>
""", unsafe_allow_html=True)


# --- 3. Back nav ---
if st.button("← กลับหน้าหลัก"):
    st.switch_page("Home.py")

st.write("")

# --- 4. Page Hero ---
st.markdown("""
<div class="page-hero">
    <div class="page-label">Model Documentation · Project 01</div>
    <h1 class="page-title">Water Quality <em>AI</em><br>Model Development</h1>
    <p class="page-subtitle">
        รายละเอียดกระบวนการสร้างระบบ AI สำหรับประเมินความปลอดภัยของน้ำดื่ม<br>ด้วยเทคโนโลยี Ensemble Learning
    </p>
</div>
""", unsafe_allow_html=True)


# --- 5. Section 1: Data Preparation ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 01</div>
    <div class="section-title">การเตรียมข้อมูล — Data Preparation</div>
    <div class="card">
        <div class="card-title">Feature Management</div>
        <ul>
            <li><b>Feature Selection</b> — คัดเลือกปัจจัยทางเคมี 9 รายการ เช่น pH, Sulfate, และ Chloramines</li>
            <li><b>Missing Value Imputation</b> — เติมค่าว่างด้วยค่าเฉลี่ย (Mean) โดยแยกตามกลุ่มผลลัพธ์ Potability เพื่อรักษาความแม่นยำ</li>
            <li><b>Feature Scaling</b> — ใช้ StandardScaler เพื่อปรับช่วงข้อมูลให้เท่ากัน ป้องกันโมเดลให้น้ำหนักกับค่าที่สูงเกินไป</li>
        </ul>
    </div>
    <div class="card-warning">
        <div class="card-title">⚠ Data Imperfection</div>
        <ul>
            <li>ตรวจพบค่าว่าง (Null) จำนวนมากในคอลัมน์ <b>pH</b> และ <b>Sulfate</b></li>
            <li>สัดส่วนข้อมูลมีความไม่สมดุล (Class Imbalance) ระหว่างน้ำที่ดื่มได้และไม่ได้</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)


# --- 6. Section 2: Algorithm Theory ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 02</div>
    <div class="section-title">ทฤษฎีของอัลกอริทึม — Algorithm Theory</div>
    <div class="card">
        <div class="card-title">Ensemble Learning & Soft Voting</div>
        <p style="margin-bottom: 20px;">
            หัวใจสำคัญของโปรเจคนี้คือการใช้เทคนิค Ensemble Learning เพื่อรวมจุดแข็งของหลายอัลกอริทึมเข้าด้วยกัน
            ผ่านกลไก <b>Soft Voting</b> ที่นำค่าความน่าจะเป็นจากทุกโมเดลมาหาค่าเฉลี่ยเพื่อผลลัพธ์ที่เชื่อถือได้สูงสุด
        </p>
        <div class="algo-grid">
            <div class="algo-item">
                <div class="algo-name">Random Forest</div>
                <div class="algo-desc">ใช้ Decision Trees หลายต้นมาช่วยกันตัดสินใจเพื่อลดความผิดพลาด</div>
            </div>
            <div class="algo-item">
                <div class="algo-name">XGBoost</div>
                <div class="algo-desc">เรียนรู้จากข้อผิดพลาดในรอบก่อนหน้าแบบ Gradient Boosting เพื่อเพิ่มความแม่นยำ</div>
            </div>
            <div class="algo-item">
                <div class="algo-name">SVM</div>
                <div class="algo-desc">ค้นหาขอบเขตการแบ่งข้อมูลที่ดีที่สุดในมิติที่ซับซ้อน</div>
            </div>
            <div class="algo-item">
                <div class="algo-name">Soft Voting</div>
                <div class="algo-desc">เฉลี่ยค่าความน่าจะเป็นจากทั้ง 3 โมเดลเพื่อสรุปผลลัพธ์สุดท้าย</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# --- 7. Section 3: Development Steps ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 03</div>
    <div class="section-title">ขั้นตอนการพัฒนาโมเดล — Development Steps</div>
    <div class="card">
        <div class="step">
            <div class="step-num">1</div>
            <div class="step-content">
                <div class="step-name">EDA & Cleaning</div>
                <div class="step-desc">วิเคราะห์ความสัมพันธ์ของปัจจัยน้ำและจัดการค่าที่หายไปผ่าน Exploratory Data Analysis</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">2</div>
            <div class="step-content">
                <div class="step-name">Pipeline Creation</div>
                <div class="step-desc">สร้างระบบเตรียมข้อมูลอัตโนมัติเพื่อให้ผลการทดสอบมีความเสถียรและทำซ้ำได้</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">3</div>
            <div class="step-content">
                <div class="step-name">Hyperparameter Tuning</div>
                <div class="step-desc">ปรับแต่งค่าพารามิเตอร์ของแต่ละโมเดลด้วย Grid Search เพื่อประสิทธิภาพสูงสุด</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">4</div>
            <div class="step-content">
                <div class="step-name">Integration & Validation</div>
                <div class="step-desc">รวมโมเดลเข้าด้วยกันด้วยระบบ Voting และทดสอบความแม่นยำด้วย Test Set ที่ไม่เคยเห็นมาก่อน</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# --- 8. Section 4: System Workflow ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 04</div>
    <div class="section-title">กลไกการทำงาน — How the System Works</div>
    <div class="card">
        <div class="step">
            <div class="step-num">①</div>
            <div class="step-content">
                <div class="step-name">Data Ingestion</div>
                <div class="step-desc">รับค่าคุณสมบัติทางเคมี 9 ปัจจัยจากผู้ใช้งานผ่านหน้าจอ Interface</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">②</div>
            <div class="step-content">
                <div class="step-name">Sequential Processing</div>
                <div class="step-desc">ข้อมูลถูกส่งเข้า Pipeline เพื่อเติมค่าว่างและปรับสเกล (Scaling) ให้พร้อมสำหรับการคำนวณ</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">③</div>
            <div class="step-content">
                <div class="step-name">Parallel Prediction</div>
                <div class="step-desc">ข้อมูลถูกส่งไปยัง Random Forest, XGBoost และ SVM เพื่อประมวลผลพร้อมกัน</div>
            </div>
        </div>
        <div class="step">
            <div class="step-num">④</div>
            <div class="step-content">
                <div class="step-name">Soft Voting Consensus</div>
                <div class="step-desc">ระบบนำค่าความน่าจะเป็น (Probability) จากทั้ง 3 โมเดลมาหาค่าเฉลี่ย เพื่อสรุปผลว่าน้ำปลอดภัยหรือไม่</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# --- 9. Section 5: Data References ---
st.markdown("""
<div class="section-wrap">
    <div class="section-label">Section 05</div>
    <div class="section-title">แหล่งอ้างอิงข้อมูล — Data References</div>
    <div class="ref-card">
        <div class="ref-row">
            <span class="ref-key">Dataset</span>
            <span class="ref-val">Water Potability Dataset</span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Source</span>
            <span class="ref-val"><a href='https://www.kaggle.com/datasets/adityakadiwal/water-potability' target='_blank'>Kaggle — adityakadiwal/water-potability ↗</a></span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Records</span>
            <span class="ref-val">3,276 รายการ</span>
        </div>
        <div class="ref-row">
            <span class="ref-key">Features</span>
            <span class="ref-val">9 คุณลักษณะทางเคมีและฟิสิกส์</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)