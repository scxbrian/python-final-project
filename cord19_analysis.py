# ------------------------------
# Part 1: Data Loading & Basic Exploration
# ------------------------------

import pandas as pd

# Load dataset (make sure metadata.csv is in the same folder as this script)
df = pd.read_csv("metadata.csv")

# 1. Show shape
print("Shape of dataset (rows, columns):", df.shape)

# 2. Show info
print("\nDataset info:")
print(df.info())

# 3. Preview first 5 rows
print("\nPreview of dataset:")
print(df.head())

# 4. Missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# 5. Summary statistics
print("\nSummary statistics (numeric columns):")
print(df.describe())
# ------------------------------
# Part 2: Data Cleaning & Preparation
# ------------------------------

# Drop columns with too many missing values (example: if > 80% missing)
threshold = len(df) * 0.8
df_cleaned = df.dropna(axis=1, thresh=threshold)

# Drop rows where title or publish_time is missing
df_cleaned = df_cleaned.dropna(subset=["title", "publish_time"])

# Convert publish_time to datetime
df_cleaned["publish_time"] = pd.to_datetime(df_cleaned["publish_time"], errors="coerce")

# Extract publication year
df_cleaned["year"] = df_cleaned["publish_time"].dt.year

# Add abstract word count (if abstract column exists)
if "abstract" in df_cleaned.columns:
    df_cleaned["abstract_word_count"] = df_cleaned["abstract"].fillna("").apply(lambda x: len(x.split()))

print("\nAfter cleaning, dataset shape:", df_cleaned.shape)
print(df_cleaned.head())
# ------------------------------
# Part 3: Data Analysis & Visualization
# ------------------------------

import matplotlib.pyplot as plt

# 1. Publications per year
year_counts = df_cleaned["year"].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# 2. Top publishing journals
if "journal" in df_cleaned.columns:
    top_journals = df_cleaned["journal"].value_counts().head(10)
    top_journals.plot(kind="bar")
    plt.title("Top 10 Journals")
    plt.ylabel("Number of Papers")
    plt.show()

# 3. Word frequency in titles
from collections import Counter
import re

all_titles = " ".join(df_cleaned["title"].dropna()).lower()
words = re.findall(r"\b[a-zA-Z]{4,}\b", all_titles)  # words with >=4 letters
word_freq = Counter(words).most_common(20)

# Plot top words
labels, values = zip(*word_freq)
plt.bar(labels, values)
plt.xticks(rotation=45, ha="right")
plt.title("Most Frequent Words in Titles")
plt.show()
