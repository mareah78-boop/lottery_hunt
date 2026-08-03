import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="FL Scratch-Off Odds Tracker",
    page_icon="🎯",
    layout="wide"
)

# App Header
st.title("🎯 Florida Scratch-Off Odds & Mom-and-Pop Tracker")
st.markdown("### Find the best active games, lingering top prizes, and high-yield local spots.")

# Sidebar Navigation
st.sidebar.header("Navigation")
app_mode = st.sidebar.selectbox("Choose a view:", [
    "Active Games & Odds", 
    "Mom & Pop Hotspots", 
    "Ending Games Analyzer"
])

if app_mode == "Active Games & Odds":
    st.subheader("📊 Current Florida Scratch-Off Standings")
    st.write("Data pipeline connecting to live tracking metrics...")
    
    # Placeholder data structure for testing
    data = {
        "Game Name": ["$500,000 Cash Explosion", "Lucky 7s", "Gold Rush Supreme"],
        "Ticket Price ($)": [10, 2, 20],
        "Top Prizes Remaining": [3, 8, 1],
        "Estimated Value Score": ["High", "Medium", "Critical (Ending Soon)"]
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

elif app_mode == "Mom & Pop Hotspots":
    st.subheader("🏪 Independent Retailer Win Density")
    st.write("Analyzing regional mom-and-pop performance and historical claim data...")

elif app_mode == "Ending Games Analyzer":
    st.subheader("🚨 Games Nearing End-of-Life with Active Prizes")
    st.write("Filtering out dead games to isolate high-value rolls sitting in local shops...")