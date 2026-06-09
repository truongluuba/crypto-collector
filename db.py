import psycopg
import os

def get_connection():
    return psycopg.connect(os.environ["DATABASE_URL"])

def insert_tick(conn, symbol, price, market_cap, volume_24h, price_change_24h, source):
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO price_ticks (symbol, price, market_cap, volume_24h, price_change_24h, source)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (symbol, price, market_cap, volume_24h, price_change_24h, source)
        )
    conn.commit()
