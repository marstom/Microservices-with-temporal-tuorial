
from fastapi import FastAPI
import pika, json

app = FastAPI()

def publish_order(event):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters("rabbitmq")
    )
    channel = connection.channel()
    channel.queue_declare(queue="order_created")
    channel.basic_publish(
        exchange="",
        routing_key="order_created",
        body=json.dumps(event)
    )
    connection.close()

@app.post("/order")
def create_order(user_id: int, product_id: int):
    event = {"user_id": user_id, "product_id": product_id}
    publish_order(event)
    return {"status": "order published", "event": event}
