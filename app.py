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

# Simulated Live Dataset (Structured for Florida Scratch-Off Strategy)
@st.cache_data
def load_scratch_data():
    data = {
        "Game Name": ["$500,000 Cash Explosion", "Lucky 7s", "Gold Rush Supreme", "Florida 100X", "Diamond Mineillion"],
        "Ticket Price ($)": [10, 2, 20, 30, 5],
        "Top Prize Amount ($)": [500000, 10000, 1000000, 2000000, 50000],
        "Top Prizes Left": [3, 8, 1, 4, 12],
        "Total Top Prizes": [10, 20, 4, 12, 30],
        "Days Active": [120, 45, 300, 15, 210],
        "Est. Days Until Close": [30, 180, 15, 240, 10]
    }
    df = pd.DataFrame(data)
    # Calculate a basic Value Ratio: Top Prizes Left vs Price & Age
    df["Prize Retention %"] = ((df["Top Prizes Left"] / df["Total Top Prizes"]) * 100).round(1)
    return df

df_games = load_scratch_data()

if app_mode == "Active Games & Odds":
    st.subheader("📊 Current Florida Scratch-Off Standings")
    st.write("Ranking active games by remaining top-prize value ratio.")
    
    # Filter by price option in sidebar
    max_price = st.sidebar.slider("Max Ticket Price ($)", 1, 50, 30)
    filtered_df = df_games[df_games["Ticket Price ($)"] <= max_price].copy()
    
    # Fix the index to start at 1 instead of 0
    filtered_df.index = range(1, len(filtered_df) + 1)
    
    st.dataframe(filtered_df, use_container_width=True)

elif app_mode == "Mom & Pop Hotspots":
    st.subheader("🏪 Independent Retailer Win Density")
    st.write("Analyzing regional mom-and-pop performance and historical claim data...")
    
    region = st.selectbox("Select Florida Region:", ["Panhandle (Pensacola / Panama City)", "Central FL (Orlando)", "South FL (Miami)"])
    st.info(f"Targeting high-turnover independent convenience stores in **{region}** where older rolls sit longer in dispensers.")
    
    hotspot_data = {
        "Store Name": ["Quick Mart (Independent)", "Bayside Deli", "Sunshine Food Store", "Corner Stop Chevron"],
        "City": ["Pensacola", "Pensacola", "Gulf Breeze", "Milton"],
        "Estimated Roll Turnover Speed": ["Slow (Older stock lingers)", "Medium", "Slow (High top-prize probability)", "Fast"],
        "Top-Tier Claim History": ["High Density", "Moderate", "High Density", "Low"]
    }
    df_hotspots = pd.DataFrame(hotspot_data)
    df_hotspots.index = range(1, len(df_hotspots) + 1) # Fixes numbering to start at 1
    
    st.dataframe(df_hotspots, use_container_width=True)

elif app_mode == "Ending Games Analyzer":
    st.subheader("🚨 Games Nearing End-of-Life with Active Prizes")
    st.write("Filtering out dead games to isolate high-value rolls still sitting in local shops.")
    
    ending_soon = df_games[df_games["Days Active"] > 100].copy()
    ending_soon.index = range(1, len(ending_soon) + 1) # Fixes numbering to start at 1
    
    st.warning("⚠️ These games are deep into their life cycle. If top prizes are still lingering, the math shifts heavily in favor of remaining rolls.")
    st.dataframe(ending_soon, use_container_width=True)