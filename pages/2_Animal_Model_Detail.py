import streamlit as st
import pandas as pd

# ตั้งค่าหน้ากระดาษตามโจทย์ข้อ 4
st.set_page_config(page_title="Animal Model Details", layout="wide", page_icon="🐾")

# --- Custom CSS สำหรับการตกแต่ง ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .feature-box { background-color: #161b22; padding: 20px; border-radius: 10px; border-left: 5px solid #ff4b4b; margin-bottom: 20px; }
    .imperfection-box { background-color: #1c1c0c; padding: 20px; border-radius: 10px; border: 1px solid #856404; color: #ffcc00; margin-bottom: 20px; }
    .pipeline-step { background-color: #1e2130; padding: 15px; border-radius: 8px; border-left: 5px solid #4CAF50; margin-bottom: 10px; }
    .workflow-container { background-color: #161b22; padding: 25px; border-radius: 15px; border: 1px solid #30363d; }
    .metrics-card { background-color: #1e2130; padding: 20px; border-radius: 15px; text-align: center; border-top: 5px solid #2ecc71; margin-bottom: 20px;}
    .theory-box { background-color: #131720; padding: 20px; border-radius: 10px; border: 1px solid #00d2ff; line-height: 1.6; }
    </style>
    """, unsafe_allow_html=True)

# --- ส่วนที่ 1: รายละเอียดข้อมูลและแหล่งอ้างอิง ---
st.markdown("## 🐾 รายละเอียดแบบจำลอง Neural Network (Animal Species)")
st.write("**แหล่งอ้างอิงข้อมูล (Dataset Reference):** Kaggle - Animal Dataset 10 Species")
st.divider()

# --- เพิ่มส่วนนี้ไว้ใต้ st.markdown("## 🐾 รายละเอียดแบบจำลอง...") ---

st.markdown("""
<div style='background-color: #1e2130; padding: 15px; border-radius: 10px; border: 1px solid #30363d; margin-bottom: 20px;'>
    <h4 style='margin-top:0;'>📚 ข้อมูลอ้างอิงชุดข้อมูล (Dataset Reference)</h4>
    <p style='margin-bottom: 5px;'><b>ชื่อชุดข้อมูล:</b> Animal Dataset (10 Species Image Classifier)</p>
    <p style='margin-bottom: 5px;'><b>แหล่งที่มา:</b> <a href='https://www.kaggle.com/datasets/alessiocorrado99/animals10' target='_blank'>https://www.kaggle.com/datasets/alessiocorrado99/animals10</a></p>
    <p style='margin-bottom: 0;'><b>รายละเอียด:</b> ชุดข้อมูลรูปภาพสัตว์ 10 ชนิด รวมกว่า 20,000 รูป </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
        <div class="feature-box">
            <h4 style='margin-top:0;'>🔍 รายละเอียดลักษณะข้อมูล (Unstructured Data)</h4>
            <ul>
                <li><b>ประเภทข้อมูล:</b> รูปภาพ (Image Data) สีในรูปแบบ RGB</li>
                <li><b>จำนวนคลาส:</b> 10 สายพันธุ์สัตว์ที่แตกต่างกัน</li>
                <li><b>มิติข้อมูล:</b> ปรับแต่งให้มีขนาด 150x150 Pixels เพื่อมาตรฐานในการประมวลผล</li>
                <li><b>เป้าหมาย (Target):</b> ระบุชนิดสายพันธุ์สัตว์จากภาพถ่ายโดยอัตโนมัติ</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

st.markdown("""
        <div class="imperfection-box">
            <h4 style='margin-top:0;'>⚠️ ความไม่สมบูรณ์ของข้อมูล (Data Incompleteness)</h4>
            1. <b>Resolution Variation:</b> รูปภาพต้นฉบับมีขนาดและสัดส่วนที่หลากหลาย <br>
            2. <b>Lighting Conditions:</b> สภาพแสงและมุมมองในภาพมีความแตกต่างกันอย่างมาก <br>
            3. <b>Background Noise:</b> ฉากหลังของรูปภาพมีสิ่งรบกวนที่อาจส่งผลต่อการดึงคุณลักษณะ
        </div>
        """, unsafe_allow_html=True)

# --- ส่วนที่ 2: กระบวนการเตรียมข้อมูล (Data Pipeline) ---
st.divider()
st.header("2. ⚙️ กระบวนการเตรียมข้อมูลภาพ")

st.write("🛠️ **กระบวนการเตรียมข้อมูลภาพ (Image Preprocessing)**")
fe_data = {
    "กระบวนการ": ["Resizing", "Normalization", "Data Augmentation", "Array Conversion"],
    "วิธีการ": [
        "ปรับขนาดภาพทุกรูปให้เป็น 150x150 pixels เพื่อเข้าสู่ Input Layer",
        "ปรับค่าพิกเซลจาก 0-255 ให้อยู่ในช่วง 0-1 (Rescaling) เพื่อความเสถียร",
        "ใช้เทคนิค Rotation, Zoom และ Flip เพื่อเพิ่มความหลากหลายให้ข้อมูล",
        "แปลงข้อมูลภาพเป็น Numpy Array เพื่อให้โมเดลประมวลผลได้"
    ]
}
st.table(pd.DataFrame(fe_data))



# --- ส่วนที่ 3: อธิบายโมเดลและประสิทธิภาพ (Theory & Metrics) ---
st.divider()
st.header("3. 🧠 อธิบายโมเดลและประสิทธิภาพของแบบจำลอง")

# 3.1 ทฤษฎีโมเดล
st.markdown("""
<div class="theory-box">
    <h4>🚀 สถาปัตยกรรม MobileNetV2 และเทคนิค Transfer Learning</h4>
    <p>ในโปรเจคนี้เลือกใช้เทคนิค <b>Transfer Learning</b> เพื่อใช้ประโยชน์จากโมเดลที่ผ่านการฝึกฝนมาแล้ว:</p>
    <ul>
        <li><b>MobileNetV2:</b> โครงข่ายแบบ CNN ที่ใช้ <b>Depthwise Separable Convolutions</b> เพื่อลดภาระการคำนวณ</li>
        <li><b>Fine-tuning:</b> การปรับแต่งเลเยอร์ส่วนท้าย (Dense Layer) เพื่อจำแนกสัตว์ทั้ง 10 คลาส</li>
        <li><b>Softmax Activation:</b> ใช้แปลงผลลัพธ์สุดท้ายให้เป็นค่าความน่าจะเป็นในแต่ละสายพันธุ์</li>
    </ul>
</div>
""", unsafe_allow_html=True)



st.write("")
# 3.2 Model Performance
st.write("📈 **ประสิทธิภาพของแบบจำลอง (Model Performance Metrics)**")
acc_col1, acc_col2, acc_col3 = st.columns(3)
with acc_col1:
    st.markdown("<div class='metrics-card'><h4>Training Accuracy</h4><h2>83.0%</h2></div>", unsafe_allow_html=True)
with acc_col2:
    st.markdown("<div class='metrics-card'><h4>Validation Accuracy</h4><h2>86.6%</h2></div>", unsafe_allow_html=True)
with acc_col3:
    st.markdown("<div class='metrics-card'><h4>Loss Value</h4><h2>0.5271</h2></div>", unsafe_allow_html=True)

# --- ส่วนที่ 4: ขั้นตอนการทำงาน (System Workflow) ---
st.divider()
st.header("4. ⚙️ ขั้นตอนการทำงานและวิเคราะห์ (System Workflow)")

st.markdown("""
<div class="workflow-container">
    <h3 style='margin-top: 0; color: #4CAF50;'>🔍 ขั้นตอนวิเคราะห์ End-to-End Pipeline</h3>
    <ol style='line-height: 2;'>
        <li><b>Data Input:</b> ผู้ใช้ทำการอัปโหลดรูปภาพผ่านอินเตอร์เฟสของระบบ Streamlit</li>
        <li><b>Preprocessing:</b> ระบบปรับขนาดและทำ Normalization ข้อมูลภาพให้พร้อมพยากรณ์</li>
        <li><b>Deep Learning Prediction:</b> โมเดลประมวลผลผ่านเลเยอร์ต่างๆ เพื่อคำนวณค่าความมั่นใจ</li>
        <li><b>Output Results:</b> แสดงผลชื่อสายพันธุ์สัตว์ที่มีค่าความน่าจะเป็นสูงที่สุดแก่ผู้ใช้งาน</li>
    </ol>
</div>
""", unsafe_allow_html=True)

st.divider()
st.success("🎯 **สรุปแนวทาง:** การประยุกต์ใช้ Neural Network แบบ Pre-trained ช่วยให้การพัฒนาระบบมีความรวดเร็วและได้ประสิทธิภาพที่น่าพึงพอใจ")