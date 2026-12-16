# Kosova Superliga Analytics

A Python and PostgreSQL project that reads Kosovo Superliga basketball box scores, cleans the data, and stores it in a database so I can analyze players and teams. A Flask web app with player search is planned.

**Status:** work in progress. Currently using sample data, not real league stats.

## What works so far
- Reads a box score from a CSV and cleans it (handles DNP entries and converts minutes like '34:24' into numbers)
- Loads teams and player stat lines into PostgreSQL
- Calculates shooting percentage from made and attempted shots
- Creates a game row (teams, date, final score) and links every player stat line to it with `game_id`

## Known limitations
- Running 'load.py' twice duplicates the player rows (a 'games' table is coming to fix this)
- Game info (date, teams, score) is typed into `load.py`; a scraper will fill it in later

## Tech
Python, PostgreSQL, (Flask coming later)

## How to run it
1. Create a virtual environment and install the libraries
2. Copy `.env.example` to `.env` and put in your Postgres password
3. Build the tables: `psql -U postgres -d superliga_analytics -f schema.sql`
4. Load the data: `python load.py`

## What I'm learning
- I'm learning python, and along with it how it connects with PostgreSQL and Flask.
- Also Git and GitHub 