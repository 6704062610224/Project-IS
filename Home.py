import streamlit as st

# --- 1. Page Config ---
st.set_page_config(page_title="IS Project", layout="wide", page_icon="◈")

# --- 2. Minimal CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* ซ่อน Streamlit default elements */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 3rem; padding-bottom: 3rem; max-width: 1100px; }

    /* ─── Hero ─── */
    .hero {
        padding: 80px 0 60px 0;
        border-bottom: 1px solid #1e2533;
        margin-bottom: 60px;
    }
    .hero-label {
        font-size: 11px;
        font-weight: 500;
        letter-spacing: 4px;
        text-transform: uppercase;
        color: #4a7fa5;
        margin-bottom: 24px;
    }
    .hero-title {
        font-family: 'DM Serif Display', serif;
        font-size: clamp(40px, 6vw, 72px);
        color: #e8eaf0;
        line-height: 1.1;
        margin: 0 0 20px 0;
        font-weight: 400;
    }
    .hero-title em {
        color: #4a7fa5;
        font-style: italic;
    }
    .hero-subtitle {
        font-size: 16px;
        color: #8a94aa;
        font-weight: 300;
        max-width: 520px;
        line-height: 1.7;
        margin: 0;
    }

    /* ─── Section heading ─── */
    .section-label {
        font-size: 10px;
        font-weight: 500;
        letter-spacing: 4px;
        text-transform: uppercase;
        color: #3d4a63;
        margin-bottom: 8px;
    }
    .section-title {
        font-family: 'DM Serif Display', serif;
        font-size: 28px;
        color: #c8cdd8;
        font-weight: 400;
        margin: 0 0 40px 0;
    }

    /* ─── Project Card ─── */
    .card {
        background: #0d1117;
        border: 1px solid #1e2533;
        border-radius: 12px;
        padding: 36px;
        height: 100%;
        position: relative;
        transition: border-color 0.25s ease;
    }
    .card:hover {
        border-color: #2a4a6b;
    }
    .card-number {
        font-size: 11px;
        font-weight: 500;
        letter-spacing: 3px;
        color: #3a5070;
        margin-bottom: 20px;
    }
    .card-icon {
        font-size: 36px;
        margin-bottom: 20px;
        display: block;
    }
    .card-title {
        font-family: 'DM Serif Display', serif;
        font-size: 22px;
        color: #c8cdd8;
        font-weight: 400;
        margin-bottom: 12px;
    }
    .card-desc {
        font-size: 14px;
        color: #7a8799;
        line-height: 1.75;
        font-weight: 300;
        margin-bottom: 28px;
    }
    .card-tag {
        display: inline-block;
        font-size: 10px;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #4a7fa5;
        border: 1px solid #1e3a52;
        border-radius: 4px;
        padding: 4px 10px;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    /* ─── Tech block ─── */
    .tech-block {
        background: #0d1117;
        border: 1px solid #1e2533;
        border-radius: 12px;
        padding: 32px;
        margin-top: 60px;
    }
    .tech-row {
        display: flex;
        align-items: baseline;
        gap: 16px;
        padding: 12px 0;
        border-bottom: 1px solid #131a24;
    }
    .tech-row:last-child { border-bottom: none; }
    .tech-cat {
        font-size: 10px;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #3d5570;
        min-width: 120px;
    }
    .tech-val {
        font-size: 13px;
        color: #8a94aa;
        font-weight: 300;
    }

    /* ─── Streamlit button override ─── */
    .stButton > button {
        background: transparent !important;
        border: 1px solid #1e2533 !important;
        color: #6b7591 !important;
        border-radius: 8px !important;
        font-size: 12px !important;
        font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 0.5px !important;
        padding: 10px 16px !important;
        transition: all 0.2s ease !important;
        width: 100%;
    }
    .stButton > button:hover {
        border-color: #4a7fa5 !important;
        color: #a0b4c8 !important;
        background: #0d1824 !important;
    }

    /* divider */
    .thin-line {
        border: none;
        border-top: 1px solid #1e2533;
        margin: 48px 0;
    }
    </style>
""", unsafe_allow_html=True)


# --- 3. Hero ---
st.markdown("""
<div class="hero">
    <div class="hero-label">Independent Study · 2026</div>
    <h1 class="hero-title">Machine Learning<br>& <em>Neural Network</em><br>Projects</h1>
    <p class="hero-subtitle">
        ระบบวิเคราะห์ข้อมูลด้วย AI สองโปรเจคหลัก ได้แก่ การเฝ้าระวังคุณภาพน้ำดื่ม และการจำแนกสายพันธุ์สัตว์ด้วย Computer Vision
    </p>
</div>
""", unsafe_allow_html=True)


# --- 4. Projects ---
st.markdown('<div class="section-label">Featured Projects</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">เลือกโปรเจคที่ต้องการ</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="card">
        <div class="card-number">PROJECT 01</div>
        <span class="card-icon">◎</span>
        <div class="card-title">Water Quality AI</div>
        <div class="card-desc">
            จำแนกความปลอดภัยของน้ำดื่ม (Potability) ผ่านการวิเคราะห์ 9 ปัจจัยทางเคมีและฟิสิกส์ด้วย Voting Classifier Ensemble
        </div>
        <span class="card-tag">Random Forest</span>
        <span class="card-tag">XGBoost</span>
        <span class="card-tag">SVM</span>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    if st.button("เข้าสู่ระบบพยากรณ์คุณภาพน้ำ →", key="water_predict"):
        st.switch_page("pages/3_Water_Quality.py")
    if st.button("รายละเอียดทางเทคนิค (Water Model)", key="water_detail"):
        st.switch_page("pages/1_Water_Model_Detail.py")

with col2:
    st.markdown("""
    <div class="card">
        <div class="card-number">PROJECT 02</div>
        <span class="card-icon">◈</span>
        <div class="card-title">Animal Species Classifier</div>
        <div class="card-desc">
            จำแนกสายพันธุ์สัตว์ด้วยภาพถ่ายผ่าน Deep Learning สถาปัตยกรรม MobileNetV2 พร้อม Transfer Learning
        </div>
        <span class="card-tag">CNN</span>
        <span class="card-tag">MobileNetV2</span>
        <span class="card-tag">Transfer Learning</span>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    if st.button("ทดสอบระบบจำแนกสายพันธุ์สัตว์ →", key="animal_predict"):
        st.switch_page("pages/4_Animal_Species.py")
    if st.button("รายละเอียดทางเทคนิค (Animal Species)", key="animal_detail"):
        st.switch_page("pages/2_Animal_Model_Detail.py")


# --- 5. Tech Stack ---
st.markdown("""
<div class="tech-block">
    <div class="section-label" style="margin-bottom: 20px;">Core Technologies</div>
    <div class="tech-row">
        <span class="tech-cat">Web Framework</span>
        <span class="tech-val">Python · Streamlit</span>
    </div>
    <div class="tech-row">
        <span class="tech-cat">Machine Learning</span>
        <span class="tech-val">Random Forest · XGBoost · SVM · Voting Classifier</span>
    </div>
    <div class="tech-row">
        <span class="tech-cat">Deep Learning</span>
        <span class="tech-val">CNN · MobileNetV2 · Transfer Learning</span>
    </div>
</div>
""", unsafe_allow_html=True)