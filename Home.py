import streamlit as st

# --- 1. ตั้งค่าหน้ากระดาษและสไตล์ ---
st.set_page_config(page_title="AI & Data Science Portfolio", layout="wide", page_icon="💧")

# ใช้ Custom CSS เพื่อตกแต่ง UI ให้ดูทันสมัย
st.markdown("""
    <style>
    /* แบนเนอร์หน้าแรกแบบไล่เฉดสีเน้นธีมน้ำและเทคโนโลยี */
    .hero-banner {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        padding: 60px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 40px;
        border-bottom: 5px solid #00d2ff;
    }
    
    /* การ์ดเมนูโปรเจคเน้นความสะอาดตา */
    .project-card {
        background-color: #1e2130;
        padding: 35px;
        border-radius: 15px;
        border-top: 5px solid #00d2ff;
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        height: 100%;
    }
    .project-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 35px rgba(0, 210, 255, 0.2);
    }
    
    .icon-box { font-size: 60px; margin-bottom: 20px; }
    .project-title { color: #00d2ff; font-size: 24px; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. Hero Section ---
st.markdown("""
    <div class="hero-banner">
        <h1 style='margin-bottom: 10px;'>  IS Project </h1>
        <p style='font-size: 20px; color: #cfcfcf;'> < Machine Learning & Neural Network Projects ></p>
    </div>
    """, unsafe_allow_html=True)

# --- 3. ส่วนแนะนำตัวและเป้าหมายโปรเจค ---
# --- ส่วนแนะนำตัวและวัตถุประสงค์โปรเจค (ปรับปรุงใหม่) ---



st.markdown("### 👋 ยินดีต้อนรับสู่ระบบวิเคราะห์ข้อมูล")
st.write("""
เว็บไซต์นี้เป็นศูนย์กลางการนำเสนอ ที่มุ่งเน้นการประยุกต์ใช้ปัญญาประดิษฐ์เพื่อยกระดับคุณภาพชีวิตและสิ่งแวดล้อม โดยมีวัตถุประสงค์หลัก 2 ประการ:""")

st.markdown("""
* **การเฝ้าระวังความปลอดภัยของน้ำดื่ม:** พัฒนาแบบจำลองเพื่อประเมินความปลอดภัยของแหล่งน้ำเบื้องต้น ช่วยลดความเสี่ยงจากการบริโภคสารปนเปื้อนในพื้นที่ที่ขาดแคลนเครื่องมือตรวจสอบทางเคมีขั้นสูง
* **การอนุรักษ์และการศึกษาด้านชีววิทยา:** ใช้เทคโนโลยี Computer Vision ในการระบุชนิดพันธุ์สัตว์โดยอัตโนมัติ เพื่อสนับสนุนนักวิจัยในการจัดหมวดหมู่ฐานข้อมูลสิ่งมีชีวิตและส่งเสริมการเรียนรู้ด้านสถาปัตยกรรมระบบนิเวศ""")
    
st.write("ปัจจุบันเรามุ่งเน้นการใช้ **Ensemble Learning** และ **Deep Learning** เพื่อให้ได้ผลลัพธ์ที่แม่นยำและเชื่อถือได้สูงสุดสำหรับการตัดสินใจที่สำคัญ")


st.markdown("""
 <div style='background-color: #1e2130; padding: 20px; border-radius: 15px; border: 1px solid #30363d;'>
    <h4 style='margin-top: 0; color: #00d2ff;'>🛠️ Core Technologies:</h4>
    <ul style='list-style-type: none; padding-left: 0;'>
        <li>🔹 <b>Web:</b> Python & Streamlit</li>
        <li>🔹 <b>Machine Learning:</b> Random Forest, XGBoost, SVM</li>
        <li>🔹 <b>Neural Network:</b> CNN - MobileNetV2</li>
    </ul>
</div>
""", unsafe_allow_html=True)
st.divider()

# --- 4. เมนูเลือกโปรเจค (หลัก) ---
st.header("📂 Featured Machine Learning Projects")
st.write("กรุณาเลือกโปรเจคที่ต้องการตรวจสอบรายละเอียดและการทำงานของระบบ")

# ปรับคอลัมน์เป็น 2 ส่วนหลัก (น้ำ และ สัตว์)
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="project-card">
            <div class="icon-box">💧</div>
            <div class="project-title">Water Quality AI</div>
            <p style='color: #cfcfcf; margin-top: 10px;'>ระบบจำแนกความปลอดภัยของน้ำดื่ม (Potability) โดยการวิเคราะห์ 9 ปัจจัยทางเคมีและฟิสิกส์ ด้วยเทคนิค Voting Classifier</p>
        </div>
        """, unsafe_allow_html=True)
    st.write("")
    if st.button("🌊 เข้าสู่ระบบพยากรณ์คุณภาพน้ำ", use_container_width=True):
        st.switch_page("pages/3_Water_Quality.py")
    if st.button("🧪 ดูรายละเอียดทางเทคนิค (Water Model)", use_container_width=True):
        st.switch_page("pages/1_Water_Model_Detail.py")

with col2:
    st.markdown("""
        <div class="project-card">
            <div class="icon-box">🐾</div>
            <div class="project-title">Animal Species Classifier</div>
            <p style='color: #cfcfcf; margin-bottom: 15px;'>ระบบจำแนกสายพันธุ์สัตว์ด้วยภาพถ่ายผ่านเทคโนโลยี Deep Learning (CNN) โดยใช้สถาปัตยกรรม MobileNetV2</p>
        </div>
        """, unsafe_allow_html=True)
    st.write("")
    if st.button("🔍 ทดสอบระบบจำแนกสายพันธุ์สัตว์", use_container_width=True):
        st.switch_page("pages/4_Animal_Species.py")
    if st.button("🧪 ดูรายละเอียดทางเทคนิค (Animal Species)", use_container_width=True):
        st.switch_page("pages/2_Animal_Model_Detail.py")

# --- 5. ส่วนท้ายหน้า ---
st.divider()
# st.markdown("<div style='text-align: center; color: #8b949e;'>พัฒนาโดยนักศึกษา Software Engineering / Computer Science | Independent Study Project 2026</div>", unsafe_allow_html=True)