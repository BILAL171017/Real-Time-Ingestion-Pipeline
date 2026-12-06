from datetime import datetime, timezone


def transform_sensor_data(data):
    """Clean, normalize and enrich sensor data."""

    transformed = {}

    # Normalize field names
    for key, value in data.items():
        transformed[key.strip().lower()] = value

    # Convert numeric fields
    numeric_fields = [
        "temperature",
        "humidity",
        "pressure",
        "battery_level"
    ]

    for field in numeric_fields:
        if field in transformed:
            transformed[field] = float(transformed[field])

    # Add default values for optional fields
    transformed.setdefault("pressure", None)
    transformed.setdefault("location", "Unknown")
    transformed.setdefault("battery_level", None)

    # Add processing timestamp
    transformed["processed_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    # Add temperature status
    temperature = transformed["temperature"]

    if temperature >= 35:
        transformed["temperature_status"] = "High"
    elif temperature <= 25:
        transformed["temperature_status"] = "Low"
    else:
        transformed["temperature_status"] = "Normal"

    return transformed
