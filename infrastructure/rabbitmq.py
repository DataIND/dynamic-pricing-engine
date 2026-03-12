import pika
import json


def publish_event(event, payload):

    connection = pika.BlockingConnection(
        pika.ConnectionParameters("localhost")
    )
    channel = connection.channel()
    channel.exchange_declare(exchange="pricing", exchange_type="topic")
    channel.basic_publish(
        exchange="pricing",
        routing_key=event,
        body=json.dumps(payload)
    )
    connection.close()