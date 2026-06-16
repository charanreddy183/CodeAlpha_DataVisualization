"""
╔══════════════════════════════════════════════════════════════╗
║   CodeAlpha Internship — Task 3: Data Visualization          ║
║   Dataset : scraped_books.csv (from Task 1: Web Scraping)    ║
║   Output  : visualizations/*.png  (5 charts + 1 dashboard)   ║
╚══════════════════════════════════════════════════════════════╝

Requirements:
    pip install pandas matplotlib seaborn
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

INPUT_CSV = "scraped_books.csv"
OUT_DIR   = "visualizations"

sns.set_theme(style="whitegrid")
PALETTE = "viridis"

os.makedirs(OUT_DIR, exist_ok=True)


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


# ── Chart 1: Price distribution (histogram) ────────────────────────────────
def plot_price_distribution(df: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Price (£)"], bins=20, kde=True, color="#4C72B0")
    plt.title("Distribution of Book Prices", fontsize=14, fontweight="bold")
    plt.xlabel("Price (£)")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/1_price_distribution.png", dpi=150)
    plt.close()


# ── Chart 2: Average price by rating (bar chart) ───────────────────────────
def plot_price_by_rating(df: pd.DataFrame) -> None:
    avg_price = df.groupby("Rating (1-5)")["Price (£)"].mean().reset_index()
    plt.figure(figsize=(8, 5))
    sns.barplot(data=avg_price, x="Rating (1-5)", y="Price (£)",
                hue="Rating (1-5)", palette=PALETTE, legend=False)
    plt.title("Average Price by Star Rating", fontsize=14, fontweight="bold")
    plt.xlabel("Rating (stars)")
    plt.ylabel("Average Price (£)")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/2_avg_price_by_rating.png", dpi=150)
    plt.close()


# ── Chart 3: Rating distribution (count plot) ───────────────────────────────
def plot_rating_counts(df: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="Rating (1-5)", hue="Rating (1-5)",
                   palette=PALETTE, legend=False)
    plt.title("Number of Books per Rating", fontsize=14, fontweight="bold")
    plt.xlabel("Rating (stars)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/3_rating_counts.png", dpi=150)
    plt.close()


# ── Chart 4: Availability breakdown (pie chart) ─────────────────────────────
def plot_availability(df: pd.DataFrame) -> None:
    counts = df["Availability"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(counts, labels=counts.index, autopct="%1.1f%%",
            colors=sns.color_palette(PALETTE, len(counts)), startangle=90)
    plt.title("Book Availability Breakdown", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/4_availability_breakdown.png", dpi=150)
    plt.close()


# ── Chart 5: Price vs Rating (scatter/box) ──────────────────────────────────
def plot_price_vs_rating_box(df: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="Rating (1-5)", y="Price (£)",
                hue="Rating (1-5)", palette=PALETTE, legend=False)
    plt.title("Price Spread Across Ratings", fontsize=14, fontweight="bold")
    plt.xlabel("Rating (stars)")
    plt.ylabel("Price (£)")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/5_price_vs_rating_box.png", dpi=150)
    plt.close()


# ── Combined dashboard (all 5 in a grid) ────────────────────────────────────
def plot_dashboard(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    fig.suptitle("Books Dataset — Visual Dashboard", fontsize=18, fontweight="bold")

    sns.histplot(df["Price (£)"], bins=20, kde=True, ax=axes[0, 0], color="#4C72B0")
    axes[0, 0].set_title("Price Distribution")

    avg_price = df.groupby("Rating (1-5)")["Price (£)"].mean().reset_index()
    sns.barplot(data=avg_price, x="Rating (1-5)", y="Price (£)",
                hue="Rating (1-5)", palette=PALETTE, legend=False, ax=axes[0, 1])
    axes[0, 1].set_title("Avg Price by Rating")

    sns.countplot(data=df, x="Rating (1-5)", hue="Rating (1-5)",
                   palette=PALETTE, legend=False, ax=axes[0, 2])
    axes[0, 2].set_title("Rating Counts")

    counts = df["Availability"].value_counts()
    axes[1, 0].pie(counts, labels=counts.index, autopct="%1.1f%%",
                   colors=sns.color_palette(PALETTE, len(counts)))
    axes[1, 0].set_title("Availability")

    sns.boxplot(data=df, x="Rating (1-5)", y="Price (£)",
                hue="Rating (1-5)", palette=PALETTE, legend=False, ax=axes[1, 1])
    axes[1, 1].set_title("Price Spread by Rating")

    top10 = df.nlargest(10, "Price (£)")
    sns.barplot(data=top10, y="Title", x="Price (£)",
                hue="Title", palette=PALETTE, legend=False, ax=axes[1, 2])
    axes[1, 2].set_title("Top 10 Most Expensive Books")
    axes[1, 2].set_ylabel("")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(f"{OUT_DIR}/0_full_dashboard.png", dpi=150)
    plt.close()


# ── Entry point ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("  CodeAlpha | Task 3 — Data Visualization")
    print("=" * 60)

    df = load_data(INPUT_CSV)
    print(f"\nLoaded {len(df)} records from '{INPUT_CSV}'")

    print("\nGenerating charts...")
    plot_price_distribution(df)
    print("  ✔ 1. Price distribution histogram")
    plot_price_by_rating(df)
    print("  ✔ 2. Average price by rating bar chart")
    plot_rating_counts(df)
    print("  ✔ 3. Rating count plot")
    plot_availability(df)
    print("  ✔ 4. Availability pie chart")
    plot_price_vs_rating_box(df)
    print("  ✔ 5. Price vs rating boxplot")
    plot_dashboard(df)
    print("  ✔ 0. Combined dashboard")

    print(f"\nAll charts saved to '{OUT_DIR}/' folder.")
    print("=" * 60)
