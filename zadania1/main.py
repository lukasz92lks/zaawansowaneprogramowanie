from fastapi import FastAPI

from detector import count_people, download_image

app = FastAPI()


@app.get("/analyze_img")
def analyze_img(url: str):
    image = download_image(url)
    people = count_people(image)
    return {"people": people}