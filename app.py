import streamlit as st
st.set_page_config(page_title="FertilizerWise AI", page_icon="🌱", layout="wide")

def home():
    st.image("assets/agriculture_banner.png")
    st.title("FertilizerWise AI")
    st.write("An intelligent fertilizer recommendation system for farmers.")
    st.subheader("The problem")
    st.write("Choosing fertilizer by habit can waste money, harm soil and pollute water.")
    st.subheader("What this app does")
    st.markdown("- Suggests a fertilizer type from your soil test and crop\n- Explains the nutrient levels\n- Keeps a history and shares farming tips\n\n**Goals:** informed decisions, less waste, sustainable farming.")
    if st.button("Open Farmer Dashboard", type="primary"):
        st.switch_page("pages/farmer_dashboard.py")

st.logo("assets/logo.png")
P = st.Page
st.navigation([P(home, title="Home", icon="🏠"),
    P("pages/farmer_dashboard.py", title="Farmer Dashboard", icon="🧑‍🌾"),
    P("pages/recommend.py", title="Soil, Crop and Recommendation", icon="🌾"),
    P("pages/soil_analysis.py", title="Soil Analysis", icon="🧪"),
    P("pages/fertilizer_information.py", title="Fertilizer Information", icon="🧴"),
    P("pages/recommendation_history.py", title="Recommendation History", icon="📜"),
    P("pages/farming_tips.py", title="Farming Tips", icon="💡"),
    P("pages/about.py", title="About Project", icon="ℹ️")]).run()
