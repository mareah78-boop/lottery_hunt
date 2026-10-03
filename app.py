import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Florida Lottery Odds Tracker",
    layout="wide",
    page_icon="🌴"
)

# ---------------------------------------------------------
# Cyberpunk / Synthwave Visual Styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b0e14;
        color: #e0e6ed;
    }
    h1, h2, h3 {
        color: #65fff4 !important;
        font-family: 'Inter', sans-serif;
        text-shadow: 0 0 10px rgba(101, 255, 244, 0.3);
    }
    .badge-pro {
        background: linear-gradient(135deg, #f465ff 0%, #65fff4 100%);
        color: #000;
        font-weight: 800;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.85rem;
    }
    .metric-card {
        background-color: #151922;
        border: 1px solid #232b38;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Pro Gate & Auth Handling
# ---------------------------------------------------------
# Check query parameter (?passcode=SUNSHINE_PRO_2026) or manual entry
PRO_PASSCODE = "SUNSHINE_PRO_2026"
STRIPE_BUY_URL = "https://buy.stripe.com/5kQdR98d7d2T4V59aGfUQ00"

query_params = st.query_params
url_passcode = query_params.get("passcode", "")

is_pro = (url_passcode == PRO_PASSCODE)

with st.sidebar:
    st.markdown("### 🔑 Membership Access")
    if is_pro:
        st.markdown('<span class="badge-pro">PRO ACCESS UNLOCKED</span>', unsafe_allow_html=True)
        st.caption("Active Session: Full Statistical Engine Enabled")
    else:
        st.info("Free Tier View")
        manual_code = st.text_input("Enter Pro Passcode", type="password", help="Provided automatically after checkout")
        if manual_code == PRO_PASSCODE:
            is_pro = True
            st.rerun()
        
        st.markdown("---")
        st.markdown("#### Unlock EV & Best Bets")
        st.markdown(
            f"""
            <a href="{STRIPE_BUY_URL}" target="_blank" style="
                display: block;
                text-align: center;
                background-color: #65fff4;
                color: #0b0e14;
                font-weight: 700;
                padding: 10px 16px;
                border-radius: 6px;
                text-decoration: none;
                box-shadow: 0 0 15px rgba(101, 255, 244, 0.4);
            ">⚡ Upgrade to Pro ($4.99/mo)</a>
            """,
            unsafe_allow_html=True
        )

# ---------------------------------------------------------
# Daily Data Loader (24-Hour Cache TTL)
# ---------------------------------------------------------
@st.cache_data(ttl=86400)
def load_florida_scratch_data():
    """
    Florida Lottery publishes remaining scratch-off prizes once daily.
    86,400s TTL guarantees your app queries fresh daily numbers while
    preventing unnecessary scrapes or rate-limiting.
    """
    # Replace this block with your requests/BeautifulSoup parser or GitHub Actions CSV url
    # data_url = "https://raw.githubusercontent.com/<username>/<repo>/main/data/fl_scratch_latest.csv"
    # return pd.read_csv(data_url)
    
    raw_data = [
        ["THE PERFECT GIFT", 7028, 20, 5000000, 2, 4, 45, 2.79],
        ["THE CASH WHEEL", 5059, 5, 1000000, 2, 6, 30, 4.05],
        ["EASY MONEY", 5057, 2, 50000, 3, 8, 20, 4.41],
        ["JEOPARDY!", 5056, 5, 1000000, 4, 10, 40, 3.86],
        ["EMERALD MINE 9X", 5055, 5, 500000, 1, 10, 25, 4.00],
        ["FLORIDA 300X THE CASH", 5048, 30, 15000000, 1, 4, 30, 2.93],
        ["MEGA BUCKS", 1640, 20, 5000000, 2, 4, 15, 2.98],
        ["JUMBO BUCKS", 1639, 10, 2000000, 3, 4, 20, 3.50],
        ["GIANT BUCKS", 1638, 5, 1000000, 3, 4, 25, 3.75],
        ["BIG BUCKS", 1637, 2, 50000, 8, 12, 35, 4.66],
        ["LUCKY BUCKS", 1636, 1, 10000, 16, 24, 10, 4.72],
        ["AMERICA 250 FLORIDA", 1635, 5, 1000000, 2, 4, 12, 4.01],
        ["MEGA 7'S", 1634, 20, 5000000, 3, 4, 18, 3.33],
        ["$1,000,000 CASH STACKS", 1633, 5, 1000000, 1, 4, 22, 3.95],
        ["GOLD MINE", 1632, 3, 150000, 1, 4, 14, 3.99],
        ["RED, WHITE & BLUE CASH", 1631, 2, 50000, 1, 4, 35, 4.36],
        ["$2,000,000 FORTUNE", 1630, 10, 2000000, 1, 4, 28, 3.44],
        ["SILVER & GOLD CROSSWORD", 1628, 5, 500000, 2, 4, 50, 3.89],
        ["500X THE CASH", 1627, 50, 25000000, 1, 2, 45, 4.05],
        ["LUCKY CLOVERS", 1625, 2, 50000, 1, 4, 16, 4.20],
        ["FAST $50'S", 1624, 1, 5000, 2, 12, 10, 4.84],
        ["200X THE CASH", 1623, 20, 5000000, 4, 4, 50, 2.96],
        ["50X THE CASH", 1621, 5, 1000000, 7, 14, 40, 3.81],
        ["20X THE CASH", 1620, 2, 100000, 1, 10, 30, 4.57],
        ["10X THE CASH", 1619, 1, 10000, 33, 33, 15, 4.66],
        ["DOUBLE DIAMOND CASHWORD", 1618, 10, 2000000, 2, 4, 60, 3.24],
        ["BONUS BOX BINGO", 1617, 3, 150000, 2, 4, 35, 4.17],
        ["LOTERIA", 1616, 3, 150000, 1, 6, 40, 3.98],
        ["HAPPY NEW YEAR 2026", 1615, 2, 50000, 1, 6, 60, 4.36],
        ["$1,000,000 HOLIDAY CA$H", 1613, 20, 1000000, 1, 4, 90, 2.68],
        ["$500,000 HOLIDAY CA$H", 1612, 10, 500000, 1, 4, 90, 3.46],
        ["$250,000 HOLIDAY CA$H", 1611, 5, 250000, 2, 4, 90, 3.67],
        ["$10,000 HOLIDAY CA$H", 1609, 1, 10000, 1, 4, 90, 4.83],
        ["$15MM DIAMOND SPECTACULAR", 1608, 30, 15000000, 0, 2, 60, 2.61],
        ["BREAK THE BANK", 1606, 5, 1000000, 1, 4, 90, 3.94],
        ["$150,000 CROSSWORD BONUS", 1605, 3, 150000, 2, 8, 45, 3.91],
        ["$500,000 CASH BLOWOUT!", 1604, 50, 500000, 47, 100, 55, 4.08],
        ["$10,000 A WEEK FOR LIFE", 1602, 20, 10400000, 1, 4, 70, 2.96],
        ["$5,000 A WEEK FOR LIFE", 1601, 10, 5200000, 1, 4, 70, 3.30],
        ["$2,500 A WEEK FOR LIFE", 1600, 5, 2600000, 1, 4, 70, 3.96],
        ["$1,000 A WEEK FOR LIFE", 1599, 2, 1040000, 1, 4, 70, 4.19],
        ["$500 A WEEK FOR LIFE", 1598, 1, 520000, 1, 4, 70, 4.83],
        ["SCORCHING HOT 7S", 1597, 10, 2000000, 1, 4, 65, 3.39],
        ["GUY HARVEY $1M FLORIDA BIG BILLS", 1596, 5, 1000000, 1, 3, 50, 3.99],
        ["$5,000,000 CA$H MONEY", 1594, 20, 5000000, 1, 4, 80, 2.93],
        ["MONEY MATCH", 1593, 5, 1000000, 1, 4, 40, 3.85],
        ["ADD IT UP", 1591, 2, 50000, 2, 8, 30, 3.97],
        ["$25MM GOLD RUSH MULTIPLIER", 1590, 50, 25000000, 1, 2, 85, 4.09],
        ["QUICK $100S", 1587, 2, 50000, 1, 4, 20, 4.86],
        ["$2MM GOLD RUSH MULTIPLIER", 1586, 10, 2000000, 1, 5, 75, 3.41],
        ["$2 MONOPOLY™ SECRET VAULT", 1566, 2, 100000, 2, 8, 110, 4.38],
        ["GOLD RUSH LEGACY", 1562, 20, 10000000, 0, 20, 100, 2.97],
        ["BONUS LETTER CROSSWORD", 1557, 5, 1000000, 1, 10, 95, 4.00],
        ["500X THE CASH", 1555, 50, 25000000, 1, 2, 120, 4.23],
        ["100X THE CASH", 1554, 10, 2000000, 1, 10, 130, 3.49],
        ["50X THE CASH", 1553, 5, 1000000, 4, 14, 110, 3.96],
        ["20X THE CASH", 1552, 2, 100000, 1, 14, 100, 4.68],
    ]

    cols = [
        "Game Name", "Game No.", "Ticket Price ($)", "Top Prize ($)",
        "Top Prizes Left", "Total Top Prizes", "Days Active", "Overall Odds (1 in X)"
    ]
    return pd.DataFrame(raw_data, columns=cols)

df = load_florida_scratch_data()

# ---------------------------------------------------------
# Metrics & Engine Calculations
# ---------------------------------------------------------
def get_simple_rating(odds):
    if odds <= 3.2:
        return "🔥 Best Odds"
    elif odds <= 4.0:
        return "👍 Decent Odds"
    else:
        return "⚠️ Poor Odds"

df["Quick Rating"] = df["Overall Odds (1 in X)"].apply(get_simple_rating)
df["Prizes Remaining %"] = ((df["Top Prizes Left"] / df["Total Top Prizes"]) * 100).round(1)

# Pro Metric: Top Prize Depletion Ratio (higher means more top prizes left relative to odds)
df["EV Score"] = (
    (df["Top Prizes Left"] / df["Total Top Prizes"]) * 100 / df["Overall Odds (1 in X)"]
).round(2)

# ---------------------------------------------------------
# User Interface
# ---------------------------------------------------------
st.title("🌴 Florida Scratch-Off Odds Tracker")
st.caption("Active monitoring of official Florida Lottery scratch-off tables, prize depletion, and jackpot status.")

# PRO DASHBOARD SECTION
if is_pro:
    st.markdown("### ⚡ Pro Analytics Engine")
    
    col1, col2, col3 = st.columns(3)
    dead_games_count = len(df[df["Top Prizes Left"] == 0])
    top_play = df[df["Top Prizes Left"] > 0].sort_values("EV Score", ascending=False).iloc[0]
    
    col1.metric("Dead Games to Avoid", f"{dead_games_count} Games", "0 Top Prizes Left", delta_color="inverse")
    col2.metric("Top Ranked Play", top_play["Game Name"], f"EV Score: {top_play['EV Score']}")
    col3.metric("Live Catalog", f"{len(df)} Games Tracked", "Updated Daily")

    st.markdown("#### 🎯 Pro Best Bets: Top 5 Highest Value Games")
    best_bets = df[df["Top Prizes Left"] > 0].sort_values("EV Score", ascending=False).head(5)[[
        "Game Name", "Ticket Price ($)", "Top Prize ($)", "Top Prizes Left", "Total Top Prizes", "Prizes Remaining %", "EV Score"
    ]]
    st.table(best_bets)
    st.markdown("---")
else:
    st.markdown(
        """
        <div class="metric-card">
            <h4>🔒 Pro Features Locked</h4>
            <p>Subscribe to Pro to unlock <b>EV Scores</b>, the <b>Top 5 Best Bets</b> daily ranking, and <b>Dead Game Alert Filters</b>.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------------------------------------------------
# Interactive Games Table
# ---------------------------------------------------------
display_cols = [
    "Game Name", "Game No.", "Ticket Price ($)", "Top Prize ($)",
    "Top Prizes Left", "Total Top Prizes", "Overall Odds (1 in X)", "Quick Rating"
]

if is_pro:
    display_cols += ["Prizes Remaining %", "EV Score"]

view_df = df[display_cols].copy()

def color_dead_games(row):
    if row["Top Prizes Left"] == 0:
        return ["background-color: rgba(255, 75, 75, 0.25); color: #ff6b6b; font-weight: bold;"] * len(row)
    return [""] * len(row)

styled_df = view_df.style.apply(color_dead_games, axis=1)

st.markdown("💡 **Tip:** Rows in **red** have **0 top prizes remaining**—avoid buying these tickets.")
st.dataframe(styled_df, use_container_width=True, height=550)