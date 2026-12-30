import sys,json,tempfile,subprocess
from pathlib import Path
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'shared/scripts'))
import check
t=base/'shared/templates'
p=json.loads((t/'project.json').read_text())
a=(t/'illustration.md').read_text()
item=p['inventory'][0]
for records,want in [([], 'CREATE'),([item],'REFRESH'),([dict(item,gap='')],'SKIP'),([item,dict(item,url='https://example.org/b')],'MERGE')]:
    assert check.plan(dict(p,inventory=records))['candidate']==want
assert check.plan(dict(p,inventory_complete=False))['incomplete']
assert not check.qa(p,a)['errors']
for extra in ['[FIGURE 1 HERE]','[x](#)','[x](https://example.net)','![](https://example.org/a)','\n# Second','```']:
    assert check.qa(p,a+extra)['errors']
for update in [dict(used_claims=['missing']),dict(required_images=['https://example.org/x']),dict(claims=[dict(p['claims'][0],expires='2020-01-01')])]:
    assert check.qa(dict(p,**update),a)['errors']
r,s=check.metrics(t/'metrics.csv')
assert r['ctr']==.025 and r['position']==5.5 and s['cited_rate']==.5
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)/'x.csv'
    lines=(t/'metrics.csv').read_text().splitlines()
    f.write_text('\n'.join([lines[0],lines[1],lines[1]]))
    try:check.metrics(f)
    except ValueError:pass
    else:raise AssertionError('duplicate')
    f.write_text('\n'.join([lines[0],lines[1].replace('2,100,5','0,0,')]))
    assert check.metrics(f)[0]['ctr'] is None
for d in base.glob('*pro-skill'):
    for f in (base/'shared').rglob('*'):
        if f.is_file() and '__pycache__' not in f.parts:
            assert f.read_bytes()==(d/f.relative_to(base/'shared')).read_bytes()
    report=json.loads(subprocess.check_output([sys.executable,'scripts/page.py','templates/page.html'],cwd=d))
    assert report['h1']==1 and report['raw_body_nonspace']>0
print('Offline checks passed')
