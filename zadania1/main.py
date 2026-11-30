import json
import uuid
import pika
from fastapi import FastAPI
from pathlib import Path

QUEUE = "images"
RESULTS_DIR = Path(__file__).parent / "analyzed"

app = FastAPI()


@app.get("/analyze_img")
def analyze_img(url: str):
    task_id = str(uuid.uuid4())
    message = {"id": task_id, "url": url}

    params = pika.ConnectionParameters("localhost")
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE)
    channel.basic_publish(exchange="", routing_key=QUEUE,
                          body=json.dumps(message))
    connection.close()


@app.get("/check")
def check(id: str):
    # szukamy pliku o nazwie {id}-{liczba_osób}.jpg
    for file in RESULTS_DIR.glob(f"{id}-*"):
        people = file.stem.split("-")[-1]
        return {"id": id, "status": "done", "people": int(people)}
    return {"id": id, "status": "pending"}
