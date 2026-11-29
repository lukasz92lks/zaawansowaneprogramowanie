from fastapi import FastAPI
from sqlalchemy import select

from database import Link, Movie, Rating, SessionLocal, Tag
app = FastAPI()


def get_all(model):
    with SessionLocal() as session:
        return [obj.to_dict() for obj in session.scalars(select(model))]


@app.get("/")
def read_root():
    return {"hello": "world"}


@app.get("/movies")
def get_movies():
    return get_all(Movie)


@app.get("/links")
def get_links():
    return get_all(Link)


@app.get("/ratings")
def get_ratings():
    return get_all(Rating)


@app.get("/tags")
def get_tags():
    return get_all(Tag)
