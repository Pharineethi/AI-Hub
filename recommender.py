import requests
import pandas as pd
import os

OMDB_API_KEY = "196d2326"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "movies.csv")

try:
    movies_df = pd.read_csv(CSV_PATH)
except Exception:
    movies_df = pd.DataFrame(columns=["movieId", "title", "genres"])


def recommend(movie_name):
    url = f"http://www.omdbapi.com/?s={requests.utils.quote(movie_name)}&apikey={OMDB_API_KEY}&type=movie"
    response = requests.get(url).json()

    results = []

    if response.get("Search"):
        for movie in response["Search"][:6]:
            imdb_id = movie.get("imdbID")
            detail = requests.get(f"http://www.omdbapi.com/?i={imdb_id}&apikey={OMDB_API_KEY}").json()
            results.append({
                "title": detail.get("Title", movie["Title"]),
                "poster": movie.get("Poster", ""),
                "year": detail.get("Year", "N/A"),
                "rating": detail.get("imdbRating", "N/A"),
                "genre": detail.get("Genre", "N/A"),
                "plot": detail.get("Plot", "N/A"),
                "imdb_id": imdb_id,
            })

    return results


def suggest_titles(query):
    query_lower = query.lower()
    matches = movies_df[movies_df["title"].str.lower().str.contains(query_lower, na=False)]
    return matches["title"].head(6).tolist()


def local_recommendations(genre_str):
    if not genre_str or movies_df.empty:
        return []
    primary_genre = genre_str.split(",")[0].strip()
    mask = movies_df["genres"].str.contains(primary_genre, case=False, na=False)
    return movies_df[mask].sample(frac=1).head(6)["title"].tolist()