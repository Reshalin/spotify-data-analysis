
import pandas as pd
from pathlib import Path

# Find the project folder
project_path = Path(__file__).resolve().parent.parent

# Load Spotify dataset
file_path = project_path / "data" / "raw" / "spotify_tracks.csv"

df = pd.read_csv(file_path)

# Display first 5 songs
print("\nFIRST 5 SONGS:")
print(df.head())

# Display dataset information
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display dataset details
print("\nDATASET INFORMATION:")
df.info()
