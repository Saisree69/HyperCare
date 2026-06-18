import streamlit as st
import numpy as np
import joblib
import pandas as pd
import plotly.graph_objects as go

# ---------------- CONFIG ----------------
st.set_page_config(page_title="HyperCare ", layout="wide")

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOAD MODEL ----------------
import sklearn
model = joblib.load("model/bp_model.pkl")

# ---------------- LOGIN ----------------
def login():
    st.title("🔐 HyperCare ")
    st.subheader(" Blood Pressure Intelligence")

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user and pwd:
            st.session_state.logged_in = True
            st.success("Login Successful")
        else:
            st.error("Enter valid credentials")

# ---------------- SIDEBAR ----------------
def sidebar():
    return st.sidebar.radio("Navigation", [
        "🏠 Home",
        "🩺 Predict Risk",
        "📊 Dashboard",
        "💡 Health Insights",
        "📚 Articles",
        "🎥 Videos"
    ])

# ---------------- HOME ----------------
def home():
    st.title("❤️ HyperCare ")

    st.image(
        "https://images.unsplash.com/photo-1576091160550-2173dba999ef",
        use_container_width=True
    )

    st.markdown("""
    ## 🧠 Intelligent Blood Pressure Monitoring System
    
    Blood pressure is one of the most critical indicators of your heart health.  
    High blood pressure (Hypertension) often shows **no early symptoms**, but can lead to:
    
    - ❤️ Heart Disease  
    - 🧠 Stroke  
    - 🩺 Kidney Failure  
    - ⚠️ Long-term health complications  
                
    
    
    ### 🚀 What HyperCare  Does:
    - Predicts your BP risk using AI
    - Analyzes multiple health factors
    - Provides personalized recommendations
    - Helps prevent future complications
    
    👉 **Early detection saves lives**
    """)

# ---------------- PREDICTION ----------------
def predict():
    st.title("🩺 Blood Pressure Risk Prediction")

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("Age", 18, 100)
        gender = st.selectbox("Gender", ["Male", "Female"])
        height = st.number_input("Height (cm)", 140, 200)

    with col2:
        weight = st.number_input("Weight (kg)", 40, 150)
        sys = st.number_input("Systolic BP", 80, 200, 120)
        dia = st.number_input("Diastolic BP", 50, 130, 80)

    with col3:
        chol = st.selectbox("Cholesterol", [1,2,3])
        gluc = st.selectbox("Glucose", [1,2,3])
        smoke = st.selectbox("Smoking", ["No","Yes"])
        alcohol = st.selectbox("Alcohol", ["No","Yes"])
        active = st.selectbox("Activity", ["Low","High"])

    # encoding
    gender = 1 if gender=="Male" else 0
    smoke = 1 if smoke=="Yes" else 0
    alcohol = 1 if alcohol=="Yes" else 0
    active = 1 if active=="High" else 0

    bmi = weight / ((height/100)**2)

    st.info(f"📏 BMI: {bmi:.2f}")

    if st.button("Predict Risk"):
        data = np.array([[age, gender, height, weight, sys, dia,
                          chol, gluc, smoke, alcohol, active, bmi]])

        pred = model.predict(data)[0]

        if pred == 0:
            risk = "Normal"
            color = "green"
        elif pred == 1:
            risk = "Pre-Hypertension"
            color = "orange"
        else:
            risk = "Hypertension"
            color = "red"

        st.subheader(f"🧠 Risk Level: {risk}")

        # SMALL GAUGE
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=pred,
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={
                'axis': {'range': [0, 2]},
                'bar': {'color': color},
                'steps': [
                    {'range': [0, 1], 'color': "lightgreen"},
                    {'range': [1, 2], 'color': "salmon"}
                ]
            }
        ))
        st.plotly_chart(fig, use_container_width=True)

        # ---------------- SUMMARY ----------------
        st.markdown("## 📋 Detailed Summary")

        if risk == "Normal":
            st.success("Your BP is within safe range. Maintain your routine.")
        elif risk == "Pre-Hypertension":
            st.warning("You are at moderate risk. Immediate lifestyle changes recommended.")
        else:
            st.error("High risk detected. Seek medical attention.")

        # ---------------- PERSONALIZED ANALYSIS ----------------
        st.markdown("## 🔍 Personalized Insights")

        if bmi > 25:
            st.write("⚠️ High BMI increases BP risk.")
        if smoke:
            st.write("🚭 Smoking significantly raises BP.")
        if alcohol:
            st.write("🍷 Alcohol contributes to hypertension.")
        if not active:
            st.write("🏃 Low activity detected.")

        # ---------------- RECOMMENDATIONS ----------------
        st.markdown("## 💡 Daily Life Recommendations")

        tips = [
            "🥗 Reduce salt intake",
            "🚶 Walk 30 minutes daily",
            "🧘 Practice meditation",
            "💧 Drink enough water",
            "😴 Maintain 7–8 hrs sleep",
            "🍎 Eat fruits & vegetables",
            "🚫 Avoid junk food",
            "📉 Manage stress",
            "🏋️ Exercise regularly",
            "🩺 Monitor BP weekly"
        ]

        for t in tips:
            st.write(t)

