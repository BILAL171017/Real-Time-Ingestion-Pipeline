import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "output",
    "sensor_data.db"
)


def create_database():
    """Create the sensor database and table."""

    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            schema_version INTEGER,
            device_id TEXT,
            temperature REAL,
            humidity REAL,
            pressure REAL,
            location TEXT,
            battery_level REAL,
            timestamp TEXT,
            processed_at TEXT,
            temperature_status TEXT
        )
    """)

    connection.commit()
    connection.close()

def export_to_csv():
    """Export processed sensor data to CSV."""

    import pandas as pd

    connection = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM sensor_data",
        connection
    )

    csv_path = os.path.join(
        os.path.dirname(DB_PATH),
        "processed_sensor_data.csv"
    )

    df.to_csv(csv_path, index=False)

    connection.close()

    print("\nCSV exported successfully!")
    print("File location:", csv_path)
    
def insert_sensor_data(data):
    """Insert transformed sensor data into SQLite."""

    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        INSERT INTO sensor_data (
            schema_version, device_id, temperature,
            humidity, pressure, location, battery_level,
            timestamp, processed_at, temperature_status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("schema_version"),
        data.get("device_id"),
        data.get("temperature"),
        data.get("humidity"),
        data.get("pressure"),
        data.get("location"),
        data.get("battery_level"),
        data.get("timestamp"),
        data.get("processed_at"),
        data.get("temperature_status")
    ))

    connection.commit()
    connection.close()
