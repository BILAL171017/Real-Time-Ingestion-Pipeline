import json
import os
from jsonschema import validate, ValidationError

from transformations.transform import transform_sensor_data
from database.db import insert_sensor_data
from monitoring.monitoring import PipelineMonitor


BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SCHEMA_DIR = os.path.join(BASE_DIR, "schemas")


def load_schema(version):
    """Load the JSON schema for a specific version."""

    schema_path = os.path.join(
        SCHEMA_DIR, f"schema_v{version}.json"
    )

    with open(schema_path, "r") as file:
        return json.load(file)


def consume_data(message_queue, monitor):
    """Validate, detect drift, transform and store events."""

    print("\n========== IOT DATA CONSUMER ==========\n")

    while not message_queue.empty():

        data = message_queue.get()

        try:
            version = data.get("schema_version")

            if version not in [1, 2, 3]:
                raise ValueError("Unsupported schema version")

            schema = load_schema(version)

            expected_fields = set(schema["properties"].keys())
            actual_fields = set(data.keys())

            unexpected_fields = actual_fields - expected_fields

            if unexpected_fields:
                monitor.record_drift()
                print("SCHEMA DRIFT DETECTED:", unexpected_fields)

            validate(instance=data, schema=schema)

            transformed_data = transform_sensor_data(data)

            insert_sensor_data(transformed_data)

            monitor.record_success(version)

            print(
                f"SUCCESS: {data['device_id']} | "
                f"Schema V{version} | "
                f"Temperature: {data['temperature']}°C"
            )

        except (ValidationError, ValueError, KeyError, OSError) as error:
            monitor.record_failure()
            print("RECORD REJECTED:", error)

    print("\nConsumer completed successfully!")
