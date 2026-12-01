# Football player scouting with SQL

**Question:** Which midfield players in the available 2019/20 and 2020/21 Women's Super League data merit a closer video review for a role combining ball progression and defensive involvement?

The pipeline builds a relational SQLite database from **218 matches, 342 players and 6,016 player appearances**. It computes player-season metrics in SQL and ranks eligible midfielders within each season. In the 2020/21 screen, Angharad James and Ella Jade Mastrantonio rank first and second under the selected weights. These are historical screening results, not present-day transfer recommendations or evidence of financial value.

![Scouting screen](reports/scouting_shortlist.png)

## Explore the work

- [Written findings and limitations](reports/ANALYSIS.md).
- Download and open `reports/dashboard.html` for season, player-search and sorting controls.
- [Learning notebook](notebooks/01_sql_scouting.ipynb) with executed examples.
- [SQL schema](sql/schema.sql), [analysis views](sql/analysis.sql) and [exploratory queries](sql/exploration.sql).
- [Definitions and database grain](DATA_DICTIONARY.md).

## Reproduce

Python 3.10+ and internet access are required on the first run. From this repository's root:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/build.py
python src/present.py
python -m unittest discover -s tests -v
python src/query.py midfield_shortlist --season 2020/2021
```

The build downloads source JSON at the pinned commit, constructs `data/processed/scouting.sqlite`, executes the SQL views, and exports derived results. It retries transient downloads, reuses cached source files and records SHA-256 hashes. `present.py` regenerates the dashboard and analytical summary CSVs. To inspect the database visually, open it in DB Browser for SQLite. To run the notebook interactively, install Jupyter separately in the same environment.

## Screening method

Eligibility requires at least 600 regulation minutes and at least 50% of minutes in matches whose primary observed event position is a midfield role. The position rule is approximate, and is not a reconstructed tactical-position timeline.

SQL computes per-90 rates, completion percentages and within-season percentiles. The heuristic score weights progressive passing 40%, completion 20%, defensive wins 25% and recorded pressures 15%. CTEs make the calculation readable; `PERCENT_RANK` and `RANK` implement the ranking. `cross_season` joins the same player across both seasons.

The screen does not use age, prices, wages, contract length, injury history or current availability. It does not adjust for possession, team strength or exact midfield role. It identifies candidates for further review, not objectively “best” or “undervalued” players. Scores from different seasons have different comparison populations and should not be treated as absolute performance scales.

## Validation

Tests cover stoppage-time clamping, a synthetic substitution-and-dismissal case, database integrity and foreign keys, exposure and pass bounds, and screening eligibility and score arithmetic. These are consistency checks, not independent validation of every provider event.

## Data source and terms

Data supplied by [StatsBomb Open Data](https://github.com/statsbomb/open-data), pinned to the commit in `source_commit.txt`. The official logo is included below. Source terms are retained in `data/STATS_BOMB_LICENSE.pdf`. This is a research portfolio; conclusions are my analysis and are not endorsed by StatsBomb. Source JSON, row-level event exports and the local database are not redistributed in this repository. Run the pipeline to download from the official source and generate them locally. Derived analytical summaries are in `reports/`.

![StatsBomb](reports/statsbomb-logo.png)
