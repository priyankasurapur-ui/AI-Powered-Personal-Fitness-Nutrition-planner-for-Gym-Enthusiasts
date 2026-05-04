import streamlit as st
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_lottie import st_lottie
import requests

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("calorie_model.pkl", "rb"))

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Fitness Tracker", layout="wide")

# ---------------- LOAD LOTTIE ----------------
def load_lottie(url):
    return requests.get(url).json()

fitness_anim = load_lottie("https://assets2.lottiefiles.com/packages/lf20_tutvdkg0.json")

# ---------------- CSS ----------------
st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #fdfbfb, #ebedee);
}

/* TITLE */
.title {
    text-align:center;
    font-size:45px;
    font-weight:800;
    background: linear-gradient(to right, #ff4d6d, #6a00f4);
    -webkit-background-clip: text;
    color: transparent;
    animation: fadeInDown 1s ease-in-out;
}

/* CARD */
.card {
    background: rgba(255,255,255,0.7);
    padding:25px;
    border-radius:20px;
    backdrop-filter: blur(12px);
    box-shadow:0 8px 30px rgba(0,0,0,0.1);
    margin-bottom:20px;
    animation: fadeInUp 0.8s ease;
}

/* CARD HOVER */
.card:hover {
    transform: translateY(-8px);
    transition: 0.4s;
}

/* BUTTON */
.stButton>button {
    background: linear-gradient(45deg,#ff4d6d,#6a00f4);
    color:white;
    border:none;
    border-radius:12px;
    padding:10px 20px;
    font-weight:600;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    transform: scale(1.08);
    box-shadow:0 0 15px rgba(255,77,109,0.5);
}

/* ANIMATIONS */
@keyframes fadeInDown {
    from {opacity:0; transform: translateY(-30px);}
    to {opacity:1; transform: translateY(0);}
}

@keyframes fadeInUp {
    from {opacity:0; transform: translateY(30px);}
    to {opacity:1; transform: translateY(0);}
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="title">💎 AI FITNESS TRACKER</div>', unsafe_allow_html=True)
st.write("### 🚀 Smart Fitness • AI Powered")

# ---------------- MENU ----------------
menu = st.sidebar.radio("📌 Menu", 
["Home","AI Analysis","Diet","Workout","Progress","Feedback","About"])

# ---------------- HOME ----------------
if menu == "Home":
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("## 💪 Welcome to AI Fitness System")
        st.write("""
        ✔ AI Calories Prediction  
        ✔ Personalized Diet Plans  
        ✔ Workout Suggestions  
        ✔ Health Tracking  
        """)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st_lottie(fitness_anim, height=300)

# ---------------- AI ANALYSIS ----------------
elif menu == "AI Analysis":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 🧠 AI Fitness Analyzer")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 10, 80, 25)
        height = st.number_input("Height (cm)", 140, 200, 170)

    with col2:
        weight = st.number_input("Weight (kg)", 40, 120, 70)
        duration = st.slider("Workout Duration (min)", 10, 120, 30)

    goal = st.selectbox("Goal", ["Weight Loss","Muscle Gain","Maintain"])
    diet_type = st.selectbox("Diet Type", ["Veg","Non-Veg"])

    if st.button("🚀 Analyze"):
        st.balloons()

        data = np.array([[age, height, weight, duration]])
        calories = int(model.predict(data)[0])

        st.success(f"🔥 Calories Burned: {calories} kcal")

        # BMI
        bmi = weight / ((height/100)**2)
        st.info(f"📊 BMI: {round(bmi,2)}")

        # Workout
        st.markdown("### 🏋️ Workout Plan")
        if goal == "Weight Loss":
            st.write("Running • HIIT • Cycling")
        elif goal == "Muscle Gain":
            st.write("Weight Training • Deadlift")
        else:
            st.write("Yoga • Walking")

        # Diet
        st.markdown("### 🥗 Diet Plan")
        if goal == "Weight Loss":
            diet = "Oats, fruits, green tea"
        elif goal == "Muscle Gain":
            diet = "Paneer, eggs, chicken"
        else:
            diet = "Balanced diet"

        st.write(f"{diet_type}: {diet}")

        # Graph
        st.markdown("### 📈 Weekly Progress")
        days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
        values = np.random.randint(calories-50, calories+50, 7)

        fig, ax = plt.subplots()
        ax.plot(days, values, marker='o')
        ax.grid()
        st.pyplot(fig)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DIET ----------------
elif menu == "Diet":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 🥗 Diet Plans")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("Weight Loss\n\nOats • Fruits • Green Tea")

    with col2:
        st.success("Muscle Gain\n\nPaneer • Eggs • Protein")

    with col3:
        st.warning("Balanced\n\nRoti • Dal • Sabzi")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- WORKOUT ----------------
elif menu == "Workout":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 🏋️ Workout Plans")

    st.write("💪 Beginner → Pushups • Squats • Plank")
    st.write("🔥 Fat Loss → Running • Burpees • Skipping")
    st.write("🏋️ Muscle → Gym Training")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PROGRESS ----------------
elif menu == "Progress":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 📊 Progress Tracker")

    try:
        df = pd.read_csv("progress.csv")
        st.dataframe(df)
    except:
        st.warning("No data yet!")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FEEDBACK ----------------
elif menu == "Feedback":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 💬 Feedback")

    name = st.text_input("Name")
    msg = st.text_area("Message")

    if st.button("Submit"):
        df = pd.DataFrame([[name, msg]], columns=["Name","Feedback"])
        df.to_csv("feedback.csv", mode='a', header=False, index=False)
        st.success("✅ Feedback Saved!")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ABOUT ----------------
elif menu == "About":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## 👤 About")

    st.write("""
    **Priyanka Chauhan**

    📞 9914567811  
    📧 priyankasurapur@gmail.com  
    📷 Instagram: priyankachauhan1717  

    AI-powered fitness system with ML integration.
    """)

    st.markdown('</div>', unsafe_allow_html=True)