# ---------------- DASHBOARD ----------------
def dashboard():
    st.title("📊 Health Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Health Score", "78%")
    col2.metric("Risk Level", "Moderate")
    col3.metric("BMI", "24.5")

    st.subheader("📈 Risk Factors Overview")

    df = pd.DataFrame({
        "Factor": ["BMI","BP","Lifestyle","Cholesterol"],
        "Impact": [30, 40, 20, 10]
    })

    st.bar_chart(df.set_index("Factor"))

    st.subheader("📉 Trend Simulation")
    st.line_chart(pd.DataFrame(np.random.randn(20, 3), columns=["BP","Stress","Activity"]))

# ---------------- INSIGHTS ----------------
def insights():
    st.title("💡 Complete Health Insights")

    # ---------------- BLOOD PRESSURE ----------------
    st.header("🩺 Blood Pressure (BP) Levels")

    st.image([
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRB-gPh0yoDPKujGg9L0-G5uFNHJkmdtHHIfw&s",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQy7Okk2HgYFiZepKXRckRJAltuz8CN_IElAw&s"
    
    ], use_container_width=True)

    st.markdown("""
    **Normal BP:**  < 120 / 80 mmHg  
    **Pre-Hypertension:** 120–139 / 80–89 mmHg  
    **Hypertension:** ≥ 140 / 90 mmHg  
    **Low BP:** < 90 / 60 mmHg  

    ⚠️ High BP can lead to heart attack, stroke, kidney failure.  
    ⚠️ Low BP can cause dizziness and fainting.
    """)

    # ---------------- DIABETES ----------------
    st.header("🩸 Blood Sugar (Diabetes Levels)")

    st.image([
        "data:image/jpeg;base64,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"
    ], use_container_width=True)

    st.markdown("""
    **Normal:** 70–99 mg/dL (fasting)  
    **Prediabetes:** 100–125 mg/dL  
    **Diabetes:** ≥ 126 mg/dL  

    ⚠️ High sugar damages organs over time.  
    ⚠️ Low sugar causes weakness, confusion.
    """)

    # ---------------- SPO2 ----------------
    st.header("🫁 Oxygen Saturation (SpO₂)")

    st.image([
        
        "data:image/jpeg;base64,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"
    ], use_container_width=True)

    st.markdown("""
    **Normal:** 95% – 100%  
    **Low:** < 90%  

    ⚠️ Low SpO₂ indicates breathing or lung issues.
    """)

    # ---------------- PI% ----------------
    st.header("📊 Perfusion Index (PI %)")

    st.image([
        
        "data:image/jpeg;base64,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"
    ], use_container_width=True)

    st.markdown("""
    **Normal PI%:** 0.5% – 20%  

    - Low PI% → Poor blood flow  
    - High PI% → Strong pulse strength  

    Used in pulse oximeters to measure blood circulation strength.
    """)

    # ---------------- HEART RATE ----------------
    st.header("❤️ Heart Rate (Pulse)")

    st.image([
        
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSGxPeY8GZL0ixJ72_kWGBFaSPmjsok4II4wg&s"
    ], use_container_width=True)

    st.markdown("""
    **Normal:** 60 – 100 beats per minute  
    **Low (Bradycardia):** < 60 bpm  
    **High (Tachycardia):** > 100 bpm  

    ⚠️ Irregular pulse may indicate heart problems.
    """)

    # ---------------- OVERALL HEALTH SUMMARY ----------------
    st.header("🌍 Overall Healthy Ranges Summary")

    st.markdown("""
    | Parameter | Normal Range |
    |----------|-------------|
    | Blood Pressure | < 120/80 mmHg |
    | Blood Sugar | 70–99 mg/dL |
    | SpO₂ | 95–100% |
    | PI% | 0.5–20% |
    | Pulse Rate | 60–100 bpm |
    | BMI | 18.5–24.9 |

    👉 Maintaining these values ensures a **healthy lifestyle and reduced risk of chronic diseases**.
    """)
