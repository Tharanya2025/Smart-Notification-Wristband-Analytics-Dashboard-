import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv

load_dotenv()

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS sensor_readings (
    id SERIAL PRIMARY KEY,
    recorded_at TIMESTAMP NOT NULL,
    temperature_c NUMERIC(5,2) NOT NULL,
    heart_rate INTEGER NOT NULL,
    latitude NUMERIC(9,6) NOT NULL,
    longitude NUMERIC(9,6) NOT NULL,
    alert BOOLEAN NOT NULL DEFAULT FALSE
);
"""

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST","localhost"),
        port=os.getenv("DB_PORT","5432"),
        dbname=os.getenv("DB_NAME","wristband_db"),
        user=os.getenv("DB_USER","postgres"),
        password=os.getenv("DB_PASSWORD","")
    )

def setup_database():
    conn=get_connection()
    try:
        with conn.cursor() as cur: cur.execute(CREATE_TABLE)
        conn.commit()
    finally: conn.close()

def insert_readings(rows):
    setup_database()
    conn=get_connection()
    try:
        with conn.cursor() as cur:
            cur.executemany(
                """INSERT INTO sensor_readings
                (recorded_at,temperature_c,heart_rate,latitude,longitude,alert)
                VALUES (%s,%s,%s,%s,%s,%s)""", rows)
        conn.commit()
    finally: conn.close()

def load_readings(limit=500):
    setup_database()
    conn=get_connection()
    try:
        return pd.read_sql_query(
            """SELECT recorded_at,temperature_c,heart_rate,
            latitude,longitude,alert FROM sensor_readings
            ORDER BY recorded_at DESC LIMIT %s""", conn, params=(limit,))
    finally: conn.close()
