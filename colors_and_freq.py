import psycopg2
from collections import Counter

from colors import colors
from decouple import config

DB_NAME = config("DB_NAME")
DB_USER = config("DB_USER")
DB_PASSWORD = config("DB_PASSWORD")

count = Counter(colors)

conn = psycopg2.connect(
    host="localhost", database=DB_NAME, user=DB_USER, password=DB_PASSWORD
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS color_frequency(
    id SERIAL PRIMARY KEY,
    color VARCHAR(50),
    frequency INTEGER
)
""")

for color, freq in count.items():
    cursor.execute(
        "INSERT INTO color_frequency(color,frequency) VALUES(%s,%s)", (color, freq)
    )

conn.commit()

cursor.close()
conn.close()

print("Saved successfully")
