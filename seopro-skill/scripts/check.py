"""Local-only triage. Standard library, Python 3.9+."""
import csv
import json
import math
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlsplit


def clean(text):
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFKC', text).casefold())


def plan(p):
    topic = clean(p['topic'])
    if not topic:
        raise ValueError('empty topic')
    matches = []
    for page in p['inventory']:
        name = clean(page['title'])
        ratio = SequenceMatcher(None, topic, name).ratio()
        if name and (ratio >= .68 or topic in name or name in topic):
            matches.append(page)
    same = [x for x in matches if p.get('intent') and x.get('intent') == p['intent']]
    decision = 'CREATE'
    if len(same) > 1:
        decision = 'MERGE'
    elif same:
        decision = 'REFRESH' if same[0].get('gap') else 'SKIP'
    return dict(candidate=decision, overlaps=matches, manual_review=True,
                incomplete=not (p.get('inventory_complete') and p.get('demand_evidence') and p.get('intent')))


def valid(url):
    a = urlsplit(url)
    return a.scheme in ('http','https') and bool(a.hostname) and not a.username and not a.password


def qa(p, article):
    errors = []
    if len(re.findall(r'^#\s+\S',article,re.M)) != 1:
        errors.append('expected one H1')
    if re.search(r'\[FIGURE \d+ HERE\]|IMAGE_PROMPT|\bTODO\b|待补图|待核实|\]\(\s*#?\s*\)',article,re.I):
        errors.append('placeholder')
    if article.count('```') % 2:
        errors.append('unclosed fence')
    claims = {c['id']:c for c in p['claims']}
    if len(claims) != len(p['claims']):
        errors.append('duplicate claim id')
    if not valid(p['site']):
        errors.append('invalid site')
    allowed = set(p['approved_links'])
    for key in p['used_claims']:
        c = claims.get(key,{})
        if (c.get('status') != 'verified' or not valid(c.get('source','')) or
            not all(c.get(k) for k in ('claim','scope','support','checked'))):
            errors.append('missing evidence: '+key)
        elif date.fromisoformat(c['checked']) > date.today() or (c.get('expires') and date.fromisoformat(c['expires']) < date.today()):
            errors.append('invalid evidence date: '+key)
        else:
            allowed.add(c['source'])
    images = set()
    for image,label,url in re.findall(r'(!?)\[([^\]]*)\]\(([^)]*)\)',article):
        if not label.strip() or not valid(url):
            errors.append('missing label or invalid destination')
        if image:
            images.add(url)
        elif url not in allowed:
            errors.append('unapproved link')
    if set(p['required_images']) - images:
        errors.append('missing image')
    return dict(errors=errors, image_count=len(images), human_review_required=True)


def metrics(path):
    buckets = defaultdict(list)
    seen = set()
    with open(path,encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            k,s = row['kind'], row['platform'].strip()
            date.fromisoformat(row['date'])
            if not s or k not in ('search','ai'):
                raise ValueError('invalid source')
            key = (k,s,row['run_id']) if k=='ai' else (k,s,row['date'],row['url'])
            if key in seen:
                raise ValueError('duplicate observation')
            seen.add(key)
            if k=='ai':
                if not row['question'].strip() or not row['run_id'].strip() or any(row[i] not in ('0','1') for i in ('mentioned','recommended','cited')):
                    raise ValueError('incomplete answer')
            else:
                x,y = int(row['clicks']),int(row['impressions'])
                z = float(row['position'] or 1)
                if not row['url'] or x<0 or y<0 or z<=0 or not math.isfinite(z):
                    raise ValueError('invalid search row')
            buckets[k,s].append(row)
    if not buckets:
        raise ValueError('empty file')
    out=[]
    for (k,s),rows in buckets.items():
        r=dict(kind=k,platform=s,observations=len(rows))
        if k=='ai':
            for key in ('mentioned','recommended','cited'):
                r[key+'_rate']=sum(int(x[key]) for x in rows)/len(rows)
        else:
            clicks=sum(int(x['clicks']) for x in rows)
            n=sum(int(x['impressions']) for x in rows)
            full=all(x['position'] or not int(x['impressions']) for x in rows)
            pos=sum(float(x['position'] or 0)*int(x['impressions']) for x in rows)
            r.update(clicks=clicks,impressions=n,ctr=clicks/n if n else None,position=pos/n if n and full else None)
        out.append(r)
    return out


if __name__=='__main__':
    cmd,path,*args=sys.argv[1:]
    if cmd=='metrics':
        result=metrics(path)
    else:
        p=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        if cmd=='plan':
            result=plan(p)
        elif cmd=='qa':
            result=qa(p,Path(args[0]).read_text(encoding='utf-8'))
        else:
            sys.exit('Use plan PROJECT, qa PROJECT ARTICLE, or metrics CSV')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if cmd=='qa' and result['errors']:
        sys.exit(1)
