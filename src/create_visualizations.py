
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Find project folder
project_path = Path(__file__).resolve().parent.parent

# Load cleaned Spotify dataset
file_path = project_path / "data" / "processed" / "spotify_tracks_cleaned.csv"

df = pd.read_csv(file_path)

# Create output folder
output_folder = project_path / "visualizations"
output_folder.mkdir(parents=True, exist_ok=True)


# GRAPH 1: Top 10 Popular Songs

top_songs = df.nlargest(10, "popularity").copy()

top_songs["song_label"] = (
    top_songs["track_name"].astype(str)
    + " - "
    + top_songs["artists"].astype(str)
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_songs["song_label"],
    top_songs["popularity"]
)

plt.xlabel("Popularity Score")
plt.ylabel("Songs")
plt.title("Top 10 Most Popular Spotify Songs")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(output_folder / "top_10_songs.png", dpi=300)
plt.close()


# GRAPH 2: Top 10 Artists

top_artists = df["artists"].value_counts().head(10)

plt.figure(figsize=(12, 7))

plt.barh(top_artists.index, top_artists.values)

plt.xlabel("Number of Tracks")
plt.ylabel("Artists")
plt.title("Top 10 Artists by Number of Tracks")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(output_folder / "top_10_artists.png", dpi=300)
plt.close()


# GRAPH 3: Popularity Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["popularity"],
    bins=20,
    edgecolor="black"
)

plt.xlabel("Popularity Score")
plt.ylabel("Number of Songs")
plt.title("Spotify Song Popularity Distribution")
plt.tight_layout()

plt.savefig(output_folder / "popularity_distribution.png", dpi=300)
plt.close()


# GRAPH 4: Danceability vs Energy

sample_data = df.sample(
    n=min(3000, len(df)),
    random_state=42
)

plt.figure(figsize=(10, 6))

plt.scatter(
    sample_data["danceability"],
    sample_data["energy"],
    alpha=0.4
)

plt.xlabel("Danceability")
plt.ylabel("Energy")
plt.title("Danceability vs Energy in Spotify Songs")
plt.tight_layout()

plt.savefig(output_folder / "danceability_vs_energy.png", dpi=300)
plt.close()


print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
print("Saved graphs inside:", output_folder)
