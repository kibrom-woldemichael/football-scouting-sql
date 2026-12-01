"""Meaningful checks on exposure, relational integrity and published metrics."""
import json,sqlite3,sys,unittest
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from statsbomb import nominal,player_rows
class ExposureTests(unittest.TestCase):
 def test_stoppage_does_not_inflate_regulation_minutes(self):
  self.assertEqual(nominal({'period':1,'minute':48,'second':30}),45)
  self.assertEqual(nominal({'period':2,'minute':96,'second':0}),90)
 def test_substitution_and_dismissal(self):
  def e(kind,pid,minute,**kw):
   return dict(type={'name':kind},team={'id':1,'name':'A'},player={'id':pid,'name':str(pid)},period=2 if minute>=45 else 1,minute=minute,second=0,**kw)
  lineup=[{'player':{'id':1,'name':'1'}},{'player':{'id':2,'name':'2'}}]
  events=[e('Starting XI',1,0,tactics={'lineup':lineup}),e('Substitution',1,60,substitution={'replacement':{'id':3,'name':'3'}}),e('Bad Behaviour',2,75,bad_behaviour={'card':{'name':'Red Card'}})]
  rows=player_rows(events,{'match_id':1});mins={r['player_id']:r['minutes'] for r in rows}
  self.assertEqual(mins,{1:60,2:75,3:30})
class OutputTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.db=sqlite3.connect(ROOT/'data/processed/scouting.sqlite')
 @classmethod
 def tearDownClass(cls):cls.db.close()
 def test_integrity(self):
  self.assertEqual(self.db.execute('PRAGMA integrity_check').fetchone()[0],'ok')
  self.assertEqual(self.db.execute('PRAGMA foreign_key_check').fetchall(),[])
 def test_exposure_bounds_and_no_duplicate_players(self):
  self.assertEqual(self.db.execute('SELECT COUNT(*) FROM player_match WHERE minutes<=0 OR minutes>90.001 OR completed_passes>passes OR progressive_passes>completed_passes').fetchone()[0],0)
  self.assertEqual(self.db.execute('SELECT COUNT(*) FROM (SELECT match_id,team_id,SUM(minutes) mins FROM player_match GROUP BY match_id,team_id HAVING mins>990.01 OR mins<800)').fetchone()[0],0)
 def test_scouting_eligibility_and_score(self):
  s=pd.read_sql('SELECT * FROM midfield_shortlist',self.db)
  self.assertTrue((s.minutes>=600).all());self.assertTrue((s.midfield_share>=.5).all());self.assertTrue(s.screening_score.between(0,100).all())
  row=s.iloc[0]
  self.assertAlmostEqual(row.screening_score,100*(.4*row.prog_pct+.2*row.completion_pct+.25*row.defensive_pct+.15*row.pressure_pct))
if __name__=='__main__':unittest.main()
