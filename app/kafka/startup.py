import threading

from app.kafka.consumer import consume_events


def start_kafka_consumer():
    """
    Start Kafka consumer in a background thread.
    """
    consumer_thread = threading.Thread(
        target=consume_events,
        daemon=True
    )

    consumer_thread.start()

    print("Kafka Consumer Thread Started...")