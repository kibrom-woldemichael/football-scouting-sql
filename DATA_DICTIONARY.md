# Data dictionary

| Table or view | Grain | Key and purpose |
| --- | --- | --- |
| teams | One team | team_id; team name |
| players | One player | player_id; provider display name |
| matches | One match | match_id; season, date, teams, final score |
| player_match | One player appearance | match_id + player_id; team, primary observed position, exposure and event counts |
| player_season | One player and season | player_id + season; totals and per-90 metrics across clubs |
| midfield_shortlist | One eligible player and season | SQL percentiles, heuristic screening score and season rank |
| cross_season | One player eligible in both seasons | Previous and later metrics and change |
| coverage | One season | Included matches, players, appearances and exposure |

## Metric definitions

**Minutes:** regulation exposure reconstructed from Starting XI, Substitution and Red Card/Second Yellow events. Each half is clamped at 45 minutes; stoppage is excluded. A starter subbed at 60 receives 60 minutes; the replacement receives 30. Dismissed players stop accruing exposure. Event counts include stoppage, so the per-90 denominator is a regulation-time convention and is not exact wall-clock event exposure. No claim is made about injury absence that is not captured as a substitution or dismissal.

**Position and midfield share:** each appearance's position is the most frequent position label among that player's on-ball/recorded events. A midfield appearance contains 'Midfield' in that label. Midfield share is minutes in those appearances divided by all minutes. This includes wide, attacking and defensive midfield; playing style differs across these roles. Players with no observed position are Unknown. Tactical shifts are not reconstructed, so this is an approximation.

**Pass completion:** completed passes / attempted passes × 100, with failed passes identified by an outcome field. This includes set-piece passes; null completion denominators stay null rather than becoming zero.

**Progressive pass:** a completed pass excluding Corner, Free Kick, Throw-in, Goal Kick and Kick Off types, which reduces Euclidean distance to the centre of the opposition goal by at least 10 metres. Provider coordinates are converted using an assumed 105 × 68 metre pitch. This project-specific definition differs from some providers' zone-dependent thresholds.

**Defensive wins:** successful interceptions plus successful tackle-type duels. Successful outcome names are Won, Success, Success In Play or Success Out. Other interceptions and unsuccessful duels are excluded. This is not every defensive action or every ball recovery.

**Pressures:** counts of recorded Pressure events, not proof that the player won the ball or that a team successfully pressed.

**xG:** StatsBomb's supplied expected-goals value for Shot events, including penalties. Goals are shot outcomes named Goal; own goals are excluded. No model is fitted in this project.

**Per 90:** count × 90 / minutes. SQL aggregates event counts and exposure before division, rather than averaging per-match rates.

**Percentiles and ranks:** `PERCENT_RANK` uses the eligible cohort in the same season; a cohort with one candidate would yield zero percentiles. `RANK` gives equal scores equal ranks. The default score weights are heuristic and not fitted to future performance. Player-season aggregation merges club spells; use player_match.team_id for club-specific analysis.

**Coverage:** 87 available matches in 2019/20 and 131 in 2020/21 at the pinned source snapshot. Availability in the source is not proof of complete fixture coverage. Different season coverage and opposition samples affect comparability. These data are historical.
