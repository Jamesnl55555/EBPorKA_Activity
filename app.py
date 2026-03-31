import streamlit as st 
import pandas as pd 

# Load the data 
@st.cache_data 
# This keeps the app fast! 
def load_data(): 
    df = pd.read_csv('supply_chain_logs.csv') 
    return df
df = load_data() # Set up the page layout (Single-Screen Rule) 
st.set_page_config(page_title="Executive Supply Chain Pulse", layout="wide") 
st.title("🚢 Supply Chain Executive Cockpit") 
st.markdown("---")

# --- CALCULATE KPIs --- 
avg_target_days = df['Target_Delivery_Days'].mean() 
avg_actual_days = df['Actual_Delivery_Days'].mean() 
delivery_gap = avg_actual_days - avg_target_days 
avg_csat = df['CSAT_Score'].mean() 

# --- BUILD THE UI (PARSIMONY) --- 
st.subheader("Core KPIs") 
col1, col2, col3 = st.columns(3) 

with col1: st.metric( 
    label="Avg. Delivery Time (Days)",
    value=round(avg_actual_days, 2),
    delta=round(delivery_gap, 2),
    delta_color="inverse" 
    # Red if positive (late), Green if negative (early) 
    ) 
with col2: st.metric( 
    label="Avg. Customer Satisfaction (CSAT)",
    value=round(avg_csat, 2),
    delta=round(avg_csat - 4.5, 2)
    # Assuming 4.5 is the target 
    )
with col3: total_revenue = df['Order_Value_PHP'].sum() 
st.metric(label="Total Order Value (PHP)", value=f"₱ {total_revenue:,.2f}") 
st.markdown("---")

st.subheader("🧠 Algorithmic Insights") 
# Isolate Vendor B Data 
vendor_b_data = df[df['Vendor'] == 'Vendor B'] 
vendor_b_avg_days = vendor_b_data['Actual_Delivery_Days'].mean() 
# Trigger the alert if threshold is breached 
if vendor_b_avg_days > 3.5: 
    st.error(f"⚠️ **CRITICAL ALERT:** Supply chain latency detected. Primary bottleneck isolated to **Vendor B** with an average delivery time of {round(vendor_b_avg_days, 2)} days, severely missing targets. Risk to Q4 revenue is high.") 
    col_btn1, col_btn2 = st.columns([1, 3])
    with col_btn1: 
        if st.button("📨 Escalate to Logistics Manager"):
            st.success("Action Executed: Automated workflow triggered. Memo sent to Logistics.")
    with col_btn2: 
        if st.button("🛑 Pause Vendor B Contracts"): 
            st.warning("Action Executed: Vendor B temporarily suspended in the ERP system.")
else: st.success("✅ All vendor supply chains are operating within acceptable latency margins.")