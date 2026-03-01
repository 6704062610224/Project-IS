import streamlit as st
import pandas as pd
import numpy as np
import os
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.preprocessing import StandardScaler

# ตั้งค่าหน้ากระดาษ
st.set_page_config(page_title="Water Quality Expert", layout="wide", page_icon="💧")

# --- 1. ฟังก์ชันโหลดและเทรนโมเดล (Backend) ---
@st.cache_resource
def load_and_train_water_model():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    csv_path = os.path.join(base_dir, 'Machine Learning', 'water_potability.csv')
    
    if not os.path.exists(csv_path):
        return None, None, None

    df = pd.read_csv(csv_path)
    
    # การจัดการค่าว่าง (Data Cleaning) แยกตามกลุ่ม Potability
    for col in ['ph', 'Sulfate', 'Trihalomethanes']:
        df[col] = df[col].fillna(df.groupby('Potability')[col].transform('mean'))
    
    feature_cols = ['ph', 'Hardness', 'Solids', 'Chloramines', 'Sulfate', 
                    'Conductivity', 'Organic_carbon', 'Trihalomethanes', 'Turbidity']
    
    X = df[feature_cols]
    y = df['Potability']
    
    # Scaling ข้อมูล (สำคัญมากสำหรับ SVM)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # สร้าง Ensemble Model (3 ประเภท)
    clf1 = RandomForestClassifier(n_estimators=100, random_state=42)
    clf2 = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
    clf3 = SVC(probability=True, random_state=42)
    
    # รวมโมเดลด้วย Voting Classifier
    model = VotingClassifier(
        estimators=[('rf', clf1), ('xgb', clf2), ('svc', clf3)], 
        voting='soft'
    )
    model.fit(X_scaled, y)
    
    return model, scaler, feature_cols

model, scaler, feature_names = load_and_train_water_model()

# --- 2. ส่วน UI และการรับข้อมูล (Frontend) ---
st.title("💧 Water Quality Classification Expert")
st.markdown("ระบบวิเคราะห์ความปลอดภัยของน้ำดื่มด้วยเทคนิค **Ensemble Learning**")
st.divider()

if model is not None:
    # ส่วนคำอธิบายรายชื่อสัตว์/สิ่งที่จำแนกได้ (Adaptation จากหน้าสัตว์)
    st.write("### 🧪 สถานะที่ระบบสามารถจำแนกได้")
    st.markdown("""
        <span style='background-color: #2e7d32; padding: 5px 15px; border-radius: 20px;'>✅ SAFE (ดื่มได้)</span>
        <span style='background-color: #c62828; padding: 5px 15px; border-radius: 20px; margin-left: 10px;'>🚨 UNSAFE (อันตราย)</span>
    """, unsafe_allow_html=True)
    st.write("")

    with st.form("water_input_form"):
        st.subheader("📋 ข้อมูลคุณสมบัติของน้ำ")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            ph = st.number_input("pH Level", 0.0, 14.0, 7.0, help="ความเป็นกรด-ด่าง (6.5-8.5 คือเกณฑ์ปกติ)")
            hardness = st.number_input("Hardness (mg/L)", 0.0, 500.0, 150.0, help="ความกระด้างของน้ำจากแร่ธาตุ")
            solids = st.number_input("Solids (TDS - ppm)", 0.0, 70000.0, 20000.0, help="ปริมาณสารละลายทั้งหมด")
            
        with col2:
            chloramines = st.number_input("Chloramines (ppm)", 0.0, 15.0, 7.0, help="ปริมาณคลอรีนฆ่าเชื้อโรค")
            sulfate = st.number_input("Sulfate (mg/L)", 0.0, 500.0, 300.0, help="สารประกอบซัลเฟตในน้ำ")
            conductivity = st.number_input("Conductivity (μS/cm)", 0.0, 1000.0, 400.0, help="ความสามารถในการนำไฟฟ้า")

        with col3:
            organic_carbon = st.number_input("Organic Carbon (ppm)", 0.0, 35.0, 15.0, help="ระดับคาร์บอนอินทรีย์ทั้งหมด")
            trihalomethanes = st.number_input("Trihalomethanes (μg/L)", 0.0, 130.0, 70.0, help="ผลพลอยได้จากการฆ่าเชื้อ")
            turbidity = st.number_input("Turbidity (NTU)", 0.0, 10.0, 4.0, help="ความขุ่นของน้ำ (ไม่ควรเกิน 5.0)")

        submit = st.form_submit_button("วิเคราะห์คุณภาพน้ำ")

    # --- 3. ส่วนแสดงผลการทำนาย ---
    if submit:
        # เตรียมข้อมูลสำหรับทำนาย
        input_data = pd.DataFrame([[
            ph, hardness, solids, chloramines, sulfate, 
            conductivity, organic_carbon, trihalomethanes, turbidity
        ]], columns=feature_names)
        
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)
        
        st.subheader("🎯 ผลการวินิจฉัย")
        res_col, advice_col = st.columns([1, 2])
        
        with res_col:
            if prediction[0] == 1:
                st.success("### ✅ ปลอดภัย (Safe)")
            else:
                st.error("### 🚨 ไม่ปลอดภัย (Unsafe)")

        with advice_col:
            st.markdown("#### 🔍 บทวิเคราะห์เบื้องต้น (Insights)")
            reasons = []
            if ph < 6.5 or ph > 8.5: reasons.append("⚠️ **ค่า pH:** ไม่อยู่ในเกณฑ์มาตรฐานน้ำดื่ม")
            if turbidity > 5.0: reasons.append("⚠️ **ความขุ่น:** สูงเกินมาตรฐานความใสของน้ำ")
            if solids > 30000: reasons.append("⚠️ **สารละลาย:** มีปริมาณ TDS สูงเกินเกณฑ์ปกติ")
            
            if not reasons:
                st.write("ตรวจสอบแล้วไม่พบค่าเคมีที่ผิดปกติในระดับวิกฤต")
            else:
                for r in reasons: st.write(r)

    # --- 4. ส่วนความรู้เพิ่มเติม (Manual) ---
    st.divider()
    with st.expander("📖 คู่มือ: ค่าเหล่านี้คืออะไร?"):
        st.write("""
        - **pH:** บ่งบอกความเป็นกรด-ด่าง
        - **Hardness:** ความกระด้างจากแคลเซียมและแมกนีเซียม
        - **Solids (TDS):** ปริมาณสารละลายที่มองไม่เห็นในน้ำ
        - **Turbidity:** ความขุ่นจากตะกอนหรือสิ่งปนเปื้อน
        - **Trihalomethanes:** สารก่อมะเร็งที่อาจเกิดจากการใช้คลอรีนสูงเกินไป
        """)

else:
    st.error("ไม่พบไฟล์ 'water_potability.csv' ในโฟลเดอร์ Machine Learning/")