import os

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")

COLORS = {"Profit": "#4a90d9", "Loss": "#d9534f"}


@st.cache_data
def load_data():
    return pd.read_csv(
        "data/superstore_clean.csv",
        parse_dates=["Order Date", "Ship Date"],
        dtype={"Postal Code": str},
    )


df = load_data()

st.title("📊 Sales Analytics Dashboard")
st.caption("Superstore sales data, 2014-2017")

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
years = sorted(df["Year"].unique().tolist())
regions = sorted(df["Region"].unique().tolist())
categories = sorted(df["Category"].unique().tolist())

sel_years = st.sidebar.multiselect("Year", years, default=years)
sel_regions = st.sidebar.multiselect("Region", regions, default=regions)
sel_categories = st.sidebar.multiselect("Category", categories, default=categories)

data = df[
    df["Year"].isin(sel_years)
    & df["Region"].isin(sel_regions)
    & df["Category"].isin(sel_categories)
]

if data.empty:
    st.warning("No data for these filters. Select at least one option in each filter.")
    st.stop()

# ---------- KPI cards ----------
total_sales = data["Sales"].sum()
total_profit = data["Profit"].sum()
total_orders = data["Order ID"].nunique()
margin = total_profit / total_sales * 100

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales", f"${total_sales:,.0f}")
k2.metric("Total Profit", f"${total_profit:,.0f}")
k3.metric("Orders", f"{total_orders:,}")
k4.metric("Profit Margin", f"{margin:.1f}%")

# ---------- Monthly trend ----------
st.subheader("Monthly Sales and Profit Trend")
monthly = data.groupby("Year-Month")[["Sales", "Profit"]].sum().reset_index()
fig = px.line(monthly, x="Year-Month", y=["Sales", "Profit"], markers=True)
fig.update_layout(xaxis_title="Month", yaxis_title="Amount ($)", legend_title="")
st.plotly_chart(fig)

# ---------- Region and sub-category ----------
left, right = st.columns(2)

with left:
    st.subheader("Sales and Profit by Region")
    region = data.groupby("Region")[["Sales", "Profit"]].sum().reset_index()
    fig = px.bar(region, x="Region", y=["Sales", "Profit"], barmode="group")
    fig.update_layout(yaxis_title="Amount ($)", legend_title="")
    st.plotly_chart(fig)

with right:
    st.subheader("Profit by Sub-Category")
    sub = data.groupby("Sub-Category")["Profit"].sum().reset_index()
    sub["Result"] = sub["Profit"].apply(lambda v: "Profit" if v >= 0 else "Loss")
    fig = px.bar(
        sub.sort_values("Profit"),
        x="Profit",
        y="Sub-Category",
        orientation="h",
        color="Result",
        color_discrete_map=COLORS,
    )
    fig.update_layout(legend_title="")
    st.plotly_chart(fig)

# ---------- Products and discounts ----------
left, right = st.columns(2)

with left:
    st.subheader("Top 10 Products by Sales")
    top = data.groupby("Product Name")["Sales"].sum().nlargest(10).reset_index()
    fig = px.bar(top, x="Sales", y="Product Name", orientation="h")
    fig.update_layout(yaxis={"categoryorder": "total ascending", "title": None})
    st.plotly_chart(fig)

with right:
    st.subheader("Average Profit by Discount Level")
    order = ["0%", "1-10%", "11-20%", "21-30%", "31-50%", "51-80%"]
    temp = data.copy()
    temp["Band"] = pd.cut(
        temp["Discount"],
        bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 0.8],
        labels=order,
    ).astype(str)
    disc = temp.groupby("Band")["Profit"].mean().reindex(order).dropna().reset_index()
    disc["Result"] = disc["Profit"].apply(lambda v: "Profit" if v >= 0 else "Loss")
    fig = px.bar(
        disc,
        x="Band",
        y="Profit",
        color="Result",
        color_discrete_map=COLORS,
        category_orders={"Band": order},
    )
    fig.update_layout(xaxis_title="Discount", legend_title="")
    fig.update_xaxes(type="category")
    st.plotly_chart(fig)
    

# ---------- Downloads ----------
st.sidebar.markdown("---")
st.sidebar.download_button(
    "Download filtered data (CSV)",
    data.to_csv(index=False).encode("utf-8"),
    file_name="filtered_sales.csv",
    mime="text/csv",
)
if os.path.exists("reports/sales_report.xlsx"):
    with open("reports/sales_report.xlsx", "rb") as f:
        st.sidebar.download_button(
            "Download Excel report",
            f.read(),
            file_name="sales_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )