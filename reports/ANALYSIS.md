# Midfield scouting analysis

The screen ranks Angharad James first in the 2020/21 eligible cohort under the selected 40/20/25/15 weights. She combines 1,980 regulation minutes with high within-cohort progression and defensive involvement. This is a reason to inspect her actions on video in their team context, rather than a recommendation to recruit her today.

| Player | Minutes | Progressive passes per 90 | Score | Rank |
| --- | ---: | ---: | ---: | ---: |
| Angharad James | 1980 | 8.59 | 85.3 | 1 |
| Ella Jade Mastrantonio | 921 | 5.96 | 81.6 | 2 |
| Abbey-Leigh Stringer | 693 | 5.07 | 79.8 | 3 |
| Lia Wälti | 1568 | 11.88 | 78.3 | 4 |
| So-Yun Ji | 1312 | 9.26 | 77.5 | 5 |

The cohort includes 45 eligible player-seasons in 2019/20 and 62 in 2020/21. Eligible means 600+ minutes and at least 50% approximate midfield exposure. Those rules reduce small-sample noise, but do not make the groups identical in role or team context.

Lia Wälti's 11.88 progressive passes per 90 exceed James's 8.59 in 2020/21, while the composite screen ranks Wälti fourth. This illustrates a trade-off: the aggregate score values defensive activity and completion alongside progression. It is not simply a passing leaderboard.

## Sensitivity and further review

`weight_sensitivity.csv` compares the default ranking with equal weights, using the same eligible population. `sql/exploration.sql` contains the corresponding SQL. Before recruitment use, test more midfield-specific role groups, higher minutes thresholds and possession adjustments, then examine match video and availability. A rank change is a useful sign that “best” depends on the role definition and analyst's assumptions.

A player present in both seasons can be examined through `cross_season`. Changes in progression may reflect a different club, role, opposition sample or team possession as well as player development. Restricting to players in both seasons also introduces survivorship selection.

## Limits

These are historical WSL samples, with 87 and 131 available matches respectively. Minutes exclude stoppage while event counts include it. Position is estimated from the most frequent event position per appearance, and tactical shifts are not reconstructed. Pressures are activity counts, not measured pressing success. No transfer costs, wages, contracts, age or current availability are included, so the analysis cannot establish financial value or suitability for men's Premier League recruitment.

Data source: StatsBomb Open Data. All numerical results can be regenerated from the pinned data snapshot.

![StatsBomb](statsbomb-logo.png)
