-- Database: superliga_analytics
-- Run this file against superliga_analytics to recreate tables from scratch

CREATE TABLE IF NOT EXISTS teams (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

