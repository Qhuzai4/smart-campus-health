import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="Smart Campus Health", layout="centered")

# Load Model
@st.cache_resource
def load_model():
    model = joblib.load('health_model.pkl')
    features = joblib.load('features.pkl')
    return model, features

try:
    model, features = load_model()
except Exception as e:
    st.error(f"Could not load the model files: {type(e).__name__}: {e}")
    st.stop()

st.title("🏥 Smart Campus: Student Health Monitoring")
st.write("Enter your daily lifestyle metrics to predict potential burnout or health risks.")

# Dynamic inputs based on our feature selection
inputs = {}
for feature in features:
    clean_name = feature.replace('_', ' ')
    if 'GPA' in feature:
        inputs[feature] = st.slider(f"{clean_name}", 0.0, 4.0, 3.0, 0.1)
    else:
        inputs[feature] = st.slider(f"{clean_name} (Hours)", 0.0, 24.0, 6.0, 0.5)

if st.button("Analyze Health Risk"):
    input_df = pd.DataFrame([inputs])
    prediction = model.predict(input_df)[0]
    
    st.markdown("---")
    if prediction == 1:
        st.error("⚠️ **High Health/Stress Risk Detected.**")
        st.write("Based on your data, you are showing patterns of high stress. We recommend adjusting your sleep and study hours, and visiting the campus counseling center if needed.")
    else:
        st.success("✅ **Healthy Lifestyle Detected.**")
        st.write("You are maintaining a good balance. Keep up your current routine!")