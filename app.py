import streamlit as st
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="AI Drilling Machine Digital Twin",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# SCI-FI CSS
# =========================

st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #020617,
        #071426,
        #0B1D33
    );
}

.main-title{
    font-size:48px;
    font-weight:bold;
    color:#00E5FF;
    text-align:center;
    text-shadow:0px 0px 20px #00E5FF;
}

.sub-title{
    text-align:center;
    color:white;
    font-size:18px;
}

.card{
    background:rgba(0,255,255,0.05);
    border:1px solid #00E5FF;
    border-radius:15px;
    padding:20px;
    margin:10px;
    box-shadow:0px 0px 15px rgba(0,229,255,0.3);
}

.metric-value{
    color:#00FFD5;
    font-size:28px;
    font-weight:bold;
}

.sidebar .sidebar-content{
    background:#020617;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.markdown(
    '<div class="main-title">⚙️ AI DRILLING MACHINE DIGITAL TWIN</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Industrial Predictive Maintenance Command Center</div>',
    unsafe_allow_html=True
)

st.write("")

# =========================
# TOP STATUS BAR
# =========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("System Status", "ONLINE")

with col2:
    st.metric("Health Score", "96%")

with col3:
    st.metric("Failure Risk", "LOW")

with col4:
    st.metric(
        "Time",
        datetime.now().strftime("%H:%M:%S")
    )

st.divider()

# =========================
# MAIN DASHBOARD
# =========================

left, center, right = st.columns([1,2,1])

# LEFT PANEL

with left:

    st.markdown("### 📡 Live Sensors")

    st.metric("🌡 Temperature", "42.7 °C")
    st.metric("📳 Vibration", "2.3 mm/s")
    st.metric("⚙ RPM", "1520")
    st.metric("🔩 Torque", "146 Nm")

# CENTER PANEL

with center:

    st.markdown("### 🤖 Digital Twin")

    st.info(
        "Holographic Drilling Machine will appear here "
        "after frontend integration."
    )

    st.image(
        "https://images.unsplash.com/photo-1565043589221-1a6fd9ae45c7?w=1200",
        use_container_width=True
    )

# RIGHT PANEL

with right:

    st.markdown("### 🧠 AI Predictions")

    st.metric("Failure Probability", "12%")
    st.metric("Remaining Life", "145 hrs")
    st.metric("Tool Wear", "18%")
    st.metric("Maintenance", "Not Required")

st.divider()

# =========================
# ALERT CENTER
# =========================

st.markdown("### 🚨 Alert Center")

st.success("System running normally")
st.info("Predictive maintenance active")
st.warning("No critical faults detected")

st.divider()

# =========================
# NAVIGATION INFO
# =========================

st.markdown("""
### 📂 Project Pages

Use the Streamlit sidebar to open:

- 🔷 Digital Twin
- 📊 Analytics
- 🤖 Predictions
- 📄 Reports

These pages will be created next.
""")

st.divider()

st.caption(
    f"AI Digital Twin Platform | {datetime.now().strftime('%d-%m-%Y')}"
)
