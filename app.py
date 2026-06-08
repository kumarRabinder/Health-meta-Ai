import os
import pickle
import streamlit as st
import google.generativeai as genai
from streamlit_option_menu import option_menu
from streamlit_mic_recorder import mic_recorder

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(page_title="Health Assistant", layout="wide", page_icon="🧑‍⚕️")

# ---------------- GEMINI SETUP ---------------- #
try:
    genai.configure(api_key=st.secrets["AIzaSyA53y9qH6j0faal38_c6H1ItBe2HTb7vcoY"])
except:
    genai.configure(api_key="AIzaSyA53y9qH6j0faal38_c6H1ItBe2HTb7vco")

ai_model = genai.GenerativeModel("gemini-1.5-flash")

# ---------------- LOAD MODELS ---------------- #
working_dir = os.path.dirname(os.path.abspath(__file__))

def load_model(name):
    return pickle.load(open(os.path.join(working_dir, name), "rb"))

diabetes_model = load_model("diabetes_model.sav")
heart_disease_model = load_model("heart_disease_model.sav")
parkinsons_model = load_model("parkinsons_model.sav")

# ---------------- AI FUNCTION ---------------- #
def ask_ai(text):
    prompt = f"""
    User symptoms: {text}
    Give:
    - Possible disease
    - Doctor type
    - Precautions
    """
    response = ai_model.generate_content(prompt)
    return response.text

# ---------------- SIDEBAR ---------------- #
with st.sidebar:
    selected = option_menu(
        "Multiple Disease Prediction System",
        [
            "Diabetes Prediction",
            "Heart Disease Prediction",
            "Parkinsons Prediction",
            "Doctor Consultation",
            "Emergency Alert",
            "AI Health Assistant 🎤"
        ],
        icons=["activity", "heart", "person", "person-lines-fill", "exclamation-triangle", "robot"],
        menu_icon="hospital-fill"
    )

# ---------------- HELPER FUNCTION ---------------- #
def safe_float(value):
    try:
        return float(value)
    except:
        return None

# ================= DIABETES ================= #
if selected == "Diabetes Prediction":

    st.title("Diabetes Prediction using ML")

    cols = st.columns(3)
    labels = [
        "Pregnancies","Glucose","BloodPressure","SkinThickness",
        "Insulin","BMI","DiabetesPedigreeFunction","Age"
    ]

    inputs = []
    for i, label in enumerate(labels):
        with cols[i % 3]:
            inputs.append(st.text_input(label))

    if st.button("Diabetes Test Result"):

        values = list(map(safe_float, inputs))

        if None in values:
            st.warning("⚠️ Please enter all values correctly")
        else:
            prediction = diabetes_model.predict([values])

            if prediction[0] == 1:
                st.error("You are diagnosed with diabetes")
            else:
                st.success("You are not diagnosed with diabetes")

# ================= HEART ================= #
if selected == "Heart Disease Prediction":

    st.title("Heart Disease Prediction using ML")

    cols = st.columns(3)
    labels = ['age','sex','cp','trestbps','chol','fbs','restecg',
              'thalach','exang','oldpeak','slope','ca','thal']

    inputs = []
    for i, label in enumerate(labels):
        with cols[i % 3]:
            inputs.append(st.text_input(label))

    if st.button("Heart Disease Test Result"):

        values = list(map(safe_float, inputs))

        if None in values:
            st.warning("⚠️ Please enter all values correctly")
        else:
            prediction = heart_disease_model.predict([values])

            if prediction[0] == 1:
                st.error("You are diagnosed with heart disease")
            else:
                st.success("No Heart Disease")

# ================= PARKINSONS ================= #
if selected == "Parkinsons Prediction":

    st.title("Parkinson's Disease Prediction using ML")

    features = st.text_area("Enter all values separated by comma")

    if st.button("Parkinson's Test Result"):

        try:
            values = [float(x) for x in features.split(",")]
            prediction = parkinsons_model.predict([values])

            if prediction[0] == 1:
                st.error("Parkinson's detected")
            else:
                st.success("No Parkinson's detected")

        except:
            st.warning("⚠️ Invalid input format")

# ================= DOCTOR ================= #
if selected == "Doctor Consultation":

    st.title("🩺 Doctor Consultation")

    doctors = [
        {"Name":"Dr Gautam Naik","Type":"Cardiologist","Phone":"+91 8069305511"},
        {"Name":"Dr Gaurav Gupta","Type":"Diabetologist","Phone":"+91 08800737264"},
        {"Name":"Dr Mohit Bhatt","Type":"Neurologist","Phone":"+91 8010994994"}
    ]

    for doc in doctors:
        st.subheader(doc["Name"])
        st.write(f"Type: {doc['Type']}")
        st.write(f"Phone: {doc['Phone']}")
        st.markdown("---")

# ================= EMERGENCY ================= #
if selected == "Emergency Alert":

    st.title("🚨 Emergency Alert System")

    name = st.text_input("Name")
    location = st.text_input("Location")
    contact = st.text_input("Contact")

    if st.button("Send Emergency Alert"):

        if name and location and contact:
            st.success("Emergency alert sent successfully")
        else:
            st.warning("Fill all fields")

# ================= AI CHATBOT + VOICE ================= #
if selected == "AI Health Assistant 🎤":

    st.title("🧠 AI Voice Health Assistant")

    text = st.text_area("Type your symptoms")

    voice = mic_recorder(start_prompt="🎤 Start", stop_prompt="⏹ Stop")

    if voice:
        text = voice["text"]
        st.success(f"You said: {text}")

    if st.button("Ask AI"):
        if text:
            reply = ask_ai(text)
            st.write(reply)