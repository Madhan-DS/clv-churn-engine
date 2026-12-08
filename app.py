import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Marketing Science | CLV & Churn Engine", layout="wide")

@st.cache_data
def load_data():
    customers = pd.read_csv("scored_customers.csv")
    cohorts = pd.read_csv("cohort_retention.csv", index_col=0)
    return customers, cohorts

df, cohorts = load_data()

# --- HEADER ---
st.title("Predictive CLV & Churn Intervention Engine")
st.markdown("Transforming raw transaction logs into **12-month revenue forecasts**, **churn risk scores**, and **automated retention audiences**.")

# --- TOP KPI METRICS ---
total_12m_clv = df["predicted_clv_12m"].sum()
at_risk_rev = df[df["segment"] == "At-Risk High Value"]["base_monetary"].sum()
wasted_retargeting_pct = (len(df[df["segment"] == "Hibernating / Lost"]) / len(df)) * 100
avg_clv = df["predicted_clv_12m"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Predicted 12M Portfolio CLV", f"₹{total_12m_clv:,.0f}")
c2.metric("Avg 12M Customer Value", f"₹{avg_clv:,.0f}")
c3.metric("High-Value Revenue at Risk", f"₹{at_risk_rev:,.0f}", delta="68 VIPs slipping", delta_color="inverse")
c4.metric("Hibernating Base (Ad Waste)", f"{wasted_retargeting_pct:.1f}%", delta="Exclude from paid ads", delta_color="off")

st.divider()

# --- TABS ---
tab1, tab2, tab3 = st.tabs(["1. Customer Segments & Action Lists", "2. Retention ROI Simulator", "3. Cohort Retention Heatmap"])

with tab1:
    col_left, col_right = st.columns([1.2, 1])
    
    with col_left:
        st.subheader("12M Predicted CLV vs. Probability Alive")
        sample_df = df[df["predicted_clv_12m"] < df["predicted_clv_12m"].quantile(0.98)]
        fig = px.scatter(
            sample_df,
            x="prob_alive",
            y="predicted_clv_12m",
            color="segment",
            hover_data=["customer_id", "frequency", "base_monetary"],
            labels={"prob_alive": "Probability Alive (0 = Churned, 1 = Active)", "predicted_clv_12m": "Predicted 12M CLV (₹)"},
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_right:
        st.subheader("Segment Breakdown & Playbook")
        summary = df.groupby("segment").agg(
            Customers=("customer_id", "count"),
            Avg_12M_CLV=("predicted_clv_12m", "mean"),
            Total_12M_CLV=("predicted_clv_12m", "sum")
        ).reset_index().sort_values("Total_12M_CLV", ascending=False)
        st.dataframe(summary.style.format({"Avg_12M_CLV": "₹{:,.0f}", "Total_12M_CLV": "₹{:,.0f}"}), use_container_width=True)

        selected_seg = st.selectbox("Select Audience to Export for Klaviyo / Meta Ads:", df["segment"].unique())
        export_df = df[df["segment"] == selected_seg][["customer_id", "frequency", "prob_alive", "predicted_clv_12m"]]
        st.download_button(
            label=f"Download {selected_seg} List ({len(export_df)} users CSV)",
            data=export_df.to_csv(index=False).encode("utf-8"),
            file_name=f"{selected_seg.lower().replace(' ', '_')}_audience.csv",
            mime="text/csv"
        )

with tab2:
    st.subheader("Win-Back Campaign Financial Simulator")
    st.markdown("Simulate the net profit impact of targeting **At-Risk High Value** and **Hibernating** customers with an automated WhatsApp/Email offer.")
    
    s_col1, s_col2, s_col3 = st.columns(3)
    target_group = s_col1.selectbox("Target Segment", ["At-Risk High Value", "Hibernating / Lost", "Promising Newcomers"])
    conv_rate = s_col2.slider("Campaign Conversion Rate (%)", 2, 30, 12)
    discount_pct = s_col3.slider("Incentive Discount Offered (%)", 5, 30, 15)

    target_pool = df[df["segment"] == target_group]
    recovered_users = int(len(target_pool) * (conv_rate / 100))
    gross_recovered = recovered_users * target_pool["base_monetary"].mean()
    net_recovered = gross_recovered * (1 - discount_pct / 100)

    r1, r2, r3 = st.columns(3)
    r1.metric("Targeted Customers", f"{len(target_pool):,}")
    r2.metric("Reactivated Buyers", f"{recovered_users:,}")
    r3.metric("Net Recovered Revenue (After Discount)", f"₹{net_recovered:,.0f}")

with tab3:
    st.subheader("Monthly Cohort Repeat Purchase Rate (%)")
    fig_heat = px.imshow(
        cohorts,
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale="Blues",
        labels=dict(x="Months Since First Purchase", y="Acquisition Cohort", color="Retention %")
    )
    st.plotly_chart(fig_heat, use_container_width=True)
