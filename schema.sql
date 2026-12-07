-- Database: superliga_analytics
-- Run this file against superliga_analytics to recreate tables from scratch
DROP TABLE IF EXISTS player_stats;
DROP TABLE IF EXISTS teams;

CREATE TABLE IF NOT EXISTS teams (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS player_stats (
    id SERIAL PRIMARY KEY,
    team_id INTEGER REFERENCES teams(id),
    player_name TEXT NOT NULL,
    minutes NUMERIC(5, 2),
    points INTEGER,
    fgm INTEGER,
    fga INTEGER,
    tpm INTEGER,
    tpa INTEGER,
    rebounds INTEGER,
    assists INTEGER,
    steals INTEGER,
    blocks INTEGER,
    turnovers INTEGER
);