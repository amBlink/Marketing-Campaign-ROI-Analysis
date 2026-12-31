import unittest,sqlite3
from analysis import load,summarize,ROOT
class TestCampaigns(unittest.TestCase):
 def test_totals(self):
  rows=load(); self.assertEqual(len(rows),48); self.assertEqual(summarize(rows)[:3],(717012,1786700,1615))
 def test_sql(self):
  db=sqlite3.connect(':memory:'); db.executescript((ROOT/'schema.sql').read_text()); db.executemany('INSERT INTO campaigns VALUES (:week,:channel,:impressions,:clicks,:conversions,:spend,:revenue)',load()); result=db.execute((ROOT/'queries.sql').read_text()).fetchall(); self.assertEqual(result[0][0],'Email'); self.assertEqual(sum(r[1] for r in result),717012)
if __name__=='__main__': unittest.main()
