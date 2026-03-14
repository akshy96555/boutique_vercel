import os
import psycopg2

DATABASE_URL = os.environ.get('DATABASE_URL')

conn = psycopg2.connect(DATABASE_URL)

conn.execute("""
CREATE TABLE IF NOT EXISTS orders(
id SERIAL PRIMARY KEY,
name TEXT,
phone TEXT,
description TEXT,
design TEXT,
address TEXT,
orderid TEXT,
payment TEXT,
final_design TEXT
)
""")

conn.commit()
conn.close()

print("Database Created")