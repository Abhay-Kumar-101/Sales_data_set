
import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Sales Data Analysis", layout="wide")

# Title
st.title("Sales Data Analysis Dashboard")

# Read Dataset
df = pd.read_csv("dataset/sales_data.csv")

# Complete Dataset
st.header("Complete Dataset")
st.dataframe(df)

# Shape
st.header("Dataset Shape")

col1, col2 = st.columns(2)

col1.metric("Total Rows", df.shape[0])
col2.metric("Total Columns", df.shape[1])

# Head
st.header("First 5 Rows")
st.dataframe(df.head())

# Tail
st.header("Last 5 Rows")
st.dataframe(df.tail())

# Describe
st.header("Statistical Description")
st.dataframe(df.describe())

# Null Values
st.header("Missing Values")
st.dataframe(df.isnull().sum())

st.metric("Total Missing Values", df.isnull().sum().sum())

# Dataset Information
st.header("Dataset Information")

info = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str),
    "Non-Null Values": df.notnull().sum().values
})

st.dataframe(info)
