INSERT INTO games (game_date, home_team_id, away_team_id, home_score, away_score)
VALUES ('2026-12-06', 1, 7, 76, 69)
RETURNING id;

-- Look at the games table
SELECT * FROM games;

-- Sum of totals
SELECT team_id, SUM(points) FROM player_stats GROUP BY team_id;