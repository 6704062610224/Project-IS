import streamlit as st
import pandas as pd
import numpy as np
import os
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="Water Quality AI", layout="wide", page_icon="◎")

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

    /* Status badges */
    .status-row { display: flex; gap: 12px; margin-bottom: 40px; }
    .badge {
        display: inline-flex; align-items: center; gap: 8px;
        padding: 8px 18px; border-radius: 6px;
        font-size: 12px; font-weight: 500; letter-spacing: 1px;
    }
    .badge-safe { background: #0a1f0f; border: 1px solid #1a4a25; color: #4a9a5f; }
    .badge-unsafe { background: #1f0a0a; border: 1px solid #4a1a1a; color: #9a4a4a; }

    /* Input section */
    .input-card { background: #0d1117; border: 1px solid #1e2533; border-radius: 12px; padding: 32px; margin-bottom: 24px; }
    .input-group-label { font-size: 10px; font-weight: 500; letter-spacing: 3px; text-transform: uppercase; color: #3d5570; margin-bottom: 20px; }

    /* Streamlit input overrides */
    .stNumberInput label { font-size: 12px !important; color: #7a8799 !important; font-weight: 400 !important; }
    .stNumberInput input { background: #0a0f16 !important; border: 1px solid #1a2535 !important; color: #c8cdd8 !important; border-radius: 6px !important; font-size: 14px !important; }
    .stNumberInput input:focus { border-color: #4a7fa5 !important; box-shadow: none !important; }

    /* Submit button */
    div[data-testid="stFormSubmitButton"] > button {
        background: #0d1824 !important; border: 1px solid #4a7fa5 !important;
        color: #4a7fa5 !important; border-radius: 8px !important;
        font-size: 12px !important; font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 2px !important; text-transform: uppercase !important;
        padding: 12px 32px !important; transition: all 0.2s ease !important;
        width: 100% !important; margin-top: 8px !important;
    }
    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #1a3550 !important; color: #8abcd0 !important;
    }

    /* Back button */
    .stButton > button {
        background: transparent !important; border: 1px solid #1e2533 !important;
        color: #3d4a63 !important; border-radius: 8px !important;
        font-size: 12px !important; font-family: 'DM Sans', sans-serif !important;
        letter-spacing: 0.5px !important; padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover { border-color: #4a7fa5 !important; color: #4a7fa5 !important; }

    /* Result cards */
    .result-safe {
        background: #0a1f0f; border: 1px solid #1a4a25;
        border-radius: 12px; padding: 32px; text-align: center;
    }
    .result-unsafe {
        background: #1f0a0a; border: 1px solid #4a1a1a;
        border-radius: 12px; padding: 32px; text-align: center;
    }
    .result-verdict {
        font-family: 'DM Serif Display', serif;
        font-size: 36px; font-weight: 400; margin: 8px 0 4px 0;
    }
    .result-verdict-safe { color: #4a9a5f; }
    .result-verdict-unsafe { color: #9a4a4a; }
    .result-sub { font-size: 12px; letter-spacing: 2px; text-transform: uppercase; }
    .result-sub-safe { color: #2a5a35; }
    .result-sub-unsafe { color: #5a2a2a; }

    .insights-card { background: #0d1117; border: 1px solid #1e2533; border-radius: 12px; padding: 28px 32px; }
    .insight-row { display: flex; gap: 12px; padding: 10px 0; border-bottom: 1px solid #131a24; font-size: 14px; align-items: center; }
    .insight-row:last-child { border-bottom: none; }
    .insight-dot { width: 6px; height: 6px; border-radius: 50%; background: #4a7fa5; flex-shrink: 0; margin-top: 2px; }
    .insight-dot-warn { background: #9a7a10; }
    .insight-text { color: #8a94aa; font-weight: 300; line-height: 1.6; }
    .insight-text b { color: #a0aec0; font-weight: 500; }

    /* Expander override */
    .streamlit-expanderHeader { font-size: 13px !important; color: #4a5568 !important; }
    </style>
""", unsafe_allow_html=True)

# --- Backend ---
@st.cache_resource
def load_and_train_water_model():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    csv_path = os.path.join(base_dir, 'Machine Learning', 'water_potability.csv')
    if not os.path.exists(csv_path):
        return None, None, None
    df = pd.read_csv(csv_path)
    for col in ['ph', 'Sulfate', 'Trihalomethanes']:
        df[col] = df[col].fillna(df.groupby('Potability')[col].transform('mean'))
    feature_cols = ['ph', 'Hardness', 'Solids', 'Chloramines', 'Sulfate',
                    'Conductivity', 'Organic_carbon', 'Trihalomethanes', 'Turbidity']
    X = df[feature_cols]
    y = df['Potability']
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    clf1 = RandomForestClassifier(n_estimators=100, random_state=42)
    clf2 = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
    clf3 = SVC(probability=True, random_state=42)
    model = VotingClassifier(estimators=[('rf', clf1), ('xgb', clf2), ('svc', clf3)], voting='soft')
    model.fit(X_scaled, y)
    return model, scaler, feature_cols

model, scaler, feature_names = load_and_train_water_model()

# --- Back nav ---
if st.button("← กลับหน้าหลัก"):
    st.switch_page("Home.py")
st.write("")

# --- Hero ---
st.markdown("""
<div class="page-hero">
    <div class="page-label">Prediction System · Project 01</div>
    <h1 class="page-title">Water Quality<br><em>Classification</em></h1>
    <p class="page-subtitle">
        วิเคราะห์ความปลอดภัยของน้ำดื่มผ่านคุณสมบัติทางเคมี 9 ปัจจัย<br>ด้วยเทคนิค Ensemble Learning — Voting Classifier
    </p>
</div>
""", unsafe_allow_html=True)

if model is not None:
    # Status badges
    st.markdown('<div class="section-label">Output Classes</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="status-row">
        <span class="badge badge-safe">◉ &nbsp;SAFE — ดื่มได้</span>
        <span class="badge badge-unsafe">◉ &nbsp;UNSAFE — อันตราย</span>
    </div>
    """, unsafe_allow_html=True)

    # Input form
    st.markdown('<div class="section-label">Input Parameters</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">ข้อมูลคุณสมบัติของน้ำ</div>', unsafe_allow_html=True)

    with st.form("water_input_form"):
        st.markdown('<div class="input-card">', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            ph = st.number_input("pH Level", 0.0, 14.0, 7.0, help="ความเป็นกรด-ด่าง (6.5–8.5 คือเกณฑ์ปกติ)")
            hardness = st.number_input("Hardness (mg/L)", 0.0, 500.0, 150.0, help="ความกระด้างจากแร่ธาตุ")
            solids = st.number_input("Solids / TDS (ppm)", 0.0, 70000.0, 20000.0, help="ปริมาณสารละลายทั้งหมด")
        with col2:
            chloramines = st.number_input("Chloramines (ppm)", 0.0, 15.0, 7.0, help="ปริมาณคลอรีนฆ่าเชื้อโรค")
            sulfate = st.number_input("Sulfate (mg/L)", 0.0, 500.0, 300.0, help="สารประกอบซัลเฟตในน้ำ")
            conductivity = st.number_input("Conductivity (μS/cm)", 0.0, 1000.0, 400.0, help="ความสามารถในการนำไฟฟ้า")
        with col3:
            organic_carbon = st.number_input("Organic Carbon (ppm)", 0.0, 35.0, 15.0, help="ระดับคาร์บอนอินทรีย์ทั้งหมด")
            trihalomethanes = st.number_input("Trihalomethanes (μg/L)", 0.0, 130.0, 70.0, help="ผลพลอยได้จากการฆ่าเชื้อ")
            turbidity = st.number_input("Turbidity (NTU)", 0.0, 10.0, 4.0, help="ความขุ่นของน้ำ (ไม่ควรเกิน 5.0)")

        st.markdown('</div>', unsafe_allow_html=True)
        submit = st.form_submit_button("วิเคราะห์คุณภาพน้ำ")

    # --- Result ---
    if submit:
        input_data = pd.DataFrame([[
            ph, hardness, solids, chloramines, sulfate,
            conductivity, organic_carbon, trihalomethanes, turbidity
        ]], columns=feature_names)
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)

        st.write("")
        st.markdown('<div class="section-label">Analysis Result</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">ผลการวินิจฉัย</div>', unsafe_allow_html=True)

        res_col, insight_col = st.columns([1, 1.6], gap="large")

        with res_col:
            if prediction[0] == 1:
                st.markdown("""
                <div class="result-safe">
                    <div style="font-size: 32px; margin-bottom: 8px;">◎</div>
                    <div class="result-verdict result-verdict-safe">ปลอดภัย</div>
                    <div class="result-sub result-sub-safe">SAFE TO DRINK</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="result-unsafe">
                    <div style="font-size: 32px; margin-bottom: 8px;">◈</div>
                    <div class="result-verdict result-verdict-unsafe">ไม่ปลอดภัย</div>
                    <div class="result-sub result-sub-unsafe">UNSAFE TO DRINK</div>
                </div>
                """, unsafe_allow_html=True)

        with insight_col:
            reasons = []
            if ph < 6.5 or ph > 8.5:
                reasons.append(("<b>pH</b> — ไม่อยู่ในเกณฑ์มาตรฐาน (6.5–8.5)", True))
            if turbidity > 5.0:
                reasons.append(("<b>Turbidity</b> — สูงเกินมาตรฐานความใสของน้ำ", True))
            if solids > 30000:
                reasons.append(("<b>TDS</b> — ปริมาณสารละลายสูงเกินเกณฑ์ปกติ", True))

            st.markdown('<div class="insights-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-label" style="margin-bottom: 16px;">Insights</div>', unsafe_allow_html=True)

            if not reasons:
                st.markdown("""
                <div class="insight-row">
                    <div class="insight-dot"></div>
                    <div class="insight-text">ไม่พบค่าเคมีที่ผิดปกติในระดับวิกฤต</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                for text, is_warn in reasons:
                    dot_class = "insight-dot insight-dot-warn" if is_warn else "insight-dot"
                    st.markdown(f"""
                    <div class="insight-row">
                        <div class="{dot_class}"></div>
                        <div class="insight-text">{text}</div>
                    </div>
                    """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

    # --- Reference expander ---
    st.write("")
    with st.expander("คู่มือ — ค่าเหล่านี้คืออะไร?"):
        st.markdown("""
        <div style="font-size: 14px; color: #7a8799; line-height: 2;">
        <b style="color: #a0aec0;">pH</b> — บ่งบอกความเป็นกรด-ด่าง เกณฑ์ปกติ 6.5–8.5<br>
        <b style="color: #a0aec0;">Hardness</b> — ความกระด้างจากแคลเซียมและแมกนีเซียม<br>
        <b style="color: #a0aec0;">Solids (TDS)</b> — ปริมาณสารละลายที่มองไม่เห็นในน้ำ<br>
        <b style="color: #a0aec0;">Turbidity</b> — ความขุ่นจากตะกอนหรือสิ่งปนเปื้อน ไม่ควรเกิน 5.0 NTU<br>
        <b style="color: #a0aec0;">Trihalomethanes</b> — สารที่อาจเกิดจากการใช้คลอรีนสูงเกินไป
        </div>
        """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div style="background: #1f0a0a; border: 1px solid #4a1a1a; border-radius: 12px; padding: 32px; text-align: center;">
        <div style="font-size: 24px; margin-bottom: 12px;">◈</div>
        <div style="color: #9a4a4a; font-size: 14px;">ไม่พบไฟล์ <code>water_potability.csv</code> ในโฟลเดอร์ Machine Learning/</div>
    </div>
    """, unsafe_allow_html=True)