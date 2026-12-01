"""Quick inspect: python src/query.py midfield_shortlist --season 2020/2021"""
from pathlib import Path
import argparse,sqlite3
import pandas as pd
p=argparse.ArgumentParser();p.add_argument('view',choices=['coverage','midfield_shortlist','cross_season','player_season']);p.add_argument('--season');a=p.parse_args()
c=sqlite3.connect(Path(__file__).resolve().parents[1]/'data/processed/scouting.sqlite')
sql=f'SELECT * FROM {a.view}'
params=[]
if a.season:
 if a.view not in ('midfield_shortlist','player_season','coverage'):p.error('Season filter not available on this view')
 sql+=' WHERE season=?';params=[a.season]
if a.view=='midfield_shortlist':sql+=' ORDER BY season,score_rank,player_id'
print(pd.read_sql_query(sql,c,params=params).to_string(index=False));c.close()
