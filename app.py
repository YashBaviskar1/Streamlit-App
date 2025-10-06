import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- App Title ---
st.title("Simple Streamlit Demo")

# --- Sidebar Inputs ---
st.sidebar.header("User Input")
num_rows = st.sidebar.slider("Number of rows", 5, 50, 10)
num_cols = st.sidebar.slider("Number of columns", 2, 10, 3)

# --- Generate Random Data ---
data = np.random.randn(num_rows, num_cols)
columns = [f"Col {i+1}" for i in range(num_cols)]
df = pd.DataFrame(data, columns=columns)

# --- Show DataFrame ---
st.subheader("Random Data Table")
st.dataframe(df)

# --- Plot Data ---
st.subheader("Simple Line Plot")
for col in df.columns:
    st.line_chart(df[col])

# --- Plot with Matplotlib ---
st.subheader("Matplotlib Histogram of first column")
fig, ax = plt.subplots()
ax.hist(df[df.columns[0]], bins=10, color='skyblue', edgecolor='black')
st.pyplot(fig)

st.success("Everything is working!" )
