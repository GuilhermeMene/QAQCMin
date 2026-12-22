"""
Overview page
"""

import os
import requests
import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np


API_BASE_URL = os.environ.get("API_BASE_URL", "http://backend:8000")


def render():
    st.header("Overview")

    #Get data from backend TODO 
    # Reporting data:
        # Duplicate samples (passed and failed) - Pie chart
        # Standards samples (passed and failed) - Pie Chart 
        # Blank samples (passed and failed) - Pie Chart
        
        # Duplicate samples (passed and failed) - Bar Chart with historical data
        # Standards samples (passed and failed) - Bar Chart with historical data 
        # Blank samples (passed and failed) - Bar Chart with historical data
        
        # Duplicate samples (passed and failed) - by batch number - Bar Chart with historical data
        # Standards samples (passed and failed) - by batch number - Bar Chart with historical data 
        # Blank samples (passed and failed) - by batch number - Bar Chart with historical data

        # Sample size (1/2, 1/4 of drillcore)
        # Sample type - duplicate failed - by sample size (1/2, 1/4) - Pie Chart
        # Sample type - standard failed - by sample size (1/2, 1/4) - Pie Chart
        # Sample type - blank failed - by sample size (1/2, 1/4) - Pie Chart

        # Sample type (NQ, HQ, PQ) drillcore sample
        # Sample type - duplicate failed - Pie Chart 
        # Sample type - standard failed - Pie Chart 
        # Sample type - blank failed - Pie Chart 

        # Analyte type (Au, Ag, Ni, Cu, etc)
        # Analyte type - duplicate failed - Pie Chart
        # Analyte type - standard failed - Pie Chart 
        # Analyte type - blank failed - Pie Chart       


    """
    TEST ONLY
    """
    #Test for plots 

    #Metrics 
    st.subheader("Sample metrics - total samples")
    dup, std, blk = st.columns(3)
    dup.metric(label="Duplicate samples", value="48", delta="3")
    std.metric(label="Standard samples", value="70", delta="9")
    blk.metric(label="Blank samples", value="61", delta="5")

    st.divider()

    #PLots 
    st.subheader("Passed and failed samples")
    df = pd.DataFrame({
        "category": ["Passed", "Failed"],
        "Duplicates": [43, 5],
        "Standards": [67, 3],
        "Blanks": [56, 5],
    })

    color_map = {
        "Passed": "#2ca02c",  # Green
        "Failed": "#f70000",  # Orange    
    }
    
    cols = st.columns(3)
    
    for col, metric in zip(cols, ["Duplicates", "Standards", "Blanks"]):
        fig = px.pie(
            df,
            names="category",
            values=metric,
            color="category",
            color_discrete_map=color_map,
            title=metric.replace("_", " ").title(),
            hole=.5
        )
        fig.update_layout(margin=dict(l=10, r=10, t=40, b=10))
        with col:
            st.plotly_chart(fig, use_container_width=True)

    st.divider()
    #BarChart 

    # Define dates to distribute across
    dates = pd.date_range(start="2024-12-01", periods=40, freq="D")
    rng = np.random.default_rng(42)  # Seed for reproducibility
    
    # Distribute each total randomly across the dates
    rows = []
    for _, row in df.iterrows():
        category = row["category"]
        for sample_type in ["Duplicates", "Standards", "Blanks"]:
            total = int(row[sample_type])
            daily_counts = rng.multinomial(total, [1 / len(dates)] * len(dates))
            for date, count in zip(dates, daily_counts):
                rows.append({
                    "Date": date,
                    "Sample Type": sample_type,
                    "Category": category,
                    "Count": count,
                })
    
    df_historic = pd.DataFrame(rows)
    
    # Interactive controls
    col1, col2 = st.columns(2)
    with col1:
        num_days = st.slider("Number of days", min_value=1, max_value=20, value=7)
    with col2:
        barmode = st.radio("Bar mode", ["group", "stack"], horizontal=True)
    
    # Plot
    fig = px.bar(
        df_historic,
        x="Date",
        y="Count",
        color="Category",
        facet_col="Sample Type",
        barmode=barmode,
        color_discrete_map={"Passed": "#2ecc71", "Failed": "#e74c3c"},
    )
    
    fig.update_layout(xaxis_title="Date", yaxis_title="Number of Samples")
    fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))
    
    st.plotly_chart(fig, use_container_width=True)