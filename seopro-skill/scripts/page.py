"""Inspect a saved HTML response. Does not make requests or execute scripts."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.body = False
        self.text = []
        self.info = dict(title='',description='',canonical=[],robots=[],h1=0,
                         images_without_alt=0,json_ld_blocks=0)
        self.title = False

    def handle_starttag(self,tag,attrs):
        a = {k:v or '' for k,v in attrs}
        if tag=='body':
            self.body=True
        if tag=='title':
            self.title=True
        if tag in ('script','style','template'):
            self.skip+=1
        if tag=='script' and a.get('type','').lower()=='application/ld+json':
            self.info['json_ld_blocks']+=1
        if tag=='link' and 'canonical' in a.get('rel','').lower().split():
            self.info['canonical'].append(a.get('href',''))
        if tag=='meta':
            name=a.get('name','').lower()
            if name=='description':
                self.info['description']=a.get('content','')
            if name in ('robots','googlebot','bingbot'):
                self.info['robots'].append([name,a.get('content','')])
        if tag=='h1':
            self.info['h1']+=1
        if tag=='img' and 'alt' not in a:
            self.info['images_without_alt']+=1

    def handle_endtag(self,tag):
        if tag=='title':
            self.title=False
        if tag=='body':
            self.body=False
        if tag in ('script','style','template'):
            self.skip=max(self.skip-1,0)

    def handle_data(self,data):
        if self.title:
            self.info['title']+=data
        if self.body and not self.skip:
            self.text.append(data)


if __name__=='__main__':
    p=Page()
    p.feed(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
    p.close()
    print(json.dumps(dict(p.info,raw_body_nonspace=len(''.join(''.join(p.text).split()))),ensure_ascii=False,indent=2))
