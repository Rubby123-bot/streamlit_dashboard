# streamlit_dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px

# ===================== LOAD DATA =====================
file_path = "forecaste_data.csv"
df = pd.read_csv(file_path)

# Clean column names
df.columns = [col.strip().upper() for col in df.columns]

# Convert date column
if 'FORECASTED DATE' in df.columns:
    df['FORECASTED DATE'] = pd.to_datetime(df['FORECASTED DATE'], dayfirst=True, errors='coerce')

# ===================== STREAMLIT APP =====================
st.set_page_config(page_title="Procurement Forecast Dashboard", layout="wide")

# Background color styling
st.markdown(
    """
    <style>
    body {
        background-color: #f4f6f8;
        font-family: Arial;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("📊 Procurement Forecast Dashboard")

# ===================== FILTERS =====================
col1, col2, col3 = st.columns(3)

with col1:
    selected_suppliers = st.multiselect(
        "Filter by Supplier",
        options=df['SUPPLIER'].dropna().unique()
    )

with col2:
    selected_materials = st.multiselect(
        "Filter by Material",
        options=df['MATERIAL'].dropna().unique()
    )

with col3:
    search_text = st.text_input("Search by Material Description")

# ===================== FILTERING LOGIC =====================
filtered_df = df.copy()

if selected_suppliers:
    filtered_df = filtered_df[filtered_df['SUPPLIER'].isin(selected_suppliers)]

if selected_materials:
    filtered_df = filtered_df[filtered_df['MATERIAL'].isin(selected_materials)]

if search_text:
    if 'MATERIAL DISCRIPTION' in filtered_df.columns:
        filtered_df = filtered_df[
            filtered_df['MATERIAL DISCRIPTION'].str.contains(search_text, case=False, na=False)
        ]

# ===================== CHARTS =====================
col_chart1, col_chart2, col_chart3 = st.columns(3)

with col_chart1:
    st.subheader("Forecast Trend")
    if not filtered_df.empty and 'FORECASTED DATE' in filtered_df.columns:
        fig_line = px.line(
            filtered_df,
            x='FORECASTED DATE',
            y='FORECASTED QUANTITY',
            color='SUPPLIER'
        )
        st.plotly_chart(fig_line, use_container_width=True)

with col_chart2:
    st.subheader("Forecast by Material")
    if not filtered_df.empty:
        fig_bar = px.bar(
            filtered_df,
            x='MATERIAL',
            y='FORECASTED QUANTITY',
            color='SUPPLIER'
        )
        st.plotly_chart(fig_bar, use_container_width=True)

with col_chart3:
    st.subheader("Supplier Share")
    if not filtered_df.empty:
        fig_pie = px.pie(
            filtered_df,
            names='SUPPLIER',
            values='FORECASTED QUANTITY'
        )
        st.plotly_chart(fig_pie, use_container_width=True)

# ===================== DATA TABLE =====================
st.subheader("Filtered Data Table")
st.dataframe(filtered_df)

