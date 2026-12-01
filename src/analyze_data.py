
import pandas as pd
from pathlib import Path

# Get project folder location
project_path = Path(__file__).resolve().parent.parent

# Load cleaned Spotify dataset
file_path = project_path / "data" / "processed" / "spotify_tracks_cleaned.csv"

df = pd.read_csv(file_path)

print("========== SPOTIFY MUSIC ANALYSIS ==========")

# 1. Top 10 most popular songs
print("\n1. TOP 10 MOST POPULAR SONGS")

top_songs = df.sort_values(
    by="popularity",
    ascending=False
)[["track_name", "artists", "popularity"]].head(10)

print(top_songs.to_string(index=False))

# 2. Top 10 artists by number of tracks
print("\n2. TOP 10 ARTISTS BY NUMBER OF TRACKS")

top_artists = (
    df.groupby("artists")
    .agg(
        total_tracks=("track_name", "count"),
        average_popularity=("popularity", "mean")
    )
    .sort_values(by="total_tracks", ascending=False)
    .head(10)
)

print(top_artists.to_string())

# 3. Average song popularity
print("\n3. AVERAGE SONG POPULARITY")

print(df["popularity"].mean())

# 4. Average danceability
print("\n4. AVERAGE DANCEABILITY")

print(df["danceability"].mean())

# 5. Average energy
print("\n5. AVERAGE ENERGY")

print(df["energy"].mean())

# Save analysis results
output_folder = project_path / "data" / "processed"

top_songs.to_csv(
    output_folder / "top_10_songs.csv",
    index=False
)

top_artists.to_csv(
    output_folder / "top_10_artists.csv"
)

print("\n========== ANALYSIS COMPLETED ==========")
print("Analysis files saved successfully!")

