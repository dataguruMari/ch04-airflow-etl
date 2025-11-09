from kafka import KafkaConsumer
import json
import pandas as pd

def consume_weather_kafka():
    """Consume weather data from Kafka topic and save as CSV"""
    consumer = KafkaConsumer(
        'weather_stream',
        bootstrap_servers=['localhost:9092'],
        auto_offset_reset='earliest',
        group_id='airflow-group',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )

    rows = []
    for message in consumer:
        data = message.value
        rows.append({
            "city": data["city"],
            "temp": data["temp"],
            "humidity": data["humidity"],
            "description": data["description"]
        })
        # Stop after reading 10 messages for demonstration
        if len(rows) >= 10:
            break

    df = pd.DataFrame(rows)
    df.to_csv("/tmp/weather_kafka.csv", index=False)
    print("✅ Kafka weather data consumed and saved to /tmp/weather_kafka.csv")
    return "/tmp/weather_kafka.csv"
