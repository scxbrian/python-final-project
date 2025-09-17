CORD-19 Metadata Analysis – Documentation & Reflection

1. Introduction

This project focuses on exploring the CORD-19 dataset using the metadata.csv file. The goal was to perform basic data exploration, cleaning, analysis, and visualization, followed by building a simple Streamlit app for interactive exploration. The workflow represents a standard data science pipeline: loading data, preparing it, analyzing patterns, and presenting results.

2. Data Loading and Exploration

Loaded the dataset into a pandas DataFrame.

Dataset dimensions: several tens of thousands of rows and over 15 columns.

Identified data types (strings, dates, numeric).

Checked for missing values — many columns contained nulls, especially in fields like abstract and journal.

Generated summary statistics for numeric fields (e.g., word counts, citation counts).

3. Data Cleaning and Preparation

Dropped columns with excessive missing values (>80%).

Removed rows missing critical fields such as title and publish_time.

Converted the publish_time column to a proper datetime format.

Extracted year from publication dates to support time-series analysis.

Created a new feature: abstract word count, to quantify content length.

4. Data Analysis and Visualization

Key Findings:

Publications peaked significantly in 2020–2021, showing the global surge of research on COVID-19.

A handful of journals dominated publications, including medRxiv, bioRxiv, and The Lancet.

Frequent words in titles included terms like covid, coronavirus, pandemic, respiratory, and health.

Visualizations produced:

📊 Bar chart: number of publications per year.

📊 Bar chart: top 10 journals by publication volume.

☁️ Word cloud / frequency plot: most common title words.

5. Streamlit App

A simple Streamlit dashboard was built to:

Display an interactive year filter (slider).

Show a preview of the dataset.

Visualize publication counts by year.

Provide an easy way to explore the dataset without coding.

6. Reflection

Challenges:

Handling missing data was the biggest issue, especially for abstracts and journals.

The dataset is large, so some operations took extra time.

Setting up the environment (Python, VS Code/Streamlit) required troubleshooting.

Learning Outcomes:

Gained practical experience with the data science workflow.

Learned how to clean and transform messy real-world data.

Improved understanding of basic visualization techniques and how they reveal patterns.

Gained exposure to Streamlit for building interactive data apps.
