import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# 1. Page Configuration
st.set_page_config(page_title="Sales & Revenue Dashboard", layout="wide")
st.title("📊 Sales & Revenue Analysis Dashboard")
st.markdown("Interact with the filters on the left to analyze real-time sales performance.")

# 2. Mock Data Generation (Replace this with your actual database/CSV load)
@st.cache_data
def load_data():
    np.random.seed(42)
    dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")
    categories = ["Electronics", "Clothing", "Home & Kitchen", "Books"]
    regions = ["North", "South", "East", "West"]
    
    data = {
        "Date": np.random.choice(dates, size=1000),
        "Category": np.random.choice(categories, size=1000),
        "Region": np.random.choice(regions, size=1000),
        "Sales_Volume": np.random.randint(1, 10, size=1000),
        "Unit_Price": np.random.uniform(10.0, 500.0, size=1000)
    }
    df = pd.DataFrame(data)
    df["Revenue"] = df["Sales_Volume"] * df["Unit_Price"]
    df["Month"] = df["Date"].dt.strftime("%Y-%m")
    return df.sort_values("Date")

df = load_data()

# 3. Sidebar Filters
st.sidebar.header("Filter Options")
selected_region = st.sidebar.multiselect("Select Region", options=df["Region"].unique(), default=df["Region"].unique())
selected_category = st.sidebar.multiselect("Select Category", options=df["Category"].unique(), default=df["Category"].unique())

# Filter the dataframe based on selections
filtered_df = df[(df["Region"].isin(selected_region)) & (df["Category"].isin(selected_category))]

# 4. Key Performance Indicators (KPIs)
total_revenue = filtered_df["Revenue"].sum()
total_units = filtered_df["Sales_Volume"].sum()
avg_order_value = filtered_df["Revenue"].mean() if not filtered_df.empty else 0

kpi1, kpi2, kpi3 = st.columns(3)
with kpi1:
    st.metric(label="💰 Total Revenue", value=f"${total_revenue:,.2f}")
with kpi2:
    st.metric(label="📦 Units Sold", value=f"{total_units:,}")
with kpi3:
    st.metric(label="📈 Avg Order Value", value=f"${avg_order_value:,.2f}")

st.markdown("---")

# 5. Visualizations
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Monthly Revenue Trend")
    monthly_sales = filtered_df.groupby("Month")["Revenue"].sum().reset_index()
    fig_trend = px.line(monthly_sales, x="Month", y="Revenue", 
                        labels={"Revenue": "Revenue ($)"},
                        markers=True, template="plotly_white")
    st.plotly_chart(fig_trend, use_container_width=True)

with chart_col2:
    st.subheader("Revenue by Product Category")
    category_sales = filtered_df.groupby("Category")["Revenue"].sum().reset_index()
    fig_pie = px.pie(category_sales, values="Revenue", names="Category", 
                     hole=0.4, template="plotly_white")
    st.plotly_chart(fig_pie, use_container_width=True)

# Secondary row of charts
chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    st.subheader("Regional Performance (Sales Volume)")
    region_sales = filtered_df.groupby("Region")["Sales_Volume"].sum().reset_index()
    fig_bar = px.bar(region_sales, x="Region", y="Sales_Volume", 
                     color="Region", labels={"Sales_Volume": "Units Sold"},
                     template="plotly_white")
    st.plotly_chart(fig_bar, use_container_width=True)

with chart_col4:
    st.subheader("Recent Transactions Data")
    st.dataframe(filtered_df[["Date", "Category", "Region", "Sales_Volume", "Revenue"]].tail(100), height=300)