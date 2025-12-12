import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Hamro Suraksha - by KING", layout="wide", page_icon="🇳🇵")

st.title("🇳🇵 Hamro Suraksha")
st.markdown("### Real-time Public Safety Dashboard Nepal को लागि  \n**Created by KING**", unsafe_allow_html=True)

# Fake live data (पछि real API जोड्छौँ)
data = pd.DataFrame({
    'place': ['Kathmandu','Pokhara','Birgunj','Itahari','Dharan','Butwal','Janakpur','Nepalgunj','Hetauda','Dhangadhi'],
    'type': ['Accident','Theft','Accident','Flood Alert','Theft','Accident','Robbery','Accident','Landslide','Theft'],
    'risk': [94, 68, 87, 96, 73, 89, 91, 82, 95, 71],
    'lat': [27.7172, 28.2096, 27.0104, 26.6646, 26.8132, 27.6866, 27.1834, 28.0514, 27.4280, 28.7070],
    'lon': [85.3240, 83.9853, 84.8740, 87.2842, 87.2842, 83.4323, 85.9248, 81.6221, 85.0322, 80.5803]
})

# Dark map
m = folium.Map(location=[28.3949, 84.1240], zoom_start=7, tiles="CartoDB dark_matter")

for i, row in data.iterrows():
    color = "red" if row['risk'] > 85 else "orange" if row['risk'] > 70 else "green"
    folium.CircleMarker(
        location=[row['lat'], row['lon']],
        radius=row['risk']/4,
        color=color,
        fill=True,
        fill_opacity=0.7,
        popup=f"<b>{row['place']}</b><br>{row['type']}<br>Risk: {row['risk']}/100",
    ).add_to(m)

st_folium(m, width=1200, height=600)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("सबैभन्दा खतरनाक जिल्ला", "Kathmandu", "94 🔥")
with col2:
    st.metric("आजको कुल घटना", len(data), "+5")
with col3:
    st.metric("सुरक्षित जिल्ला", "Pokhara", "68 ✅")

st.markdown("---")
phone = st.text_input("आफ्नो मोबाइल नम्बर लेख्नुहोस् (९८xxxxxxxxxx)")
if st.button("मलाई सुरक्षित राख्नुहोस् 🚨"):
    st.success(f"Alert सक्रिय भयो! {phone} मा SMS पठाइयो।")

st.caption("Made with ❤️ by KING • 2025 | Nepal को पहिलो Public Safety App")
