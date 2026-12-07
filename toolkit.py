"""Offline review toolkit. No external calls."""
import csv,json,argparse
def analyze(rows):
    gaps=[]; verified=0
    for r in rows:
        if not r['answer_id'] or not r['claim'] or r['verified'] not in ('0','1'): raise ValueError('Invalid claim')
        if r['source_id'] and r['verified']=='1': verified+=1
        else: gaps.append(dict(answer_id=r['answer_id'],claim=r['claim']))
    return dict(claims=len(rows),verified_claims=verified,gaps=gaps,coverage=verified/len(rows) if rows else None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); a=p.parse_args()
    with open(a.input,encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    print(json.dumps(analyze(rows),indent=2))
if __name__=='__main__': main()
