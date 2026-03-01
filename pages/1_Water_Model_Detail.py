import streamlit as st
import pandas as pd

# ตั้งค่าหน้ากระดาษให้เหมือนตัวอย่างโปรเจคเดิม
st.set_page_config(page_title="Water Quality Model Detail", layout="wide", page_icon="📄")

# --- Custom CSS สำหรับการตกแต่ง ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMarkdown h1, h2, h3 { color: #ffffff; }
    
    /* สไตล์กล่องข้อความอธิบาย Features */
    .feature-box {
        background-color: #161b22;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #ff4b4b;
        margin-bottom: 20px;
    }
    
    /* สไตล์กล่องความไม่สมบูรณ์ของข้อมูล */
    .imperfection-box {
        background-color: #1c1c0c;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #856404;
        color: #ffcc00;
        margin-bottom: 20px;
    }

    /* สไตล์ขั้นตอน Pipeline */
    .pipeline-step {
        background-color: #1e2130;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #4CAF50;
        margin-bottom: 10px;
    }

    /* สไตล์ System Workflow */
    .workflow-container {
        background-color: #161b22;
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #30363d;
    }
    
    .factor-title { color: #4CAF50; font-size: 1.2rem; font-weight: bold; }
    .factor-desc { color: #8b949e; font-size: 0.9rem; }
    </style>
    """, unsafe_allow_html=True)

# --- ส่วนที่ 1: รายละเอียดข้อมูลและคุณลักษณะ ---
st.markdown("## 📄 รายละเอียดข้อมูลและแบบจำลอง (Water Quality)")

st.markdown("### 1. 📁 ข้อมูล Dataset และคุณลักษณะ (Features)")
st.write("**ที่มาของข้อมูล:** https://www.kaggle.com/datasets/adityakadiwal/water-potability")

# รายละเอียด Features
st.markdown("""
    <div class="feature-box">
        <h4 style='margin-top:0;'>🔍 รายละเอียด Features ทั้งหมด</h4>
        <ul>
            <li><b>ข้อมูลพื้นฐานทางเคมี:</b> ph (ความเป็นกรด-ด่าง), Hardness (ความกระด้าง)</li>
            <li><b>สารละลายและแร่ธาตุ:</b> Solids (TDS), Chloramines, Sulfate, Conductivity</li>
            <li><b>สิ่งเจือปนและคุณภาพ:</b> Organic_carbon, Trihalomethanes, Turbidity (ความขุ่น)</li>
            <li><b>เป้าหมาย (Target):</b> Potability (0: ไม่ปลอดภัย, 1: ปลอดภัย)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ความไม่สมบูรณ์ของข้อมูล
st.markdown("""
    <div class="imperfection-box">
        <h4 style='margin-top:0;'>⚠️ ความไม่สมบูรณ์ของข้อมูล (Data Imperfection):</h4>
        1. <b>Missing Values:</b> ตรวจพบข้อมูลสูญหายในคอลัมน์ ph, Sulfate และ Trihalomethanes <br>
        2. <b>Class Imbalance:</b> สัดส่วนน้ำที่ดื่มไม่ได้ (0) มีมากกว่าน้ำที่ดื่มได้ (1) <br>
        3. <b>Feature Variation:</b> ข้อมูลมีหน่วยวัดที่ต่างกันมาก เช่น ph (0-14) และ Solids (หลักหมื่น)
    </div>
    """, unsafe_allow_html=True)

# --- ส่วนที่ 2: กระบวนการจัดการข้อมูล (Data Pipeline) ---
st.divider()
st.markdown("### 2. ⚙️ กระบวนการเตรียมข้อมูล (Data Pipeline)")

# 2.1 Data Cleaning
st.write("📌 **Data Cleaning**")
cleaning_list = [
    "1. **Column Name Standardization** — ปรับชื่อคอลัมน์ให้เป็น lowercase และใช้ underscore",
    "2. **Handling Missing Values** — เติมค่าว่างด้วยค่าเฉลี่ย (Mean) แยกตามกลุ่ม Potability",
    "3. **Duplicate Removal** — ตรวจสอบและกำจัดข้อมูลที่ซ้ำซ้อนด้วย `drop_duplicates()`",
    "4. **Outlier Detection** — ตรวจสอบค่าสารเคมีที่ผิดปกติทางสถิติเพื่อป้องกันโมเดลคลาดเคลื่อน"
]
for step in cleaning_list:
    st.markdown(f'<div class="pipeline-step">{step}</div>', unsafe_allow_html=True)

# 2.2 Feature Engineering
st.write("")
st.write("🛠️ **Feature Engineering**")
st.write("ขั้นตอนการสร้างและปรับแต่งฟีเจอร์เพิ่มเติมเพื่อเพิ่มประสิทธิภาพของโมเดล:")

fe_data = {
    "Feature / Process": [
        "Missing Data Imputation",
        "Feature Scaling",
        "Data Splitting",
        "Model Integration"
    ],
    "วิธีการ (Methodology)": [
        "ใช้ .fillna() โดยอ้างอิงค่าเฉลี่ยจากกลุ่มเป้าหมายเพื่อรักษาความสัมพันธ์ของข้อมูล",
        "ใช้ **StandardScaler** ปรับค่า Feature ทั้งหมดให้มีค่าเฉลี่ยเป็น 0 และ SD เป็น 1",
        "แบ่งข้อมูลออกเป็นชุด Train (80%) และ Test (20%) เพื่อประเมินผลประสิทธิภาพ",
        "รวมผลพยากรณ์จากโมเดล Ensemble เข้ากับระบบ Voting Classifier"
    ]
}
st.table(pd.DataFrame(fe_data))

# --- ส่วนที่ 3: แบบจำลองที่ใช้ ---
st.divider()
st.markdown("### 3. 🧠 แบบจำลองที่ใช้ (Models)")
st.write("เทคนิค Ensemble Learning แบบ **Soft Voting** เพื่อความแม่นยำสูงสุด")



col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.success("#### Random Forest\nจัดการข้อมูลที่มีความแปรปรวนสูงได้ดี")
with col_m2:
    st.success("#### XGBoost\nเน้นความแม่นยำสูงสุดด้วยการเรียนรู้แบบ Gradient")
with col_m3:
    st.success("#### SVM\nหาพื้นที่แบ่งแยกกลุ่มข้อมูลที่ซับซ้อนได้อย่างชัดเจน")

# --- ส่วนที่ 4: System Workflow ---
st.divider()
st.markdown("### ⚙️ ขั้นตอนการทำงานและการวิเคราะห์ (System Workflow)")

st.markdown("""
    <div class="workflow-container">
        <h4 style='color: #4CAF50; margin-top:0;'>🔍 ขั้นตอนวิเคราะห์ End-to-End Pipeline แบบละเอียด</h4>
        <ol style='line-height: 2;'>
            <li><b>Data Input:</b> รับค่าคุณสมบัติของน้ำ 9 ปัจจัยผ่านหน้าแอปพลิเคชัน</li>
            <li><b>Preprocessing:</b> ดำเนินการเติมค่าว่างทางสถิติและเตรียมฟีเจอร์ด้วยระบบ Pipeline</li>
            <li><b>Standardization:</b> ปรับสเกลข้อมูลให้เท่ากันด้วย <b>StandardScaler</b> เพื่อความเสถียร</li>
            <li><b>Ensemble Voting:</b> ส่งข้อมูลไปยัง 3 โมเดลเพื่อสรุปผลด้วยวิธี Soft Voting</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown("#### 📖 ปัจจัยหลักที่มีผลต่อการทำนายสูงสุด")
f_col1, f_col2, f_col3 = st.columns(3)
with f_col1:
    st.markdown('<p class="factor-title">pH Level</p><p class="factor-desc">ระดับความเป็นกรด-ด่าง</p>', unsafe_allow_html=True)
with f_col2:
    st.markdown('<p class="factor-title">Sulfate</p><p class="factor-desc">ปริมาณแร่ธาตุซัลเฟต</p>', unsafe_allow_html=True)
with f_col3:
    st.markdown('<p class="factor-title">Solids (TDS)</p><p class="factor-desc">ปริมาณสารละลายรวม</p>', unsafe_allow_html=True)

st.divider()
st.info("🎯 **เป้าหมาย:** เครื่องมือคัดกรองความปลอดภัยของน้ำดื่มเบื้องต้นด้วยเทคโนโลยีปัญญาประดิษฐ์")