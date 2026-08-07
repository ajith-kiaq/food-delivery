import json
from kafka import KafkaProducer
from kafka.errors import KafkaError

producer = None


def get_producer():
    global producer

    if producer is None:
        try:
            producer = KafkaProducer(
                bootstrap_servers="kafka:9092",
                value_serializer=lambda v: json.dumps(v).encode("utf-8")
            )
            print("Kafka Producer Connected")
        except Exception as e:
            print(f"Kafka not available: {e}")
            producer = None

    return producer


def send_event(topic: str, message: dict):
    kafka_producer = get_producer()

    if kafka_producer is None:
        print("Skipping Kafka event because Kafka is unavailable.")
        return

    try:
        kafka_producer.send(topic, message)
        kafka_producer.flush()
        print("Event sent to Kafka.")
    except KafkaError as e:
        print(f"Failed to send Kafka event: {e}")