import pika
import time
from pika.adapters.thread_safe_connection import Connection
from app.config import settings

def on_message_received(ch, method, properties, body):#runs everytume a message arrives
    print(f"received new message: {body}")
    ch.basic_ack(method.delivery_tag) #if my code crashes before this line of codde, the message stays in the queue

params=pika.URLParameters(settings.RABBITMQ_URL)
connection=Connection(params) #the background thread does the listening
channel= connection.channel()
channel.queue_declare(queue="letterbox", durable=True) #to make sure the queue exists
channel.basic_consume(queue="letterbox", auto_ack=True, on_message_callback=on_message_received)
print("starting_consuming")
while True:
    time.sleep(1) #the loop keeps the script alive so the background thread keeps working