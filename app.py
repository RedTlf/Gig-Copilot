import streamlit as st
import datetime
import time
import pandas as pd
import json

# --- INITIAL APP LAYOUT SETUP ---
st.set_page_config(
    page_title="AI Copilot: Gig-Profit Matrix Engine",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- VISUAL CARD DESIGN INTERFACE Styles ---
st.markdown("""
    <style>
    .block-container { padding-top: 1rem; padding-bottom: 1rem; }
    .assistant-bubble { background-color: #2c3e50; color: #ecf0f1; padding: 18px; border-radius: 15px; border-left: 5px solid #3498db; margin-bottom: 15px; font-size: 16px; }
    .accept-box { background-color: #2ecc71; color: white; padding: 18px; border-radius: 12px; text-align: center; font-size: 22px; font-weight: bold; margin-bottom: 15px; }
    .decline-box { background-color: #e74c3c; color: white; padding: 18px; border-radius: 12px; text-align: center; font-size: 22px; font-weight: bold; margin-bottom: 15px; }
    .prop22-card { background-color: #f4f6f7; border-left: 5px solid #8e44ad; padding: 15px; border-radius: 8px; margin-top: 15px; }
    .parking-card { background-color: #fdf2e9; border-left: 5px solid #e67e22; padding: 12px; border-radius: 8px; margin-bottom: 10px; }
    .nav-card { background-color: #ebf5fb; border-left: 5px solid #2980b9; padding: 12px; border-radius: 8px; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)

# --- STATE VARIABLES INITIALIZATION ---
if "timer_running" not in st.session_state:
    st.session_state.timer_running = False
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "app_mode" not in st.session_state:
    st.session_state.app_mode = "Online"
if "shift_ledger" not in st.session_state:
    st.session_state.shift_ledger = pd.DataFrame(columns=["Time", "Platform", "Payout", "Miles", "Est. Minutes", "Net Profit", "Prop 22 Guarantee"])

# --- TOP INTERFACE NAVIGATION & OFFLINE TOGGLE ---
st.title("🤖 AI Gig-Copilot Dashboard")

col_status, col_toggle = st.columns([2, 1])
with col_status:
    current_hour = datetime.datetime.now().hour
    is_prime = (9 <= current_hour <= 16) or (22 <= current_hour <= 23) or (0 <= current_hour <= 2)
    
    if st.session_state.app_mode == "Offline":
        st.markdown("🟡 **System Status: Offline Mode**")
    else:
        st.markdown("🟢 **System Status: Monitoring Live Drivers**")
with col_toggle:
    if is_prime and st.session_state.app_mode == "Offline":
        st.error("🚨 PRIME TIME! Turn Online!")
    
    if st.button("🔄 Toggle Mode"):
        st.session_state.app_mode = "Online" if st.session_state.app_mode == "Offline" else "Offline"
        st.rerun()

tab1, tab2, tab3, tab4, tab5 = st.tabs(["💬 AI Evaluator", "⏱️ Live Gas", "🅿️ Parking", "📦 In-Store", "📊 Database"])

# ==========================================
# TAB 1: AI ASSISTANT EVALUATOR & PROP 22
# ==========================================
with tab1:
    st.header("Algorithmic Order Analyst")
    
    col_platform, col_pay = st.columns(2)
    with col_platform:
        platform = st.selectbox("Platform Offer", ["Uber Eats", "Instacart"])
    with col_pay:
        payout = st.number_input("Screen Payout ($)", min_value=0.0, value=14.50, step=0.50)
        
    col_dist, col_min = st.columns(2)
    with col_dist:
        miles = st.number_input("Total Trip Miles", min_value=0.1, value=3.5, step=0.1)
    with col_min:
        est_time = st.number_input("Est. Total Minutes", min_value=1, value=20, step=5)

    dollar_per_mile = payout / miles if miles > 0 else 0
    std_depreciation = miles * 0.67
    projected_net = payout - std_depreciation

    # Prop 22 California Calculation (120% of min wage + $0.35/mile)
    active_hours = est_time / 60
    prop22_guarantee = (active_hours * (16.00 * 1.2)) + (miles * 0.35)

    st.markdown("### 💬 AI Copilot Guidance Summary")
    
    if platform == "Uber Eats" and payout < 7.00:
        st.markdown("""
        <div class="assistant-bubble">
            <b>🤖 AI Companion Voice:</b><br>
            "Pass on this one. A flat payout this low indicates the customer omitted a tip entirely. 
            Accepting it locks your vehicle into a net loss margin."
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="decline-box">❌ CRITERIA FAIL: REJECT OFFERS</div>', unsafe_allow_html=True)
        
    elif dollar_per_mile >= 2.00:
        st.markdown(f"""
        <div class="assistant-bubble">
            <b>🤖 AI Companion Voice:</b><br>
            "This offer looks solid! It generates a value density of <b>${dollar_per_mile:.2f}/mile</b>. 
            After factoring in active fuel and wear allowances, your projected take-home cushion sits at <b>${projected_net:.2f}</b>."
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="accept-box">🟩 CRITERIA MET: ACCEPT TRIP</div>', unsafe_allow_html=True)
        
    else:
        st.markdown(f"""
        <div class="assistant-bubble">
            <b>🤖 AI Companion Voice:</b><br>
            "I recommend bypassing this run. At only <b>${dollar_per_mile:.2f}/mile</b>, you're trading your car's future maintenance value for low cash flow."
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="decline-box">❌ CRITERIA FAIL: REJECT VALUE RATIO</div>', unsafe_allow_html=True)

    # Prop 22 Overlay
    st.markdown(f"""
    <div class="prop22-card">
        <h5>⚖️ California Prop 22 Baseline Guarantee</h5>
        <p>Regardless of what the app base pay is, California law guarantees you a minimum of <b>${prop22_guarantee:.2f}</b> for the time and miles committed to this specific run. (<i>Tips are paid on top of this</i>).</p>
    </div>
    """, unsafe_allow_html=True)

    # Save to Ledger Button
    if st.button("💾 Save Offer to Shift Ledger"):
        new_row = pd.DataFrame([{
            "Time": datetime.datetime.now().strftime("%I:%M %p"),
            "Platform": platform,
            "Payout": f"${payout:.2f}",
            "Miles": miles,
            "Est. Minutes": est_time,
            "Net Profit": f"${projected_net:.2f}",
            "Prop 22 Guarantee": f"${prop22_guarantee:.2f}"
        }])
        st.session_state.shift_ledger = pd.concat([st.session_state.shift_ledger, new_row], ignore_index=True)
        st.success("✅ Logged securely to session memory!")

# ==========================================
# TAB 2: LIVE GAS METERS & RUNTIME TIMERS
# ==========================================
with tab2:
    st.header("Active Cost Trackers")
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        if st.button("🏁 Start Trip Clock"):
            st.session_state.timer_running = True
            st.session_state.start_time = time.time()
    with col_t2:
        if st.button("🛑 Clear Trip Clock"):
            st.session_state.timer_running = False
            st.session_state.start_time = None

    if st.session_state.timer_running and st.session_state.start_time:
        elapsed_seconds = time.time() - st.session_state.start_time
        st.success(f"⏱️ Timer: **{(elapsed_seconds / 60):.1f} minutes elapsed**")
    else:
        st.info("Timer is stationary.")

# ==========================================
# TAB 3 & 4: PARKING & AISLES
# ==========================================
with tab3:
    st.header("Staging & Parking Matrix")
    st.write("Review local municipal guidelines.")
    st.markdown('<div class="parking-card" style="border-left: 5px solid #2ecc71; background-color: #eafaf1;"><h5>🅿️ APPROVED STAGING</h5><p>• <b>Wholesale Row G & H:</b> Maximizes proximity to interior pickup entry doors.</p></div>', unsafe_allow_html=True)

with tab4:
    st.header("Instacart Store Router")
    store_dept = st.selectbox("Target Department", ["Produce", "Dairy", "Pantry"])
    st.info(f"Targeting logic loaded for: {store_dept}. Refer to primary layout memory.")

# ==========================================
# TAB 5: GOOGLE SHEETS CLOUD LEDGER
# ==========================================
with tab5:
    st.header("📊 Live Shift Ledger")
    st.write("Trips evaluated and saved today:")
    
    st.dataframe(st.session_state.shift_ledger, use_container_width=True)

    if st.button("☁️ Push Ledger to Google Sheets"):
        if st.session_state.shift_ledger.empty:
            st.warning("No trips logged yet to upload!")
        else:
            # Safety Switch: Checks if you've done the computer setup yet
            if "gcp_service_account" in st.secrets:
                try:
                    import gspread
                    from google.oauth2.service_account import Credentials
                    
                    creds_dict = json.loads(st.secrets["gcp_service_account"])
                    creds = Credentials.from_service_account_info(
                        creds_dict,
                        scopes=["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
                    )
                    client = gspread.authorize(creds)
                    sheet = client.open_by_url(st.secrets["google_sheet_url"]).sheet1
                    
                    rows_to_upload = st.session_state.shift_ledger.values.tolist()
                    sheet.append_rows(rows_to_upload)
                    
                    st.success("✅ Successfully backed up shift history to Google Cloud!")
                    st.session_state.shift_ledger = pd.DataFrame(columns=["Time", "Platform", "Payout", "Miles", "Est. Minutes", "Net Profit", "Prop 22 Guarantee"])
                    
                except Exception as e:
                    st.error("⚠️ Connection Error with Google.")
            else:
                st.info("🔒 Database not connected yet! The app works fine, but you need to add your Google Secrets on your computer later to enable cloud saving.")
