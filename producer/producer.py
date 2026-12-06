
import json
import random
import time
from datetime import datetime, timezone
from queue import Queue

# Shared message queue
sensor_queue = Queue()


def generate_sensor_data():
    """Generate IoT sensor data with different schema versions."""

    version = random.choice([1, 2, 3])

    data = {
        "schema_version": version,
        "device_id": f"DEVICE_{random.randint(100, 999)}",
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(30, 80), 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    if version >= 2:
        data["pressure"] = round(random.uniform(950, 1050), 2)

    if version >= 3:
        data["location"] = random.choice(
            ["Mumbai", "Pune", "Virar"]
        )
        data["battery_level"] = random.randint(10, 100)

    return data


def start_producer(message_queue, total_events=20):
    """Generate and send sensor events to the queue."""

    print("\n========== IOT DATA PRODUCER ==========\n")

    for i in range(total_events):
        sensor_data = generate_sensor_data()

        message_queue.put(sensor_data)

        print(f"Event {i + 1}: {json.dumps(sensor_data)}")

        time.sleep(0.5)

    print("\nProducer completed successfully!")


if __name__ == "__main__":
    start_producer(sensor_queue)
