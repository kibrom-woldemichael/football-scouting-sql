PRAGMA foreign_keys=ON;
CREATE TABLE teams(team_id INTEGER PRIMARY KEY, team TEXT NOT NULL);
CREATE TABLE players(player_id INTEGER PRIMARY KEY, player TEXT NOT NULL);
CREATE TABLE matches(
 match_id INTEGER PRIMARY KEY, season TEXT NOT NULL, competition TEXT NOT NULL,
 match_date TEXT NOT NULL, home_team_id INTEGER REFERENCES teams, home_team TEXT,
 away_team_id INTEGER REFERENCES teams, away_team TEXT, home_score INTEGER, away_score INTEGER);
CREATE TABLE player_match(
 match_id INTEGER REFERENCES matches, player_id INTEGER REFERENCES players,
 team_id INTEGER REFERENCES teams, position TEXT NOT NULL, minutes REAL CHECK(minutes>0 AND minutes<=90.001),
 passes INTEGER, completed_passes INTEGER CHECK(completed_passes<=passes), progressive_passes INTEGER,
 shots INTEGER, xg REAL, goals INTEGER, pressures INTEGER, interceptions INTEGER, tackles_won INTEGER,
 PRIMARY KEY(match_id,player_id));
CREATE INDEX idx_pm_player ON player_match(player_id);
