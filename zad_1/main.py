from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Link, Movie, Rating, Tag, get_db

app = FastAPI()

# sesja bazy danych wstrzykiwana do każdego endpointu
DbSession = Annotated[Session, Depends(get_db)]


# dane, które przyjmujemy w POST i PUT
class MovieIn(BaseModel):
    title: str
    genres: str


class LinkIn(BaseModel):
    imdbId: str
    tmdbId: int | None = None


class LinkCreate(LinkIn):
    movieId: int


class RatingIn(BaseModel):
    userId: int
    movieId: int
    rating: float
    timestamp: int


class TagIn(BaseModel):
    userId: int
    movieId: int
    tag: str
    timestamp: int


# funkcje pomocnicze, żeby nie powtarzać kodu w 16 endpointach
def get_or_404(db, model, item_id):
    item = db.get(model, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Not found")
    return item


def save(db, item):
    db.add(item)
    db.commit()
    db.refresh(item)
    return item.to_dict()


def update(db, item, data):
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    return save(db, item)


def delete(db, item):
    db.delete(item)
    db.commit()


@app.get("/")
def read_root():
    return {"hello": "world"}


# MOVIES
@app.get("/movies")
def get_movies(db: DbSession):
    return [movie.to_dict() for movie in db.scalars(select(Movie))]


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int, db: DbSession):
    return get_or_404(db, Movie, movie_id).to_dict()


@app.post("/movies", status_code=201)
def create_movie(data: MovieIn, db: DbSession):
    return save(db, Movie(**data.model_dump()))


@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, data: MovieIn, db: DbSession):
    return update(db, get_or_404(db, Movie, movie_id), data)


@app.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: DbSession):
    delete(db, get_or_404(db, Movie, movie_id))


# LINKS
@app.get("/links")
def get_links(db: DbSession):
    return [link.to_dict() for link in db.scalars(select(Link))]


@app.get("/links/{movie_id}")
def get_link(movie_id: int, db: DbSession):
    return get_or_404(db, Link, movie_id).to_dict()


@app.post("/links", status_code=201)
def create_link(data: LinkCreate, db: DbSession):
    return save(db, Link(**data.model_dump()))


@app.put("/links/{movie_id}")
def update_link(movie_id: int, data: LinkIn, db: DbSession):
    return update(db, get_or_404(db, Link, movie_id), data)


@app.delete("/links/{movie_id}", status_code=204)
def delete_link(movie_id: int, db: DbSession):
    delete(db, get_or_404(db, Link, movie_id))


# RATINGS
@app.get("/ratings")
def get_ratings(db: DbSession):
    return [rating.to_dict() for rating in db.scalars(select(Rating))]


@app.get("/ratings/{rating_id}")
def get_rating(rating_id: int, db: DbSession):
    return get_or_404(db, Rating, rating_id).to_dict()


@app.post("/ratings", status_code=201)
def create_rating(data: RatingIn, db: DbSession):
    return save(db, Rating(**data.model_dump()))


@app.put("/ratings/{rating_id}")
def update_rating(rating_id: int, data: RatingIn, db: DbSession):
    return update(db, get_or_404(db, Rating, rating_id), data)


@app.delete("/ratings/{rating_id}", status_code=204)
def delete_rating(rating_id: int, db: DbSession):
    delete(db, get_or_404(db, Rating, rating_id))


# TAGS
@app.get("/tags")
def get_tags(db: DbSession):
    return [tag.to_dict() for tag in db.scalars(select(Tag))]


@app.get("/tags/{tag_id}")
def get_tag(tag_id: int, db: DbSession):
    return get_or_404(db, Tag, tag_id).to_dict()


@app.post("/tags", status_code=201)
def create_tag(data: TagIn, db: DbSession):
    return save(db, Tag(**data.model_dump()))


@app.put("/tags/{tag_id}")
def update_tag(tag_id: int, data: TagIn, db: DbSession):
    return update(db, get_or_404(db, Tag, tag_id), data)


@app.delete("/tags/{tag_id}", status_code=204)
def delete_tag(tag_id: int, db: DbSession):
    delete(db, get_or_404(db, Tag, tag_id))
