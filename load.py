import os
import psycopg
from dotenv import load_dotenv
from transform import read_boxscore

load_dotenv()

players = read_boxscore("sample_game_1.csv")

game_date = "2026-12-06"
home_team = "KB Bashkimi"
away_team = "KB Trepça"
home_score = 76
away_score = 69


with psycopg.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
) as conn:
    with conn.cursor() as cur:
        for name in (home_team, away_team):
            cur.execute(
                "INSERT INTO teams (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;", (name,)
            )

        cur.execute("SELECT id FROM teams WHERE name = %s;", (home_team,))
        home_id = cur.fetchone()[0]
        cur.execute("SELECT id FROM teams WHERE name = %s;", (away_team,))
        away_id = cur.fetchone()[0]

        cur.execute(
            """INSERT INTO games (game_date, home_team_id, away_team_id, home_score, away_score)
               VALUES (%s, %s, %s, %s, %s) RETURNING id;""",
            (game_date, home_id, away_id, home_score, away_score)
        )
        game_id = cur.fetchone()[0]
        print("game id:", game_id)
        for player in players:
            cur.execute(
            "INSERT INTO teams (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;",
            (player["team"],)
            )
            cur.execute("SELECT id FROM teams WHERE name = %s;", (player["team"],))
            team_id = cur.fetchone()[0]
            print(player["player_name"], team_id)
            cur.execute(
                "INSERT INTO player_stats (team_id, game_id, player_name, points, rebounds, assists, minutes, fgm, fga, tpm, tpa) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);",
                (team_id, game_id, player["player_name"], player["pts"], player["reb"], player["ast"], player["minutes"], player["fgm"], player["fga"], player["tpm"], player["tpa"])
            )