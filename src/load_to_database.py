
import pandas as pd
import sqlite3
from pathlib import Path

# Find the project folder
project_path = Path(__file__).resolve().parent.parent

# Read cleaned Spotify dataset
csv_file = (
    project_path / "data" / "processed"
    / "spotify_tracks_cleaned.csv"
)

df = pd.read_csv(csv_file)

# Create database folder
database_folder = project_path / "data" / "database"
database_folder.mkdir(parents=True, exist_ok=True)

# Create SQLite database
database_file = database_folder / "spotify.db"

connection = sqlite3.connect(database_file)

try:
    # Load data into SQLite table
    df.to_sql(
        "spotify_tracks",
        connection,
        if_exists="replace",
        index=False
    )

    print("DATA SUCCESSFULLY LOADED INTO SQLITE!")

    # Query 1: Count total songs
    query1 = """
    SELECT COUNT(*) AS total_songs
    FROM spotify_tracks;
    """

    total_songs = pd.read_sql_query(query1, connection)

    print("\nTOTAL SONGS:")
    print(total_songs)

    # Query 2: Find top 10 popular songs
    query2 = """
    SELECT track_name, artists, popularity
    FROM spotify_tracks
    ORDER BY popularity DESC
    LIMIT 10;
    """

    top_songs = pd.read_sql_query(query2, connection)

    print("\nTOP 10 POPULAR SONGS:")
    print(top_songs.to_string(index=False))

    # Query 3: Calculate average popularity
    query3 = """
    SELECT AVG(popularity) AS average_popularity
    FROM spotify_tracks;
    """

    average = pd.read_sql_query(query3, connection)

    print("\nAVERAGE POPULARITY:")
    print(average)

finally:
    connection.close()

print("\nDATABASE CONNECTION CLOSED!")
print("Database saved at:", database_file)
