"""Build portable, individually installable skills using a positive file list."""
from pathlib import Path
import zipfile
import json
import hashlib
import shutil

base=Path(__file__).resolve().parent
names=['seopro-skill','geopro-skill']
shared=['scripts/check.py','scripts/page.py','references/workflow.md','references/metrics.md','templates/project.json','templates/platform.md','templates/metrics.csv','templates/illustration.md','templates/page.html']
extras=['README.md','README.zh-CN.md','LICENSE','CHANGELOG.md','.gitignore','bundle.py','tests/test.py','examples/walkthrough.md']
def sync():
    for name in names:
        for rel in shared+['LICENSE']:
            target=base/name/rel
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(base/('shared' if rel!='LICENSE' else '')/rel,target)

def archive(name,files,prefix=''):
    path=base.parent/(name+'.zip')
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        for rel in sorted(files):
            p=base/rel
            if p.is_symlink() or base not in p.resolve().parents:
                raise ValueError(rel)
            z.writestr(prefix+rel,p.read_bytes())
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None and len(z.namelist())==len(files)
    print(hashlib.sha256(path.read_bytes()).hexdigest(),path.name,sep="  ")

if __name__=='__main__':
    sync()
    allfiles=extras+['shared/'+s for s in shared]
    for name in names:
        refs=['search'] if name=='seopro-skill' else ['answers','platforms']
        files=[name+'/'+x for x in shared+['SKILL.md','agents/openai.yaml','LICENSE']+['references/'+r+'.md' for r in refs]]
        archive(name,files)
        allfiles+=files
    archive('SEO-GEO-skills-Pro',allfiles,'SEO-GEO-skills-Pro/')
