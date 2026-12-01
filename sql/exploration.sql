-- Run individual queries in DB Browser for SQLite, or sqlite3 after building.
-- 1. Audit data coverage before comparing any rates.
SELECT * FROM coverage ORDER BY season;

-- 2. Recalculate per-90 progression directly from match-level facts.
SELECT p.player,m.season,ROUND(SUM(pm.minutes),1) minutes,
 ROUND(90.0*SUM(pm.progressive_passes)/SUM(pm.minutes),2) progressive_passes_p90
FROM player_match pm JOIN players p USING(player_id) JOIN matches m USING(match_id)
GROUP BY p.player_id,p.player,m.season HAVING SUM(pm.minutes)>=600
ORDER BY season, progressive_passes_p90 DESC;

-- 3. Latest-season shortlist with explicit population filters in the view.
SELECT player,minutes,ROUND(pass_completion_pct,1) completion_pct,
 ROUND(progressive_passes_p90,2) progression_p90,
 ROUND(defensive_wins_p90,2) defensive_wins_p90,
 ROUND(screening_score,1) screening_score,score_rank
FROM midfield_shortlist WHERE season='2020/2021'
ORDER BY score_rank,player_id LIMIT 10;

-- 4. Same-player season change (survivorship and playing-style caveats apply).
SELECT * FROM cross_season ORDER BY progression_change DESC;

-- 5. Weight sensitivity on the SAME eligible cohort.
-- Compare baseline 40/20/25/15 to equal weights. A different ranking is expected.
WITH alt AS (
 SELECT *,25*(prog_pct+completion_pct+defensive_pct+pressure_pct) equal_weight_score
 FROM midfield_shortlist
), ranked AS (
 SELECT *,RANK() OVER(PARTITION BY season ORDER BY equal_weight_score DESC) equal_weight_rank
 FROM alt
)
SELECT player,season,score_rank baseline_rank,equal_weight_rank,
 equal_weight_rank-score_rank rank_change
FROM ranked WHERE season='2020/2021' ORDER BY baseline_rank LIMIT 10;
