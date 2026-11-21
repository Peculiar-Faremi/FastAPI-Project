import pika
from pika.adapters.thread_safe_connection import Connection
from app.config import settings

params=pika.URLParameters(settings.RABBITMQ_URL)
connection=Connection(params)
channel= connection.channel()
channel.queue_declare(queue="letterbox", durable=True)
message="Hello, this is my first message"
channel.basic_publish(exchange="", routing_key="letterbox", body=message,properties=pika.BasicProperties(delivery_mode=2))
#2 means saving to disk to survive a restart so the message is still kept
print(f"sent message: {message}")
connection.close()