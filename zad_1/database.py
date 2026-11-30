from pathlib import Path
from sqlalchemy import ForeignKey, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

DB_PATH = Path(__file__).parent / "movies.db"
engine = create_engine(f"sqlite:///{DB_PATH}")
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    def to_dict(self):
        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
        }


class Movie(Base):
    __tablename__ = "movies"

    movieId: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    genres: Mapped[str]


class Link(Base):
    __tablename__ = "links"
    movieId: Mapped[int] = mapped_column(
        ForeignKey("movies.movieId"), primary_key=True
    )
    imdbId: Mapped[str]
    tmdbId: Mapped[int | None]


class Rating(Base):
    __tablename__ = "ratings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    userId: Mapped[int]
    movieId: Mapped[int] = mapped_column(ForeignKey("movies.movieId"))
    rating: Mapped[float]
    timestamp: Mapped[int]


class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    userId: Mapped[int]
    movieId: Mapped[int] = mapped_column(ForeignKey("movies.movieId"))
    tag: Mapped[str]
    timestamp: Mapped[int]


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
