import os
import psycopg
from dotenv import load_dotenv
from transform import read_boxscore

load_dotenv()

players = read_boxscore("sample_boxscore.csv")


with psycopg.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
) as conn:
    with conn.cursor() as cur:
        for player in players:
            cur.execute(
    "INSERT INTO teams (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;",
    (player["team"],)
)