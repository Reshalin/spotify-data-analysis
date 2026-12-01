
# Spotify Music Data Analysis

## Project Overview

This project analyses Spotify music data using Python, Pandas, SQL, and data visualization techniques.

The main goal is to collect, clean, transform, store, and analyse music data to discover useful insights about songs and artists.

## Project Objectives

- Analyse the most popular Spotify songs.
- Identify artists with the highest number of tracks.
- Calculate average song popularity.
- Analyse danceability and energy.
- Store cleaned music data in an SQLite database.
- Create visualizations to understand music trends.

## Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Matplotlib
- Seaborn
- Requests
- Git and GitHub

## Dataset

Dataset: Spotify Tracks Dataset

Source:
https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset

The dataset contains song information such as:
- Track name
- Artist name
- Album name
- Popularity
- Danceability
- Energy
- Acousticness
- Duration
- Track genre

## Project Structure

spotify-data-analysis/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- database/
|
|-- src/
|   |-- load_data.py
|   |-- clean_data.py
|   |-- analyze_data.py
|   |-- create_visualizations.py
|   |-- load_to_database.py
|
|-- visualizations/
|   |-- top_10_songs.png
|   |-- top_10_artists.png
|   |-- popularity_distribution.png
|   |-- danceability_vs_energy.png
|
|-- README.md
|-- requirements.txt
|-- .gitignore

## Project Workflow

### 1. Data Collection
Downloaded the Spotify tracks dataset in CSV format.

### 2. Data Cleaning
Used Pandas to remove duplicate records and handle missing values.

### 3. Data Analysis
Analysed popular songs, artists, popularity, danceability, and energy.

### 4. Data Visualization
Created charts using Matplotlib.

### 5. Database Storage
Stored cleaned Spotify data in an SQLite database.

### 6. SQL Analysis
Used SQL queries to retrieve and analyse music information.

## Visualizations

### Top 10 Popular Songs
![Top Songs](visualizations/top_10_songs.png)

### Top 10 Artists
![Top Artists](visualizations/top_10_artists.png)

### Popularity Distribution
![Popularity](visualizations/popularity_distribution.png)

### Danceability vs Energy
![Danceability and Energy](visualizations/danceability_vs_energy.png)

## How to Run the Project

### Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### Step 2: Navigate to the project

cd spotify-data-analysis

### Step 3: Create a virtual environment

python -m venv .venv

### Step 4: Activate the environment

Windows:

.venv\Scripts\activate

### Step 5: Install dependencies

pip install -r requirements.txt

### Step 6: Download the dataset

Download dataset.csv from the dataset source above.

Rename it to spotify_tracks.csv and place it inside:

data/raw/

### Step 7: Run the Python programs

python src/load_data.py

python src/clean_data.py

python src/analyze_data.py

python src/create_visualizations.py

python src/load_to_database.py

## Skills Demonstrated

- Python Programming
- Data Cleaning
- Data Transformation
- Exploratory Data Analysis
- SQL Queries
- SQLite Database Management
- Data Visualization
- GitHub Project Management

## Author

Created as a Data Engineering learning project.
