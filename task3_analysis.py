import pandas as pd
import numpy as np
import os

# -----------------------------
# STEP 1 — LOAD AND EXPLORE
# -----------------------------

file_path = "data/trends_clean.csv"

# Check if file exists
if not os.path.exists(file_path):
    print("File not found. Please run Task 2 first.")
    exit()

# Load CSV
df = pd.read_csv(file_path)

print(f"Loaded data: {df.shape}")

# First 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Average score and comments (using Pandas)
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {int(avg_score)}")
print(f"Average comments: {int(avg_comments)}")


# -----------------------------
# STEP 2 — NUMPY ANALYSIS
# -----------------------------

print("\n--- NumPy Stats ---")

scores = df["score"].values
comments = df["num_comments"].values

# NumPy calculations
mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)

max_score = np.max(scores)
min_score = np.min(scores)

print(f"Mean score   : {int(mean_score)}")
print(f"Median score : {int(median_score)}")
print(f"Std deviation: {int(std_score)}")
print(f"Max score    : {int(max_score)}")
print(f"Min score    : {int(min_score)}")

# Category with most stories
category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_count = category_counts.max()

print(f"\nMost stories in: {top_category} ({top_count} stories)")

# Story with most comments
max_comment_index = np.argmax(comments)
top_story_title = df.iloc[max_comment_index]["title"]
top_story_comments = comments[max_comment_index]

print(f"\nMost commented story: \"{top_story_title}\" — {top_story_comments} comments")


# -----------------------------
# STEP 3 — ADD NEW COLUMNS
# -----------------------------

# Engagement = num_comments / (score + 1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = score > average score
df["is_popular"] = df["score"] > avg_score


# -----------------------------
# STEP 4 — SAVE RESULT
# -----------------------------

output_file = "data/trends_analysed.csv"

df.to_csv(output_file, index=False)

print(f"\nSaved to {output_file}")