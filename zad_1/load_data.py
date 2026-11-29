import csv
from pathlib import Path

from sqlalchemy import insert
from database import Base, Link, Movie, Rating, SessionLocal, Tag, engine

DATA_DIR = Path(__file__).parent


def read_csv(filename):
    with open(DATA_DIR / filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def main():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    movies = [
        {
            "movieId": int(r["movieId"]),
            "title": r["title"],
            "genres": r["genres"],
        }
        for r in read_csv("movies.csv")
    ]

    links = [
        {
            "movieId": int(r["movieId"]),
            "imdbId": r["imdbId"],
            "tmdbId": int(r["tmdbId"]) if r["tmdbId"] else None,
        }
        for r in read_csv("links.csv")
    ]

    ratings = [
        {
            "userId": int(r["userId"]),
            "movieId": int(r["movieId"]),
            "rating": float(r["rating"]),
            "timestamp": int(r["timestamp"]),
        }
        for r in read_csv("ratings.csv")
    ]

    tags = [
        {
            "userId": int(r["userId"]),
            "movieId": int(r["movieId"]),
            "tag": r["tag"],
            "timestamp": int(r["timestamp"]),
        }
        for r in read_csv("tags.csv")
    ]

    with SessionLocal() as session:
        session.execute(insert(Movie), movies)
        session.execute(insert(Link), links)
        session.execute(insert(Rating), ratings)
        session.execute(insert(Tag), tags)
        session.commit()

    print(f"Załadowano: {len(movies)} movies, {len(links)} links, "
          f"{len(ratings)} ratings, {len(tags)} tags")


if __name__ == "__main__":
    main()
