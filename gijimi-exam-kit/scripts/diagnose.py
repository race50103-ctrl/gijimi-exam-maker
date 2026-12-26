"""Compute anonymous group summaries, per-concept risk and repeat observations."""
import argparse
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from math import isfinite

def check(ok, message):
    if not ok:
        raise ValueError(message)

def count(v):
    return type(v) is int and v >= 0

def number(v):
    return type(v) in (int, float) and isfinite(v)

def stats(n, w, b):
    check(all(map(count, (n,w))) and w<=n and (b is None or count(b) and b<=w),
          '需滿足 0 ≤ 空白 ≤ 未答對 ≤ 有效人次')
    return dict(n=n, wrong=w, blank=b, error_pct=round(100*w/n,2) if n else None,
                correct_pct=round(100*(n-w)/n,2) if n else None, high=10*w>3*n)

def summarize(items):
    agg = defaultdict(list)
    for r in items:
        agg[r['concept']].append(r)
    concepts = []
    for label, rows in agg.items():
        total = lambda k: sum(x[k] for x in rows)
        s = stats(total('n'), total('wrong'), None if any(x['blank'] is None for x in rows) else total('blank'))
        if s['wrong']:
            concepts.append(dict(concept=label, **s, items=[x['id'] for x in rows]))
    key = lambda r: (-Fraction(r['wrong'],r['n']), -r['wrong'],r['concept'])
    ranked=sorted(concepts,key=key)
    teach=[]
    for c in ranked:
        candidates=[r for r in agg[c['concept']] if r['wrong']]
        teach.append(sorted(candidates,key=key)[0]['id'])
    return dict(items=items, concepts=ranked, top5=ranked[:5], discuss=teach[:3])

def analyze(data):
    group=data['cohort']
    check(isinstance(group,str) and group.strip() and isinstance(data['exam'],str) and data['exam'].strip(),'需班級科目代碼及考次')
    threshold=data.get('threshold',80)
    check(number(threshold) and 0<=threshold<=100,'百分制門檻錯誤')
    items={}
    for item in data['items']:
        q=item['id']
        check(isinstance(q,str) and q.strip() and q not in items and isinstance(item['concept'],str) and item['concept'].strip(),'題號重複、非字串或缺觀念')
        items[q]=dict(id=q, concept=item['concept'])
    check(items,'缺題目')
    out=dict(cohort=group, exam=data['exam'], threshold=threshold, groups={})
    if 'papers' in data:
        check('counts' not in data,'明細與彙總不可重複匯入')
        papers=data['papers']
        check(papers,'無有效考卷')
        for p in papers:
            check(number(p['score']) and p['score']>=0,'需有效分數')
            check(set(p['marks'])==set(items) and set(p['marks'].values())<=set('CWBX'),'每題需標記 C/W/B/X')
        low=[p for p in papers if p['score']<threshold]
        out.update(present=len(papers),below=len(low),mean=round(sum(p['score'] for p in papers)/len(papers),2),
                   pass_pct=round(100*(len(papers)-len(low))/len(papers),2))
        for name, rows in [('all',papers),('low',low)]:
            result=[]
            for q,item in items.items():
                marks=[p['marks'][q] for p in rows]
                result.append(dict(**item,**stats(len(rows)-marks.count('X'),marks.count('W')+marks.count('B'),marks.count('B'))))
            out['groups'][name]=summarize(result)
    else:
        groups=data['counts']
        check(groups and set(groups)<= {'all','low'},'組別只接受 all 或 low')
        for name, records in groups.items():
            result=[]
            check(records and set(records)<=set(items),'彙總題號未配對')
            for q,v in records.items():
                s=stats(v['n'],v['wrong'],v.get('blank'))
                if 'low' in groups and 'all' in groups and q in groups['low'] and q in groups['all']:
                    a,b=groups['all'][q],groups['low'][q]
                    check(b['wrong']<=a['wrong'] and b['n']-b['wrong']<=a['n']-a['wrong'],'兩組人數矛盾 '+q)
                    if a.get('blank') is not None and b.get('blank') is not None:
                        check(b['blank']<=a['blank'] and b['wrong']-b['blank']<=a['wrong']-a['blank'],'空白或錯答人數矛盾 '+q)
                result.append(dict(**items[q],**s))
            out['groups'][name]=summarize(result)
    return out

def archive(result,prior):
    check(prior.get('cohort')==result['cohort'],'不同班級、學期或科目應分檔')
    records=prior.get('exams',{})
    check(result['exam'] not in records,'考次已存在，請先核對差異，不自動覆寫')
    records[result['exam']]={'threshold':result['threshold'],'groups':{k:v['items'] for k,v in result['groups'].items()}}
    history=defaultdict(list)
    for exam,r in records.items():
        for group,rows in r['groups'].items():
            for c in summarize(rows)['concepts']:
                if c['high']:
                    history[(group, r['threshold'] if group=='low' else None, c['concept'])].append(exam)
    return dict(cohort=result['cohort'],exams=records,
                frequent=[dict(group=g,threshold=t,concept=c,exams=ex) for (g,t,c),ex in
                          sorted(history.items(),key=lambda pair:-len(pair[1]))])

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source')
    p.add_argument('--prior')
    p.add_argument('--save')
    args=p.parse_args()
    result=analyze(read(args.source))
    if args.prior or args.save:
        bundle=archive(result,read(args.prior) if args.prior else dict(cohort=result['cohort']))
        if args.save:
            with open(args.save,'x',encoding='utf-8') as f:
                json.dump(bundle,f,ensure_ascii=False,indent=2)
        result['frequent']=bundle['frequent']
    print(json.dumps(result,ensure_ascii=False,indent=2))
