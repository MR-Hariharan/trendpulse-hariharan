import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# STEP 1 — LOAD DATA & SETUP
# -----------------------------

file_path = "data/trends_analysed.csv"

if not os.path.exists(file_path):
    print("File not found. Please run Task 3 first.")
    exit()

df = pd.read_csv(file_path)

# Create outputs folder
os.makedirs("outputs", exist_ok=True)


# -----------------------------
# HELPER FUNCTION
# -----------------------------

def shorten_title(title, max_len=50):
    """Shorten long titles for better readability in charts"""
    return title if len(title) <= max_len else title[:max_len] + "..."


# -----------------------------
# CHART 1 — TOP 10 STORIES
# -----------------------------

top10 = df.sort_values(by="score", ascending=False).head(10)

titles = [shorten_title(t) for t in top10["title"]]

plt.figure()
plt.barh(titles, top10["score"])
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.gca().invert_yaxis()  # Highest score on top

plt.tight_layout()
plt.savefig("outputs/chart1_top_stories.png")
plt.show()


# -----------------------------
# CHART 2 — STORIES PER CATEGORY
# -----------------------------

category_counts = df["category"].value_counts()

plt.figure()
plt.bar(category_counts.index, category_counts.values,
        color=["red", "blue", "green", "orange", "purple"])

plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")

plt.tight_layout()
plt.savefig("outputs/chart2_categories.png")
plt.show()


# -----------------------------
# CHART 3 — SCATTER PLOT
# -----------------------------

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.figure()
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
plt.scatter(popular["score"], popular["num_comments"], label="Popular")

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()

plt.tight_layout()
plt.savefig("outputs/chart3_scatter.png")
plt.show()


# -----------------------------
# BONUS — DASHBOARD
# -----------------------------

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1 inside dashboard
axes[0].barh(titles, top10["score"])
axes[0].set_title("Top 10 Stories")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

# Chart 2 inside dashboard
axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Stories per Category")
axes[1].set_xlabel("Category")

# Chart 3 inside dashboard
axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
axes[2].legend()

fig.suptitle("TrendPulse Dashboard")

plt.tight_layout()
plt.savefig("outputs/dashboard.png")
plt.show()

print("All charts saved in outputs/ folder.")