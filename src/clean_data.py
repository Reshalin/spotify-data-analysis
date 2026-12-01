
import pandas as pd
from pathlib import Path

# Get project folder location
project_path = Path(__file__).resolve().parent.parent

# Read original Spotify dataset
input_file = project_path / "data" / "raw" / "spotify_tracks.csv"

df = pd.read_csv(input_file)

print("ORIGINAL DATASET")
print("Rows and columns:", df.shape)

# Check missing values
print("\nMISSING VALUES BEFORE CLEANING:")
print(df.isnull().sum())

# Remove exact duplicate rows
df = df.drop_duplicates()

# Remove rows with missing song or artist names
df = df.dropna(subset=["track_name", "artists"])

# Fill missing numerical values with column median
numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Fill missing text values
text_columns = df.select_dtypes(include="object").columns

for column in text_columns:
    df[column] = df[column].fillna("Unknown")
    df[column] = df[column].str.strip()

# Save cleaned dataset
output_folder = project_path / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "spotify_tracks_cleaned.csv"

df.to_csv(output_file, index=False)

# Display cleaning results
print("\nCLEANING COMPLETED!")
print("Cleaned dataset shape:", df.shape)
print("Remaining missing values:", df.isnull().sum().sum())
print("Saved file:", output_file)
