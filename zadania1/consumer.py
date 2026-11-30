import json
from pathlib import Path
import cv2
import pika
from detector import count_people, download_image

QUEUE = "images"
RESULTS_DIR = Path(__file__).parent / "analyzed"


def on_message(channel, method, properties, body):
    task = json.loads(body)
    print(f"Analizuję {task['id']}...")
    try:
        image = download_image(task["url"])
        people = count_people(image)

        _, jpg = cv2.imencode(".jpg", image)
        file = RESULTS_DIR / f"{task['id']}-{people}.jpg"
        file.write_bytes(jpg.tobytes())
        print(f"Gotowe: {people} osób")
    except Exception as error:
        print(f"Błąd: {error}")

    channel.basic_ack(delivery_tag=method.delivery_tag)


RESULTS_DIR.mkdir(exist_ok=True)
params = pika.ConnectionParameters("localhost")
connection = pika.BlockingConnection(params)
channel = connection.channel()
channel.queue_declare(queue=QUEUE)
channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue=QUEUE, on_message_callback=on_message)
print("Czekam na zadania")
channel.start_consuming()
