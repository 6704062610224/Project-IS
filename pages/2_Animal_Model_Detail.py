import streamlit as st
import pandas as pd


st.set_page_config(page_title="Development Process - Animal AI", layout="wide", page_icon="🐾")


st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .content-card { background-color: #161b22; padding: 25px; border-radius: 15px; border: 1px solid #30363d; margin-bottom: 20px; }
    .header-text { color: #58a6ff; font-weight: 800; margin-bottom: 15px; }
    .theory-box { background-color: #131720; padding: 20px; border-radius: 10px; border-left: 5px solid #00d2ff; }
    .step-label { color: #2ecc71; font-weight: bold; }
    .metrics-container { display: flex; gap: 20px; margin-top: 15px; }
    .metric-item { background: #1e2130; padding: 15px; border-radius: 10px; flex: 1; text-align: center; border-top: 4px solid #2ecc71; }
    .workflow-box { background-color: #1a1c24; padding: 15px; border-radius: 10px; border-left: 5px solid #ff4b4b; margin-top: 10px; }
    .imperfection-box { background-color: #1c1c0c; padding: 20px; border-radius: 10px; border: 1px solid #856404; color: #ffcc00; margin-top: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🧠 แนวทางการพัฒนาแบบจำลอง Neural Network")
st.markdown("รายละเอียดเชิงลึกเกี่ยวกับกระบวนการสร้าง AI จำแนกสายพันธุ์สัตว์")
st.divider()


st.markdown("<h2 class='header-text'>1. ⚙️ การเตรียมข้อมูล (Data Preparation)</h2>", unsafe_allow_html=True)
with st.container():
    st.markdown("""
    <div class='content-card'>
        กระบวนการจัดการข้อมูลภาพ (Unstructured Data) เพื่อให้พร้อมสำหรับการฝึกฝนโมเดลประกอบด้วย:
        <ul>
            <li><b>Image Resizing:</b> ปรับขนาดรูปภาพทั้งหมดให้เป็น 150x150 pixels เพื่อเข้าสู่โครงสร้างโมเดล</li>
            <li><b>Data Normalization:</b> ทำการ Rescale ค่าพิกเซลสี ให้อยู่ในช่วง 0.0 ถึง 1.0 เพื่อความเสถียร</li>
            <li><b>Data Augmentation:</b> เพิ่มความหลากหลายเพื่อป้องกันปัญหา Overfitting</li>
        </ul>
    </div>
        <div class="imperfection-box">
            <h4 style='margin-top:0;'>⚠️ ความไม่สมบูรณ์ของข้อมูล (Data Incompleteness)</h4>
            1. <b>Variety & Noise:</b> ภาพถ่ายมีสภาพแสงและมุมมองที่หลากหลาย รวมถึงมีสิ่งรบกวนในฉากหลัง<br>
            2. <b>Resolution Variation:</b> รูปภาพต้นฉบับมีขนาดไม่เท่ากัน ทำให้ต้องเสียเวลาในกระบวนการปรับแต่ง<br>
            3. <b>Class Distribution:</b> ปริมาณภาพในสัตว์บางชนิดอาจมีความแตกต่างกันเล็กน้อย
        </div>
    """, unsafe_allow_html=True)



st.markdown("<h2 class='header-text'>2. 📚 ทฤษฎีของอัลกอริทึมที่พัฒนา (Algorithm Theory)</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='content-card'>
    <div class='theory-box'>
        <h4>🚀 MobileNetV2 & Transfer Learning</h4>
        <p>เราเลือกใช้สถาปัตยกรรม <b>MobileNetV2</b> ซึ่งโดดเด่นเรื่องความเร็วและการใช้ทรัพยากรน้อย:</p>
        <ul>
            <li><b>Depthwise Separable Convolutions:</b> เทคนิคที่ช่วยลดภาระการคำนวณแต่ยังคงความแม่นยำ</li>
            <li><b>Transfer Learning Concept:</b> การนำความรู้จากชุดข้อมูล ImageNet มาเป็นฐานเพื่อให้โมเดลเรียนรู้ได้เร็ว</li>
            <li><b>Softmax Function:</b> ใช้คำนวณค่าความน่าจะเป็นเพื่อสรุปสายพันธุ์สัตว์ที่ถูกต้อง</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)



st.markdown("<h2 class='header-text'>3. 🧪 ขั้นตอนการพัฒนาโมเดล (Model Development Steps)</h2>", unsafe_allow_html=True)
with st.container():
    st.markdown("""
    <div class='content-card'>
        <span class='step-label'>Step 1: Environment Setup</span> - ติดตั้ง Library เช่น TensorFlow และ Keras<br><br>
        <span class='step-label'>Step 2: Architecture Design</span> - กำหนดโครงสร้างโดยใช้ MobileNetV2 และ Dense Layer<br><br>
        <span class='step-label'>Step 3: Training Process</span> - ฝึกฝนด้วย Optimizer 'Adam' และ Loss 'Categorical Crossentropy'<br><br>
        <span class='step-label'>Step 4: Evaluation</span> - วัดประสิทธิภาพด้วยชุดข้อมูล Validation
        
    <div class='metrics-container'>
            <div class='metric-item'><b>Training Accuracy</b><br><h2>83.0%</h2></div>
            <div class='metric-item'><b>Validation Accuracy</b><br><h2>86.6%</h2></div>
            <div class='metric-item'><b>Final Loss</b><br><h2>0.5271</h2></div>
        </div> 
    </div> 
    """, unsafe_allow_html=True)


st.markdown("<h2 class='header-text'>4. ⚙️ กลไกการทำงานของแบบจำลอง (How it Works)</h2>", unsafe_allow_html=True)
with st.container():
    st.markdown("""
    <div class='content-card'>
        อธิบายกระบวนการทำงานแบบ End-to-End:
        <div class='workflow-box'><b>1. Feature Extraction:</b> สกัดคุณลักษณะเด่น เช่น รูปทรงหู ลายบนตัว</div>
        <div class='workflow-box'><b>2. Information Compression:</b> ลดมิติข้อมูลผ่านเลเยอร์ต่างๆ ของ MobileNetV2</div>
        <div class='workflow-box'><b>3. Classification:</b> คำนวณเปรียบเทียบกับสัตว์ 10 ชนิดที่เรียนรู้ไว้</div>
        <div class='workflow-box'><b>4. Output Confidence:</b> แสดงชื่อสัตว์และระดับความมั่นใจเป็นเปอร์เซ็นต์</div>
    </div>
    """, unsafe_allow_html=True)


# --- ส่วนที่ 5: แหล่งอ้างอิงข้อมูล (Data References) ---
st.markdown("<h2 class='header-text'>5. 🔗 แหล่งอ้างอิงข้อมูล (Data References)</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='content-card' style='border-left: 5px solid #ffcc00;'>
    <b>ชื่อชุดข้อมูล:</b> Animals-10 Dataset<br>
    <b>แหล่งที่มา:</b> <a href='https://www.kaggle.com/datasets/alessiocorrado99/animals10' target='_blank'>Kaggle - Animals-10</a><br>
    <b>ลักษณะข้อมูล:</b> รูปภาพสัตว์ 10 สายพันธุ์ จำนวนประมาณ 28,000 รูป สำหรับงาน Image Classification<br>
    <b>การนำไปใช้:</b> ใช้เป็นชุดข้อมูลสำหรับการฝึกฝน (Training) และทดสอบ (Testing) แบบจำลอง MobileNetV2
</div>
""", unsafe_allow_html=True)