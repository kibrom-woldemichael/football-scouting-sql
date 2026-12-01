-- SQLite 3.25+ window functions. Grain: one row per player and season,
-- combining clubs after transfers; team spells remain in player_match.
DROP VIEW IF EXISTS player_season;
CREATE VIEW player_season AS
SELECT p.player_id,p.player,m.season,COUNT(*) appearances,
 ROUND(SUM(pm.minutes),2) minutes,
 SUM(CASE WHEN pm.position LIKE '%Midfield%' THEN pm.minutes ELSE 0 END)/SUM(pm.minutes) midfield_share,
 SUM(pm.passes) passes,SUM(pm.completed_passes) completed_passes,
 100.0*SUM(pm.completed_passes)/NULLIF(SUM(pm.passes),0) pass_completion_pct,
 90.0*SUM(pm.progressive_passes)/SUM(pm.minutes) progressive_passes_p90,
 90.0*SUM(pm.pressures)/SUM(pm.minutes) pressures_p90,
 90.0*SUM(pm.interceptions+pm.tackles_won)/SUM(pm.minutes) defensive_wins_p90,
 90.0*SUM(pm.xg)/SUM(pm.minutes) xg_p90,
 SUM(pm.goals) goals
FROM player_match pm JOIN players p USING(player_id) JOIN matches m USING(match_id)
GROUP BY p.player_id,p.player,m.season;

DROP VIEW IF EXISTS midfield_shortlist;
CREATE VIEW midfield_shortlist AS
WITH eligible AS (
 SELECT * FROM player_season WHERE minutes>=600 AND midfield_share>=0.5
), percentiles AS (
 SELECT *,PERCENT_RANK() OVER(PARTITION BY season ORDER BY progressive_passes_p90) prog_pct,
 PERCENT_RANK() OVER(PARTITION BY season ORDER BY pass_completion_pct) completion_pct,
 PERCENT_RANK() OVER(PARTITION BY season ORDER BY defensive_wins_p90) defensive_pct,
 PERCENT_RANK() OVER(PARTITION BY season ORDER BY pressures_p90) pressure_pct
 FROM eligible
), scored AS (
 SELECT *,100*(0.4*prog_pct+0.2*completion_pct+0.25*defensive_pct+0.15*pressure_pct) screening_score
 FROM percentiles
)
SELECT *,RANK() OVER(PARTITION BY season ORDER BY screening_score DESC) score_rank
FROM scored;

DROP VIEW IF EXISTS cross_season;
CREATE VIEW cross_season AS
SELECT a.player_id,a.player,a.season previous_season,b.season later_season,
 a.minutes previous_minutes,b.minutes later_minutes,
 a.progressive_passes_p90 previous_progression,b.progressive_passes_p90 later_progression,
 b.progressive_passes_p90-a.progressive_passes_p90 progression_change,
 a.screening_score previous_score,b.screening_score later_score
FROM midfield_shortlist a JOIN midfield_shortlist b ON a.player_id=b.player_id
WHERE a.season='2019/2020' AND b.season='2020/2021';

DROP VIEW IF EXISTS coverage;
CREATE VIEW coverage AS
SELECT m.season,COUNT(DISTINCT m.match_id) matches,
 COUNT(DISTINCT pm.player_id) players,COUNT(*) player_appearances,
 ROUND(SUM(pm.minutes),2) player_minutes
FROM matches m JOIN player_match pm USING(match_id) GROUP BY m.season;