# ---------------- ARTICLES ----------------

def articles():
    st.title("📚 Curated Health Articles")

    st.markdown("### 🔗 Click any article to read in detail")

    articles = {
        "Understanding Hypertension (WHO)": "https://www.who.int/news-room/fact-sheets/detail/hypertension",
        "High Blood Pressure Guide": "https://www.cdc.gov/bloodpressure/index.htm",
        "Healthy Diet for BP Control": "https://www.healthline.com/nutrition/foods-high-blood-pressure",
        "DASH Diet Explained": "https://www.nhlbi.nih.gov/education/dash-eating-plan",
        "How Exercise Reduces BP": "https://www.heart.org/en/healthy-living/fitness",
        "Smoking and Heart Health": "https://www.cdc.gov/tobacco",
        "Stress Management Tips": "https://www.apa.org/topics/stress",
        "Importance of Sleep": "https://www.sleepfoundation.org",
        "Cholesterol Management": "https://www.heart.org/en/health-topics/cholesterol",
        "Kidney Disease & BP": "https://www.kidney.org",
        "Benefits of Daily Walking": "https://www.medicalnewstoday.com/articles/325880",
        "Yoga for Heart Health": "https://www.artofliving.org",
        "Hydration & Health": "https://www.hsph.harvard.edu",
        "Mental Health & BP": "https://www.nimh.nih.gov",
        "Preventing Heart Disease": "https://www.mayoclinic.org"
    }

    for title, link in articles.items():
        st.markdown(f"🔗 [{title}]({link})")

# ---------------- VIDEOS ----------------

def videos():
    st.title("🎥 Health Awareness Videos")
    st.markdown("### 📺 Learn & Follow Healthy Lifestyle")

    video_links = [
        # Blood Pressure & Heart Health
        "https://youtu.be/nR_apxY-LcE?si=ER4ipN863Gx5lCTO",
        "https://youtu.be/XbLmIoyDJuE?si=RVNPnWopRn47JrRX",
        "https://youtu.be/pr29CWlkg8Y?si=TmZaI1VvXWLxd8oG",
        "https://youtu.be/4VSUrwbd0Jw?si=DzyI4VaYMmEaYc3l",
        "https://youtu.be/vcMLmGreZ-s?si=FS5kBjmTMZVlv93A",
        "https://youtu.be/kMc0A_S7S6M?si=OWMrgXRYveH-1Akm",
        "https://youtu.be/dUvYP4ya-_0?si=fmRtyRVt1SJxsKZi",
        "https://youtu.be/qmQzEbkiHuE?si=rysNVJHzwj_D4cs2",
        "https://youtu.be/3ojB9kC6354?si=upArJSJYFc-WUHC_",
        "https://youtu.be/dMGllNClf20?si=15tXDFhfRPrcE842",
        "https://youtu.be/yA1_8fzYhXE?si=jsLybpyZr8YzGEBw",
        "https://youtu.be/pfFB6BKqdzY?si=u8IXovEAoWhfonX8",
        "https://youtu.be/kUVVgiDR1FE?si=W-W-x7PAioLPyrMu",
        "https://youtu.be/6S5gCN-I118?si=UpwU_EX8nLmRJguL",
        "https://youtu.be/NujMov9aaXQ?si=sJClcbE-rWZ7dJ9c",
        "https://youtu.be/iQn1jc2TGZw?si=CzrBGFHrkQ7L0s3i",
        "https://youtu.be/dOCC2yhA-Ec?si=e2GoM8-PjMsV6JhQ",
        "https://youtu.be/5JtV8B_z7uo?si=w5Moxe4jA_pMCZtE"
    ]

    for v in video_links:
        st.video(v)

# ---------------- MAIN ----------------
if not st.session_state.logged_in:
    login()
else:
    menu = sidebar()

    if menu == "🏠 Home":
        home()
    elif menu == "🩺 Predict Risk":
        predict()
    elif menu == "📊 Dashboard":
        dashboard()
    elif menu == "💡 Health Insights":
        insights()
    elif menu == "📚 Articles":
        articles()
    elif menu == "🎥 Videos":
        videos()
        