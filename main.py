import ast
import streamlit as st
import pandas as pd
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import requests
from dotenv import load_dotenv
import os

ps = PorterStemmer()
load_dotenv()
API_KEY = st.secrets.get("TMDB_API_KEY")
# Helper Functions
def extract_names(text):
    return [item["name"] for item in ast.literal_eval(text)]


def extract_top_cast(text, limit=3):
    return [item["name"] for item in ast.literal_eval(text)[:limit]]


def extract_director(text):
    for item in ast.literal_eval(text):
        if item["job"] == "Director":
            return [item["name"]]
    return []


def stem_text(text):
    return " ".join(ps.stem(word) for word in text.split())

# Data Preprocessing
def preprocess_data(movies_path, credits_path):
    movies = pd.read_csv(movies_path)
    credits = pd.read_csv(credits_path)

    movies = movies.merge(credits, on="title")

    movies = movies[
        ["movie_id", "title", "overview", "genres", "keywords", "cast", "crew"]
    ].dropna()

    movies["genres"] = movies["genres"].apply(extract_names)
    movies["keywords"] = movies["keywords"].apply(extract_names)
    movies["cast"] = movies["cast"].apply(extract_top_cast)
    movies["crew"] = movies["crew"].apply(extract_director)
    movies["overview"] = movies["overview"].apply(str.split)

    # Remove spaces from multi-word names
    for column in ["genres", "keywords", "cast", "crew"]:
        movies[column] = movies[column].apply(
            lambda x: [i.replace(" ", "") for i in x]
        )

    movies["tags"] = (
        movies["overview"]
        + movies["genres"]
        + movies["keywords"]
        + movies["cast"]
        + movies["crew"]
    )

    new_df = movies[["movie_id", "title", "tags"]].copy()

    new_df["tags"] = (
        new_df["tags"]
        .apply(lambda x: " ".join(x))
        .str.lower()
        .apply(stem_text)
    )

    return new_df

# Create Similarity Matrix
def create_similarity_matrix(data):
    cv = CountVectorizer(max_features=5000, stop_words="english")
    vectors = cv.fit_transform(data["tags"]).toarray()
    similarity = cosine_similarity(vectors)
    return similarity

#Fetch Poster
session = requests.Session()
def fetch_poster(movie_id):
    api_key = API_KEY

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"

    try:
        response = session.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        if response.status_code == 200:
            data = response.json()
            poster_path = data.get("poster_path")

            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"

    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

    return None

# Recommendation Function
def recommend(movie_name, movies_df, similarity):
    index = movies_df[movies_df["title"] == movie_name].index[0]

    distances = sorted(
        enumerate(similarity[index]),
        key=lambda x: x[1],
        reverse=True
    )[1:6]
    movies_name = []
    movies_poster = []
    for i in distances:
        movies_name.append(movies_df.iloc[i[0]]["title"])
        movies_poster.append(fetch_poster(movies_df.iloc[i[0]]["movie_id"]))
    return movies_name, movies_poster

# Main
def create_objects():
    movies_df = preprocess_data(
    "tmdb_5000_movies.csv",
    "tmdb_5000_credits.csv"
    )
    similarity = create_similarity_matrix(movies_df)
    return movies_df,similarity
