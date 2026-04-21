import streamlit as st
import numpy as np
import pandas as pd
import pickle
import os
from sklearn.preprocessing import StandardScaler

# 1. إعدادات الصفحة وستايل Bavly الفخم (The Elite Version)
st.set_page_config(page_title="Bavly Elite Intelligence", page_icon="🏛️", layout="wide")

if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

def apply_bavly_theme():
    st.markdown("""
    <style>
    /* تحسين الخلفية العامة */
    .stApp { 
        background: radial-gradient(circle at top right, #1e1e2f, #0f0c29, #000000);
        color: #f0ece8; 
    }
    
    /* ستايل القائمة الجانبية (Glassmorphism) */
    [data-testid="stSidebar"] {
        background: rgba(15, 12, 41, 0.7) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(248, 213, 126, 0.1);
    }

    /* العنوان المتحرك */
    .main-title { 
        font-family: 'Playfair Display', serif;
        font-size: 4rem; 
        font-weight: 900; 
        background: linear-gradient(90deg, #f8d57e, #f4a261, #e76f51, #f8d57e);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 4s linear infinite;
        text-align: center;
        line-height: 1.2;
    }
    @keyframes shine { to { background-position: 200% center; } }

    /* الكروت التفاعلية */
    .stat-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(248, 213, 126, 0.1);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    .stat-card:hover {
        transform: translateY(-10px);
        background: rgba(248, 213, 126, 0.05);
        border-color: #f8d57e;
        box-shadow: 0 15px 30px rgba(0,0,0,0.4);
    }

    /* صندوق التوقع المضيء */
    .prediction-box { 
        background: linear-gradient(135deg, rgba(248,213,126,0.05), rgba(231,111,81,0.05));
        border: 2px solid #f8d57e; 
        border-radius: 30px; 
        padding: 40px; 
        text-align: center; 
        margin-top: 30px;
        box-shadow: 0 0 20px rgba(248, 213, 126, 0.1);
    }

    /* أزرار Bavly المميزة */
    .stButton > button {
        background: linear-gradient(135deg, #f8d57e, #e76f51) !important;
        color: #0f0c29 !important;
        border: none !important;
        border-radius: 50px !important;
        font-weight: 800 !important;
        letter-spacing: 1px;
        text-transform: uppercase;
        width: 100%;
        height: 3.8rem;
        transition: all 0.3s ease !important;
    }
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 10px 25px rgba(231,111,81,0.4);
    }
    </style>
    """, unsafe_allow_html=True)

@st.cache_resource
def load_assets():
    model_path = "house_model.pkl" 
    data_path = "housing.csv"
    if not os.path.exists(data_path): return None, None
    try:
        with open(model_path, "rb") as f:
            model = pickle.load(f)
        df = pd.read_csv(data_path, encoding='ISO-8859-1').dropna()
        df['rooms_per_household'] = df['total_rooms'] / df['households']
        df['bedrooms_per_room'] = df['total_bedrooms'] / df['total_rooms']
        df['population_per_household'] = df['population'] / df['households']
        features_list = ["median_income", "housing_median_age", "longitude", "latitude", "rooms_per_household", "bedrooms_per_room", "population_per_household"]
        X = df[features_list]
        scaler = StandardScaler()
        scaler.fit(X)
        return model, scaler
    except: return None, None

def login():
    apply_bavly_theme()
    st.markdown("<div style='margin-top:100px'><h1 class='main-title'>BAVLY PRIVATE ACCESS</h1></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        pw = st.text_input("Security Key", type="password")
        if st.button("Unlock System"):
            if pw == "bavly2026":
                st.session_state['logged_in'] = True
                st.rerun()
            else: st.error("Access Denied")

def main():
    apply_bavly_theme()
    model, scaler = load_assets()

    with st.sidebar:
        st.markdown("<h2 style='color:#f8d57e; letter-spacing:3px;'>BAVLY LABS</h2>", unsafe_allow_html=True)
        st.divider()
        income = st.slider("Median Income", 0.5, 15.0, 4.0)
        age = st.slider("House Age", 1.0, 52.0, 25.0)
        lon = st.number_input("Longitude", value=-121.8)
        lat = st.number_input("Latitude", value=37.8)
        st.divider()
        v_rooms = st.number_input("Total Rooms", value=2000)
        v_beds = st.number_input("Total Bedrooms", value=400)
        v_pop = st.number_input("Population", value=1200)
        v_hholds = st.number_input("Households", value=400)
        if st.button("Secure Exit"):
            st.session_state['logged_in'] = False
            st.rerun()

    st.markdown("<h1 class='main-title'>California Housing<br>Intelligence Engine</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:1.1rem; opacity:0.6; letter-spacing:2px;'>Crafted with precision by BAVLY</p>", unsafe_allow_html=True)

    # صف الكروت التفاعلية
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown(f"<div class='stat-card'><small>INCOME</small><h3>${income}k</h3></div>", unsafe_allow_html=True)
    with c2: st.markdown(f"<div class='stat-card'><small>AGE</small><h3>{age} Years</h3></div>", unsafe_allow_html=True)
    with c3: st.markdown(f"<div class='stat-card'><small>LATITUDE</small><h3>{lat}</h3></div>", unsafe_allow_html=True)
    with c4: st.markdown(f"<div class='stat-card'><small>LONGITUDE</small><h3>{lon}</h3></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("RUN PREDICTIVE ANALYSIS"):
        if model and scaler:
            rph, bpr, pph = v_rooms/v_hholds, v_beds/v_rooms, v_pop/v_hholds
            features = np.array([[income, age, lon, lat, rph, bpr, pph]])
            prediction = model.predict(scaler.transform(features))[0]
            
            st.markdown(f"""
            <div class='prediction-box'>
                <p style='letter-spacing:3px; font-weight:300; margin-bottom:0;'>VALUATION RESULT</p>
                <h1 style='color:#f8d57e; font-size:5.5rem; margin-top:0;'>${max(0, prediction):,.0f}</h1>
                <p style='color:#52b788; font-weight:bold;'>✓ Precision verified by Bavly's Algorithm</p>
            </div>
            """, unsafe_allow_html=True)
        else: st.error("System Files Missing.")

if __name__ == "__main__":
    if not st.session_state['logged_in']: login()
    else: main()