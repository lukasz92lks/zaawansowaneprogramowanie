import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, Link, Movie, Rating, Tag, get_db
from main import app


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=engine)


@pytest.fixture
def db():
    Base.metadata.create_all(engine)
    session = TestingSession()
    session.add_all([
        Movie(movieId=1, title="Toy Story (1995)", genres="Animation"),
        Movie(movieId=2, title="Jumanji (1995)", genres="Adventure"),
        Link(movieId=1, imdbId="0114709", tmdbId=862),
        Link(movieId=2, imdbId="0113497", tmdbId=8844),
        Rating(id=1, userId=1, movieId=1, rating=4.0, timestamp=964982703),
        Rating(id=2, userId=2, movieId=2, rating=3.5, timestamp=964982224),
        Tag(id=1, userId=1, movieId=1, tag="funny", timestamp=1445714994),
        Tag(id=2, userId=2, movieId=2, tag="jungle", timestamp=1445714996),
    ])
    session.commit()
    yield session
    session.close()
    Base.metadata.drop_all(engine)


@pytest.fixture
def client(db):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
