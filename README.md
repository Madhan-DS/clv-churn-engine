# Predictive CLV & Churn Intervention Engine

A production-ready Marketing Science pipeline that transforms raw e-commerce transaction logs into **12-month Customer Lifetime Value (CLV) forecasts**, **real-time churn probabilities**, and **ready-to-sync retention audiences** for Meta Ads, Klaviyo, and WhatsApp CRM.

**[Live Interactive Demo](#)** *(Replace `#` with your Streamlit Community Cloud URL)*

---

## The Business Problem
Most D2C and e-commerce brands bleed marketing margin in two ways:
1. **Over-discounting loyal buyers** who would have purchased at full price.
2. **Wasting paid retargeting spend** on churned users while high-value VIPs silently slip away.

This engine replaces backward-looking spreadsheets with probabilistic customer modeling so growth teams can allocate retention budgets where they generate net-positive ROI.

---

## Core Capabilities
* **Probabilistic CLV & Churn Scoring (`BG/NBD` + `Gamma-Gamma`):** Predicts individual customer purchase frequency, expected order value, and `Probability Alive` over a 12-month horizon in non-contractual retail settings.
* **Actionable 5-Tier Segmentation:** Automatically classifies customers into **VIP Champions**, **Loyal Core**, **Promising Newcomers**, **At-Risk High Value**, and **Hibernating / Lost**.
* **1-Click CRM Audience Export:** Download segmented CSV lists ready for immediate upload into Meta Custom Audiences (for lookalike modeling or ad exclusion) and email/WhatsApp win-back flows.
* **Retention ROI Simulator:** Interactive financial calculator estimating net recovered revenue after accounting for campaign conversion rates and discount costs.
* **Monthly Cohort Retention Matrix:** Visualizes repeat purchase decay across acquisition cohorts to benchmark retention health.

---

## Tech Stack
* **Data Engineering & ETL:** DuckDB, SQL, Pandas
* **Statistical Modeling:** `lifetimes` (Beta-Geometric/Negative Binomial Distribution & Gamma-Gamma models)
* **Interactive Application:** Streamlit, Plotly

---

## Repository Structure
```text
├── app.py                  # Interactive Streamlit executive dashboard & ROI simulator
├── scored_customers.csv    # Customer-level CLV, Probability Alive, and segment assignments
├── cohort_retention.csv    # Monthly cohort repeat-purchase retention matrix
└── requirements.txt        # Python dependencies
```

---

## Want This Deployed on Your Store's Data?
We help D2C brands and growth teams plug this engine directly into their Shopify, WooCommerce, or BigQuery data warehouse within **10 days**.
* **Book a 15-Minute Retention Audit:** [Insert Your Calendly / LinkedIn / Email Link]
