from database import Link, Movie, Rating, Tag


# MOVIES
def test_get_movies(client):
    response = client.get("/movies")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["title"] == "Toy Story (1995)"


def test_get_movie(client):
    response = client.get("/movies/1")
    assert response.status_code == 200
    assert response.json()["movieId"] == 1
    assert response.json()["title"] == "Toy Story (1995)"


def test_get_movie_not_found(client):
    response = client.get("/movies/999")
    assert response.status_code == 404


def test_create_movie(client, db):
    new_movie = {"title": "Heat (1995)", "genres": "Action"}
    response = client.post("/movies", json=new_movie)
    assert response.status_code == 201
    assert response.json()["title"] == "Heat (1995)"
    assert db.query(Movie).count() == 3
    assert db.get(Movie, response.json()["movieId"]) is not None


def test_update_movie(client, db):
    changes = {"title": "Toy Story", "genres": "Comedy"}
    response = client.put("/movies/1", json=changes)
    assert response.status_code == 200
    assert response.json()["title"] == "Toy Story"
    assert db.get(Movie, 1).title == "Toy Story"
    assert db.get(Movie, 1).genres == "Comedy"


def test_update_movie_not_found(client):
    changes = {"title": "X", "genres": "Y"}
    response = client.put("/movies/999", json=changes)
    assert response.status_code == 404


def test_delete_movie(client, db):
    response = client.delete("/movies/1")
    assert response.status_code == 204
    assert db.get(Movie, 1) is None
    assert db.query(Movie).count() == 1
    assert client.get("/movies/1").status_code == 404


# LINKS
def test_get_links(client):
    response = client.get("/links")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_link(client):
    response = client.get("/links/1")
    assert response.status_code == 200
    assert response.json()["imdbId"] == "0114709"
    assert response.json()["tmdbId"] == 862


def test_get_link_not_found(client):
    response = client.get("/links/999")
    assert response.status_code == 404


def test_create_link(client, db):
    new_link = {"movieId": 3, "imdbId": "0113228", "tmdbId": 15602}
    response = client.post("/links", json=new_link)
    assert response.status_code == 201
    assert response.json()["movieId"] == 3
    assert db.query(Link).count() == 3
    assert db.get(Link, 3).imdbId == "0113228"


def test_update_link(client, db):
    changes = {"imdbId": "1111111", "tmdbId": 999}
    response = client.put("/links/1", json=changes)
    assert response.status_code == 200
    assert response.json()["tmdbId"] == 999
    assert db.get(Link, 1).imdbId == "1111111"
    assert db.get(Link, 1).tmdbId == 999


def test_delete_link(client, db):
    response = client.delete("/links/1")
    assert response.status_code == 204
    assert db.get(Link, 1) is None
    assert db.query(Link).count() == 1


# RATINGS
def test_get_ratings(client):
    response = client.get("/ratings")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_rating(client):
    response = client.get("/ratings/1")
    assert response.status_code == 200
    assert response.json()["userId"] == 1
    assert response.json()["rating"] == 4.0


def test_get_rating_not_found(client):
    response = client.get("/ratings/999")
    assert response.status_code == 404


def test_create_rating(client, db):
    new_rating = {
        "userId": 3,
        "movieId": 1,
        "rating": 5.0,
        "timestamp": 1700000000,
    }
    response = client.post("/ratings", json=new_rating)
    assert response.status_code == 201
    assert response.json()["rating"] == 5.0
    assert db.query(Rating).count() == 3


def test_update_rating(client, db):
    changes = {
        "userId": 1,
        "movieId": 1,
        "rating": 2.5,
        "timestamp": 964982703,
    }
    response = client.put("/ratings/1", json=changes)
    assert response.status_code == 200
    assert response.json()["rating"] == 2.5
    assert db.get(Rating, 1).rating == 2.5


def test_delete_rating(client, db):
    response = client.delete("/ratings/1")
    assert response.status_code == 204
    assert db.get(Rating, 1) is None
    assert db.query(Rating).count() == 1


# TAGS
def test_get_tags(client):
    response = client.get("/tags")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_tag(client):
    response = client.get("/tags/1")
    assert response.status_code == 200
    assert response.json()["tag"] == "funny"
    assert response.json()["movieId"] == 1


def test_get_tag_not_found(client):
    response = client.get("/tags/999")
    assert response.status_code == 404


def test_create_tag(client, db):
    new_tag = {
        "userId": 3,
        "movieId": 2,
        "tag": "classic",
        "timestamp": 1700000000,
    }
    response = client.post("/tags", json=new_tag)
    assert response.status_code == 201
    assert response.json()["tag"] == "classic"
    assert db.query(Tag).count() == 3


def test_update_tag(client, db):
    changes = {
        "userId": 1,
        "movieId": 1,
        "tag": "very funny",
        "timestamp": 1445714994,
    }
    response = client.put("/tags/1", json=changes)
    assert response.status_code == 200
    assert response.json()["tag"] == "very funny"
    assert db.get(Tag, 1).tag == "very funny"


def test_delete_tag(client, db):
    response = client.delete("/tags/1")
    assert response.status_code == 204
    assert db.get(Tag, 1) is None
    assert db.query(Tag).count() == 1
