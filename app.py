import streamlit as st
import pandas as pd

df = pd.read_csv("metadata_cleaned.csv", low_memory=False)

st.title("COVID-19 Research Dashboard")
st.write("This is a simple interactive app to explore the dataset.")

# Show a sample of the data
st.subheader("Sample Data")
st.dataframe(df.head())

# Add a dropdown to select a column
column = st.selectbox("Choose a column to explore:", df.columns)

# Show value counts for the selected column
st.subheader(f"Value counts for `{column}`")
st.write(df[column].value_counts().head(20))

# Plot a simple chart (if numeric column)
if pd.api.types.is_numeric_dtype(df[column]):
    st.subheader(f"Distribution of `{column}`")
    st.bar_chart(df[column].dropna())
