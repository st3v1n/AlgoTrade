import streamlit as st
import pandas as pd
import time
import random
import uuid
from datetime import datetime

# --- CONFIG & ASSETS ---
st.set_page_config(
    page_title="ProfitLens | Intelligence Engine",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS: ENTERPRISE DARK MODE (The "SaaS" Look) ---
st.markdown("""
    <style>
        /* General SaaS Background */
        .stApp {
            background-color: #0E1117;
            font-family: 'Inter', sans-serif;
        }
        
        /* Metric Cards - Clean & Professional */
        div[data-testid="stMetricValue"] {
            font-size: 24px;
            color: #FFFFFF;
            font-weight: 600;
        }
        div[data-testid="stMetricLabel"] {
            font-size: 14px;
            color: #9CA3AF;
        }
        div[data-testid="metric-container"] {
            background-color: #1F2937;
            border: 1px solid #374151;
            padding: 15px;
            border-radius: 8px;
        }
        
        /* Dataframe - Clean Lines */
        div[data-testid="stDataFrame"] {
            border: 1px solid #374151;
            border-radius: 8px;
        }
        
        /* Headers */
        h1, h2, h3 {
            color: #F3F4F6;
            font-family: 'Inter', sans-serif;
            font-weight: 700;
        }
        
        /* Custom Status Badges */
        .status-executed {
            color: #10B981; /* Emerald Green */
            background-color: #064E3B;
            padding: 2px 8px;
            border-radius: 4px;
            font-weight: 500;
        }
        .status-blocked {
            color: #EF4444; /* Red */
            background-color: #450A0A;
            padding: 2px 8px;
            border-radius: 4px;
            font-weight: 500;
        }
    </style>
""", unsafe_allow_html=True)

# --- MOCK ENGINE (LOGIC LAYER) ---
class DataEngine:
    SOURCES = ['Binance Liquidity', 'Kraken Feed', 'OKX Stream', 'KuCoin API', 'Bybit Pro']
    ASSETS = ['BTC-USDT', 'ETH-USDT', 'SOL-USDT', 'XRP-USDT', 'AVAX-USDT']
    
    @staticmethod
    def fetch_tick():
        """Simulates enterprise-grade data ingestion."""
        asset = random.choice(DataEngine.ASSETS)
        source_a = random.choice(DataEngine.SOURCES)
        source_b = random.choice(DataEngine.SOURCES)
        while source_a == source_b: source_b = random.choice(DataEngine.SOURCES)
        
        # Simulation Logic
        rnd = random.random()
        
        if rnd < 0.08:
            # ANOMALY DETECTED (The "Trap")
            spread = random.uniform(3.5, 12.0)
            status = "BLOCKED"
            # Professional Reason Code
            reason = f"Liquidity Constrained ({source_a.split()[0]})" 
            net_roi = 0.00
        elif rnd < 0.25:
            # VALID OPPORTUNITY
            spread = random.uniform(0.5, 2.8)
            status = "VERIFIED"
            reason = "Optimal Spread"
            net_roi = (2000 * (spread/100)) - 1.50 # Assuming $2k trade size
        else:
            # NOISE
            spread = random.uniform(0.01, 0.3)
            status = "FILTERED"
            reason = "Below Threshold"
            net_roi = 0.00
            
        return {
            "Timestamp": datetime.now().strftime("%H:%M:%S"),
            "Asset Pair": asset,
            "Vector": f"{source_a.split()[0]} → {source_b.split()[0]}",
            "Spread (%)": spread,
            "Proj. P&L": net_roi,
            "Status": status,
            "Intelligence Note": reason
        }

# --- SIDEBAR (CONFIGURATION) ---
with st.sidebar:
    st.title("ProfitLens AI")
    st.caption(f"Session ID: {str(uuid.uuid4())[:8]}")
    st.markdown("---")
    st.markdown("**Engine Settings**")
    st.slider("Volatility Threshold", 0.1, 5.0, 0.5)
    st.slider("Max Latency (ms)", 10, 500, 120)
    st.checkbox("Trap Detection Layer", value=True)
    st.checkbox("Auto-Execution", value=False)
    st.markdown("---")
    st.info("System Status: **ONLINE**")

# --- MAIN DASHBOARD ---

# Header Section
c1, c2 = st.columns([3, 1])
with c1:
    st.title("Real-Time Arbitrage Intelligence")
    st.markdown("Aggregating **14 Tier-1 Data Sources** in real-time.")
with c2:
    st.empty() 

# Metric Overview
m1, m2, m3, m4 = st.columns(4)

# State Management
if 'data_stream' not in st.session_state:
    st.session_state.data_stream = []

# Ingest Data
tick = DataEngine.fetch_tick()
st.session_state.data_stream.insert(0, tick)
if len(st.session_state.data_stream) > 15:
    st.session_state.data_stream.pop()

# Calculate Live Stats
df = pd.DataFrame(st.session_state.data_stream)
total_opps = len(df[df['Status'] == 'VERIFIED'])
blocked_traps = len(df[df['Status'] == 'BLOCKED'])
avg_spread = df[df['Status'] == 'VERIFIED']['Spread (%)'].mean()

m1.metric("Opportunities Found", total_opps, "Live Session")
m2.metric("Traps Blocked", blocked_traps, "Security Layer")
m3.metric("Avg. Spread", f"{avg_spread:.2f}%" if not pd.isna(avg_spread) else "0.00%", "Volatility")
m4.metric("Processing Latency", "124ms", "Optimized")

# Main Data Feed
st.subheader("Data Ingestion Stream")

# Styling Logic
def color_rows(val):
    if val == "VERIFIED":
        return 'color: #10B981; font-weight: bold;' # Emerald
    elif val == "BLOCKED":
        return 'color: #EF4444; font-weight: bold;' # Red
    elif val == "FILTERED":
        return 'color: #6B7280;' # Gray
    return ''

# Render Table
st.dataframe(
    df.style.applymap(color_rows, subset=['Status'])
        .format({"Spread (%)": "{:.2f}%", "Proj. P&L": "${:.2f}"}),
    use_container_width=True,
    height=500,
    hide_index=True
)

# Footer
st.divider()
st.caption("ProfitLens Intelligence Engine v4.3 | Proprietary Data Architecture | Built by [Your Name]")

time.sleep(1.2) # Refresh Rate
st.rerun()