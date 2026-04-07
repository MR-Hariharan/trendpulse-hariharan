import pandas as pd
import os
import glob

# -----------------------------
# STEP 1 — LOAD JSON FILE
# -----------------------------

# Find latest JSON file automatically (avoids hardcoding date)
json_files = glob.glob("data/trends_*.json")

if not json_files:
    print("No JSON file found in data/ folder.")
    exit()

latest_file = max(json_files, key=os.path.getctime)

# Load into DataFrame
df = pd.read_json(latest_file)

print(f"Loaded {len(df)} stories from {latest_file}")

# -----------------------------
# STEP 2 — CLEAN THE DATA
# -----------------------------

# 1. Remove duplicates based on post_id
df = df.drop_duplicates(subset=["post_id"])
print(f"After removing duplicates: {len(df)}")

# 2. Remove rows with missing critical fields
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# 3. Fix data types
# Convert score and num_comments to integers safely
df["score"] = pd.to_numeric(df["score"], errors="coerce").fillna(0).astype(int)
df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce").fillna(0).astype(int)

# 4. Remove low-quality stories (score < 5)
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# 5. Strip whitespace from title
df["title"] = df["title"].str.strip()

# -----------------------------
# STEP 3 — SAVE CLEAN DATA
# -----------------------------

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

output_file = "data/trends_clean.csv"

df.to_csv(output_file, index=False)

print(f"\nSaved {len(df)} rows to {output_file}")

# -----------------------------
# SUMMARY — STORIES PER CATEGORY
# -----------------------------

print("\nStories per category:")
category_counts = df["category"].value_counts()

for category, count in category_counts.items():
    print(f"  {category:<15} {count}")