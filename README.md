# 🎬 Movie Recommender System

A Content-Based Movie Recommender System built using Python, Machine Learning, Streamlit, and the TMDB API. The application recommends five movies similar to a selected movie based on their content and displays their posters.

## 🚀 Features

- Content-based movie recommendation
- Recommends top 5 similar movies
- Interactive web interface built with Streamlit
- Movie posters fetched using the TMDB API
- Fast similarity search using Cosine Similarity

## 🛠️ Tech Stack

- Python
- Pandas
- NLTK
- Scikit-learn
- Streamlit
- Requests
- TMDB API

## 📂 Dataset

- TMDB 5000 Movies Dataset
- TMDB 5000 Credits Dataset

## ⚙️ How It Works

1. Load the movie and credits datasets.
2. Preprocess movie metadata such as genres, keywords, cast, crew, and overview.
3. Create a combined feature called **tags**.
4. Apply stemming using NLTK's Porter Stemmer.
5. Convert text into vectors using CountVectorizer.
6. Compute cosine similarity between all movies.
7. When a movie is selected, recommend the five most similar movies.
8. Fetch and display movie posters using the TMDB API.

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Movie-Recommender-System.git
```

Move into the project directory:

```bash
cd Movie-Recommender-System
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

## 📸 Screenshots

Add screenshots of your application here after deployment.

## 📁 Project Structure

```
Movie-Recommender-System/
│── app.py
│── main.py
│── requirements.txt
│── .gitignore
│── tmdb_5000_movies.csv
│── tmdb_5000_credits.csv
└── README.md
```

## 🔑 API

This project uses the TMDB API to fetch movie posters.

Create your own TMDB API key and replace it in the code before running the project.

## 👨‍💻 Author

**Piyush Mishra**
