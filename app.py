import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="HP Zero-Waste Campus", layout="wide")

st.title("🌱 HP Zero-Waste Campus – IoT + AI + Gamification")
st.markdown("### Smart Sustainability Dashboard")

# Generate demo IoT + AI data
np.random.seed(42)
students = [f"Student {i}" for i in range(1, 21)]
clubs = ["Robotics", "Drama", "Sports", "Eco Club", "Music"]
data = pd.DataFrame({
    "Student": np.random.choice(students, 100),
    "Club": np.random.choice(clubs, 100),
    "Energy Usage (kWh)": np.random.randint(50, 500, 100),
    "Paper Waste (pages)": np.random.randint(0, 100, 100),
    "Food Waste (kg)": np.random.uniform(0, 5, 100).round(2)
})
# Eco-score (higher is better)
data["Eco Score"] = 100 - (
    (data["Energy Usage (kWh)"]/5) +
    (data["Paper Waste (pages)"]/2) +
    (data["Food Waste (kg)"]*10)
) / 10
data["Eco Score"] = data["Eco Score"].clip(lower=0).round(2)

# Sidebar
st.sidebar.header("🔎 Filter Data")
club_filter = st.sidebar.multiselect("Select Clubs", options=clubs, default=clubs)
filtered_data = data[data["Club"].isin(club_filter)]

# Charts
col1, col2 = st.columns(2)
with col1:
    fig1 = px.bar(filtered_data.groupby("Club")["Energy Usage (kWh)"].mean().reset_index(),
                  x="Club", y="Energy Usage (kWh)", color="Club",
                  title="⚡ Avg Energy Usage by Club")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.pie(filtered_data, names="Club", values="Paper Waste (pages)", title="📄 Paper Waste Share")
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    leaderboard = filtered_data.groupby("Student")["Eco Score"].mean().reset_index().sort_values("Eco Score", ascending=False).head(10)
    st.subheader("🏆 Green Leaderboard (Top 10 Students)")
    st.dataframe(leaderboard, use_container_width=True)

with col4:
    fig3 = px.box(filtered_data, x="Club", y="Eco Score", color="Club", title="🌍 Eco Score Distribution by Club")
    st.plotly_chart(fig3, use_container_width=True)

st.success("✅ Dashboard running with demo IoT + AI data. Upload real campus IoT data to extend this project!")