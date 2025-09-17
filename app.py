# ------------------------------
# Part 4: Streamlit Application
# ------------------------------

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("metadata.csv")
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Interactive year range slider
year_min, year_max = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select year range", year_min, year_max, (year_min, year_max))

# Filter data by year
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.write("Number of papers in range:", filtered.shape[0])
st.write(filtered.head())

# Plot publications per year
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications by Year")
st.pyplot(fig)
