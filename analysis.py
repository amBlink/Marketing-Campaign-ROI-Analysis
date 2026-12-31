import csv, sqlite3
from pathlib import Path
ROOT=Path(__file__).parent

def load():
    with (ROOT/'campaigns.csv').open() as f:
        return list(csv.DictReader(f))

def summarize(rows):
    spend=sum(int(r['spend']) for r in rows); revenue=sum(int(r['revenue']) for r in rows); conversions=sum(int(r['conversions']) for r in rows)
    return spend,revenue,conversions, revenue/spend if spend else 0, (revenue-spend)/spend if spend else 0

if __name__=='__main__':
    rows=load(); db=sqlite3.connect(':memory:'); db.executescript((ROOT/'schema.sql').read_text()); db.executemany('INSERT INTO campaigns VALUES (:week,:channel,:impressions,:clicks,:conversions,:spend,:revenue)',rows)
    for channel in sorted({r['channel'] for r in rows}):
        print(channel,summarize([r for r in rows if r['channel']==channel]))
    print('Total',summarize(rows)); print(db.execute((ROOT/'queries.sql').read_text()).fetchall())
