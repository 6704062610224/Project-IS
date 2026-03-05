import streamlit as st
import pandas as pd

# 1. ตั้งค่าหน้ากระดาษตามโจทย์ข้อ 4
st.set_page_config(page_title="Water Model Development", layout="wide", page_icon="💧")

# --- Custom CSS เพื่อความเป็นมืออาชีพและ scannability ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .content-card { background-color: #161b22; padding: 25px; border-radius: 15px; border: 1px solid #30363d; margin-bottom: 20px; }
    .header-text { color: #58a6ff; font-weight: 800; margin-bottom: 15px; }
    .theory-box { background-color: #131720; padding: 20px; border-radius: 10px; border-left: 5px solid #00d2ff; }
    .step-label { color: #2ecc71; font-weight: bold; }
    .imperfection-box { background-color: #1c1c0c; padding: 20px; border-radius: 10px; border: 1px solid #856404; color: #ffcc00; margin-bottom: 20px; }
    .workflow-step { background-color: #1a1c24; padding: 15px; border-radius: 10px; border-left: 5px solid #ff4b4b; margin-top: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("💧 แนวทางการพัฒนาแบบจำลองวิเคราะห์คุณภาพน้ำ")
st.markdown("รายละเอียดกระบวนการสร้างระบบ AI สำหรับประเมินความปลอดภัยของน้ำดื่มด้วยเทคโนโลยี Ensemble Learning")
st.divider()

# --- ส่วนที่ 1: การเตรียมข้อมูล (Data Preparation) ---
st.markdown("<h2 class='header-text'>1. ⚙️ การเตรียมข้อมูล (Data Preparation)</h2>", unsafe_allow_html=True)
col_data1, col_data2 = st.columns([1.5, 1])

st.markdown("""
    <div class='content-card'>
        <h4>📊 การจัดการคุณลักษณะ (Feature Management)</h4>
        <ul>
            <li><b>Feature Selection:</b> คัดเลือกปัจจัยทางเคมี 9 รายการ เช่น pH, Sulfate, และ Cholramines</li>
            <li><b>Missing Value Imputation:</b> เติมค่าว่างด้วยค่าเฉลี่ย (Mean) โดยแยกตามกลุ่มผลลัพธ์ Potability เพื่อรักษาความแม่นยำ</li>
            <li><b>Feature Scaling:</b> ใช้ <b>StandardScaler</b> เพื่อปรับช่วงข้อมูลให้เท่ากัน ป้องกันโมเดลให้น้ำหนักกับค่าที่สูงเกินไป</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <div class="imperfection-box">
        <h4 style='margin-top:0;'>⚠️ ข้อมูลที่ไม่สมบูรณ์ (Data Imperfection)</h4>
        <ul>
            <li>ตรวจพบค่าว่าง (Null) จำนวนมากในคอลัมน์ pH และ Sulfate</li>
            <li>สัดส่วนข้อมูลมีความไม่สมดุล (Class Imbalance) ระหว่างน้ำที่ดื่มได้และไม่ได้</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# --- ส่วนที่ 2: ทฤษฎีของอัลกอริทึม (Algorithm Theory) ---
st.markdown("<h2 class='header-text'>2. 📚 ทฤษฎีของอัลกอริทึมที่พัฒนา (Algorithm Theory)</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='content-card'>
    <div class='theory-box'>
        <h4>🚀 Ensemble Learning & Soft Voting</h4>
        <p>หัวใจสำคัญของโปรเจคนี้คือการใช้เทคนิค <b>Ensemble Learning</b> เพื่อรวมจุดแข็งของหลายอัลกอริทึมเข้าด้วยกัน:</p>
        <ul>
            <li><b>Random Forest:</b> ใช้ Decision Trees หลายต้นมาช่วยกันตัดสินใจเพื่อลดความผิดพลาด</li>
            <li><b>XGBoost:</b> อัลกอริทึมที่เน้นการเรียนรู้จากข้อผิดพลาดในรอบก่อนหน้าเพื่อเพิ่มความแม่นยำสูง</li>
            <li><b>SVM:</b> ค้นหาขอบเขตการแบ่งข้อมูลที่ดีที่สุดในมิติที่ซับซ้อน</li>
            <li><b>Soft Voting:</b> การนำค่าความน่าจะเป็นจากทุกโมเดลมาหาค่าเฉลี่ยเพื่อผลลัพธ์ที่เชื่อถือได้ที่สุด</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)


# --- ส่วนที่ 3: ขั้นตอนการพัฒนาโมเดล (Model Development Steps) ---
st.markdown("<h2 class='header-text'>3. 🧪 ขั้นตอนการพัฒนาโมเดล (Model Development Steps)</h2>", unsafe_allow_html=True)
with st.container():
    st.markdown("""
    <div class='content-card'>
        <span class='step-label'>Step 1: EDA & Cleaning</span> - วิเคราะห์ความสัมพันธ์ของปัจจัยน้ำและจัดการค่าที่หายไป<br><br>
        <span class='step-label'>Step 2: Pipeline Creation</span> - สร้างระบบเตรียมข้อมูลอัตโนมัติเพื่อให้ผลการทดสอบเสถียร<br><br>
        <span class='step-label'>Step 3: Model Hyperparameter Tuning</span> - ปรับแต่งค่าพารามิเตอร์ของแต่ละโมเดลให้มีประสิทธิภาพสูงสุด<br><br>
        <span class='step-label'>Step 4: Integration</span> - รวมโมเดลเข้าด้วยกันด้วยระบบ Voting และทดสอบความแม่นยำด้วยข้อมูลส่วนที่ไม่เคยเห็น (Test Set)
    </div>
    """, unsafe_allow_html=True)

# --- ส่วนที่ 4: กลไกการทำงานของระบบ (How the System Works) [ส่วนที่เพิ่มใหม่] ---
st.markdown("<h2 class='header-text'>4. ⚙️ กลไกการทำงานของระบบ (How the System Works)</h2>", unsafe_allow_html=True)
with st.container():
    st.markdown("""
    <div class='content-card'>
        อธิบายขั้นตอนการประมวลผลข้อมูลตั้งแต่รับค่าจนถึงการสรุปผลการวิเคราะห์:
        <div class='workflow-step'>
            <b>1. Data Ingestion:</b> ระบบรับค่าคุณสมบัติทางเคมี 9 ปัจจัยจากผู้ใช้งานผ่านหน้าจอ Interface
        </div>
        <div class='workflow-step'>
            <b>2. Sequential Processing:</b> ข้อมูลถูกส่งเข้า Pipeline เพื่อเติมค่าว่างและปรับสเกล (Scaling) ให้พร้อมสำหรับการคำนวณ
        </div>
        <div class='workflow-step'>
            <b>3. Parallel Prediction:</b> ข้อมูลที่พร้อมแล้วจะถูกส่งไปยัง Random Forest, XGBoost และ SVM เพื่อให้แต่ละโมเดลประมวลผลพร้อมกัน
        </div>
        <div class='workflow-step'>
            <b>4. Soft Voting Consensus:</b> ระบบนำค่าความน่าจะเป็น (Probability) จากทั้ง 3 โมเดลมาหาค่าเฉลี่ย เพื่อสรุปผลลัพธ์สุดท้ายว่าน้ำปลอดภัยหรือไม่
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<h2 class='header-text'>5. 🔗 แหล่งอ้างอิงข้อมูล (Data References)</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='content-card' style='border-left: 5px solid #ffcc00;'>
    <b>ชื่อชุดข้อมูล:</b> Water Potability Dataset<br>
    <b>แหล่งที่มา:</b> <a href='https://www.kaggle.com/datasets/adityakadiwal/water-potability' target='_blank'>Kaggle - Water Potability</a><br>
    <b>จำนวนข้อมูล:</b> 3,276 รายการ พร้อมคุณลักษณะทางเคมี 9 ปัจจัย<br>
</div>
""", unsafe_allow_html=True)
