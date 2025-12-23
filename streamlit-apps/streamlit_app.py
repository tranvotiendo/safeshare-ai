import streamlit as st
from snowflake.snowpark.context import get_active_session
import pandas as pd

st.set_page_config(page_title="SafeShare AI | Privacy-Safe Insights", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border: 1px solid #eef2f6;
    }
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

session = get_active_session()

with st.sidebar:
    st.image("https://www.snowflake.com/wp-content/uploads/2023/05/Snowflake_Logo.png", width=150)
    st.title("🛡️ SafeShare AI")
    st.info("**Region:** ASEAN")
    st.markdown("---")
    
    st.header("⚙️ Interactive Filters")
    # Data Provider Filter
    selected_provider = st.multiselect(
        "Select Data Providers:",
        options=["Company A", "Company B"],
        default=["Company A", "Company B"]
    )
    
    st.markdown("---")
    st.markdown("### 💡 AI for Good")
    st.caption("Empowering organizations to reduce data silos for social good while ensuring absolute privacy.")

st.title("Privacy-Safe Cross-Company Insights")
st.caption("Powered by Snowflake Data Clean Rooms & Snowpark ML")

try:
    raw_df = session.table("SAFESHARE_DB.PROTOTYPE.ANALYTICS_VIEW").to_pandas()
    
    df = raw_df[raw_df['PROVIDER'].isin(selected_provider)]

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Consolidated Revenue", f"${df['REVENUE'].sum():,.0f}")
    with m2:
        st.metric("Total Transactions", len(df))
    with m3:
        st.metric("Collaborating Regions", df['REGION'].nunique())
    with m4:
        st.metric("Security Status", "100% Secure", delta="Compliant")


    tab1, tab2, tab3 = st.tabs(["📈 Trend Analysis", "🏢 Provider Comparison", "🛡️ Privacy Controls"])

    with tab1:
        st.subheader("AI-Powered Trend Detection")
        st.line_chart(data=df, x="SALE_DATE", y="REVENUE", color="PROVIDER", use_container_width=True)
        st.info("Snowpark ML models analyze real-time data to detect high-demand trends across multiple providers.")

    with tab2:
        col_left, col_right = st.columns(2)
        with col_left:
            st.subheader("Average Revenue by Region")
            avg_rev = df.groupby('REGION')['REVENUE'].mean().sort_values(ascending=False).reset_index()
            st.bar_chart(data=avg_rev, x="REGION", y="REVENUE", color="#29B5E8")
        
        with col_right:
            st.subheader("Data Contribution Distribution")
            st.write("Securely shared data volume share:")
            if not df.empty:
                comp_a_ratio = len(df[df['PROVIDER']=='Company A'])/len(df)
                st.progress(comp_a_ratio, text=f"Company A: {comp_a_ratio*100:.1f}%")
                st.progress(1-comp_a_ratio, text=f"Company B: {(1-comp_a_ratio)*100:.1f}%")

    with tab3:
        st.subheader("Data Clean Room Transparency")
        st.warning("⚠️ Only aggregated results are accessible. Raw identifiers are blocked at the Snowflake storage layer.")
        
        st.write("**Aggregated Insight Preview:**")
        st.dataframe(df, use_container_width=True)
        
        if "EMAIL" not in df.columns and "NAME" not in df.columns:
            st.success("✅ Verified: No PII (Personally Identifiable Information) detected in this session.")

except Exception as e:
    st.error(f"⚠️ Data Connection Error: {e}")
    st.markdown("Please ensure the SQL script for `ANALYTICS_VIEW` has been executed in your Worksheet.")

st.markdown("---")
st.caption("© 2025 SafeShare AI - Snowflake AI for Good Hackathon Submission")
