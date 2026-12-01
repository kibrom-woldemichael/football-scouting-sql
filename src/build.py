from statsbomb import *

def main():
    matches=[]
    (REPORT/'statsbomb-logo.png').write_bytes(fetch('img/SB - Icon Lockup - Colour positive.png'))
    (ROOT/'data/STATS_BOMB_LICENSE.pdf').write_bytes(fetch('LICENSE.pdf'))
    for cid,sid in [(37,42),(37,90)]:
        mm=fetch(f'data/matches/{cid}/{sid}.json')
        for m in mm:
            matches.append(m)
    print(f'Downloading {len(matches)} event files',flush=True)
    with ThreadPoolExecutor(max_workers=10) as ex:
        fs={ex.submit(fetch,f'data/events/{m["match_id"]}.json'):m for m in matches}
        allrows=[];mr=[];tactical=None
        for i,f in enumerate(as_completed(fs),1):
            m=fs[f];events=f.result();rows=player_rows(events,m);allrows.extend(rows)
            mr.append(dict(match_id=m['match_id'],season=m['season']['season_name'],competition=m['competition']['competition_name'],match_date=m['match_date'],home_team_id=m['home_team']['home_team_id'],home_team=m['home_team']['home_team_name'],away_team_id=m['away_team']['away_team_id'],away_team=m['away_team']['away_team_name'],home_score=m['home_score'],away_score=m['away_score']))
            if i%30==0:print(f'Processed {i}/{len(matches)}',flush=True)
    pm=pd.DataFrame(allrows).sort_values(['match_id','player_id']);md=pd.DataFrame(mr).sort_values('match_id')
    scouting=pm[pm.match_id!=3754261].copy()
    conn=sqlite3.connect(OUT/'scouting.sqlite')
    conn.executescript('DROP TABLE IF EXISTS player_match; DROP TABLE IF EXISTS matches; DROP TABLE IF EXISTS players; DROP TABLE IF EXISTS teams;')
    conn.executescript((ROOT/'sql/schema.sql').read_text())
    teams={}
    for m in mr:teams[m['home_team_id']]=m['home_team'];teams[m['away_team_id']]=m['away_team']
    conn.executemany('INSERT INTO teams VALUES (?,?)',sorted(teams.items()))
    players=pm[['player_id','player']].drop_duplicates('player_id').sort_values('player_id')
    conn.executemany('INSERT INTO players VALUES (?,?)',list(players.itertuples(index=False,name=None)))
    md.to_sql('matches',conn,if_exists='append',index=False)
    scouting.drop(columns='player').to_sql('player_match',conn,if_exists='append',index=False)
    conn.execute('PRAGMA foreign_keys=ON');assert not conn.execute('PRAGMA foreign_key_check').fetchall()
    conn.executescript((ROOT/'sql/analysis.sql').read_text())
    for view in ['player_season','midfield_shortlist','cross_season','coverage']:
        pd.read_sql_query(f'SELECT * FROM {view}',conn).to_csv(OUT/f'{view}.csv',index=False)
    md.to_csv(OUT/'matches.csv',index=False);scouting.to_csv(OUT/'player_match.csv',index=False)
    shortlist=pd.read_sql("SELECT * FROM midfield_shortlist WHERE season='2020/2021' ORDER BY score_rank,player_id LIMIT 10",conn)
    fig,ax=plt.subplots(figsize=(10,5));lab=shortlist.player+' ('+shortlist.season+')';ax.barh(lab.iloc[::-1],shortlist.screening_score.iloc[::-1],color='#2463a7');ax.set(xlabel='Heuristic screening score (0–100)',title='WSL 2020/21 midfield candidates | 600+ minutes');fig.tight_layout();fig.savefig(REPORT/'scouting_shortlist.png',dpi=160);plt.close(fig)
    from PIL import Image
    logo=Image.open(REPORT/'statsbomb-logo.png').convert('RGBA');logo.thumbnail((180,50))
    for chart in ['scouting_shortlist.png']:
        im=Image.open(REPORT/chart).convert('RGB');canvas=Image.new('RGB',(im.width,im.height+70),'white');canvas.paste(im,(0,0));canvas.paste(logo,(im.width-logo.width-20,im.height+10),logo);canvas.save(REPORT/chart)

    results={'coverage':pd.read_sql('SELECT * FROM coverage',conn).to_dict('records'),'top_candidates_2020_21':shortlist.head(5).to_dict('records'),'player_match_rows':len(scouting),'players':int(scouting.player_id.nunique()),'source_commit':COMMIT}
    (REPORT/'results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
    (ROOT/'data/source_manifest.json').write_text(json.dumps({'commit':COMMIT,'files':dict(sorted(MANIFEST.items()))},indent=2))
    conn.close();print(json.dumps(results,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
