
import pika, json
import loguru

logger = loguru.logger

def callback(ch, method, properties, body):
    event = json.loads(body)
    logger.info("Notification: sending email to user:", event["user_id"])

def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="microservices_tutorial-rabbitmq-1")
    )
    channel = connection.channel()
    channel.queue_declare(queue="order_created")
    channel.basic_consume(
        queue="order_created",
        on_message_callback=callback,
        auto_ack=True
    )
    logger.info("Notification service waiting for events...")
    channel.start_consuming()

if __name__ == "__main__":
    main()
