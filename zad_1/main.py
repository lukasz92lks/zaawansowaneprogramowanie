import csv
from fastapi import FastAPI
from pathlib import Path

app = FastAPI()

class Movie:
    def __init__(self, id, title, genres):
        self.id = id
        self.title = title
        self.genres = genres

class Link:
    def __init__(self, movieId, imdbId, tmdbId):
        self.movieId = movieId
        self.imdbId = imdbId
        self.tmdbId = tmdbId

class Rating:
    def __init__(self, userId, movieId, rating, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.rating = rating
        self.timestamp = timestamp

class Tag:
    def __init__(self, userId, movieId, tag, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.tag = tag
        self.timestamp = timestamp
        
                
@app.get("/")
def read_root():
    return {"hello": "world"}


@app.get("/movies")
def get_movies():
    csv_path = Path(__file__).parent / "movies.csv"
    movies = []
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            movie = Movie(row["movieId"], row["title"], row["genres"])
            movies.append(movie.__dict__)
    return movies


@app.get("/links")
def get_links():
    csv_path = Path(__file__).parent / "links.csv"
    links = []
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            link = Link(row["movieId"], row["imdbId"], row["tmdbId"])
            links.append(link.__dict__)
    return links


@app.get("/ratings")
def get_ratings():
    csv_path = Path(__file__).parent / "ratings.csv"
    ratings = []
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rating = Rating(row["userId"], row["movieId"], row["rating"], row["timestamp"])
            ratings.append(rating.__dict__)
    return ratings


@app.get("/tags")
def get_tags():
    csv_path = Path(__file__).parent / "tags.csv"
    tags = []
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tag = Tag(row["userId"], row["movieId"], row["tag"], row["timestamp"])
            tags.append(tag.__dict__)
    return tags