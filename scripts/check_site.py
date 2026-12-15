"""Validate the generated site without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys, json, xml.etree.ElementTree as ET
root = Path(sys.argv[1] if len(sys.argv)>1 else 'public')
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.meta={}; self.title=0; self.h1=0; self.canonical=[]; self.ld=[]; self.in_ld=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='title': self.title+=1
        if tag=='h1': self.h1+=1
        if tag=='meta': self.meta[a.get('name',a.get('property',''))]=a.get('content','')
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href'))
        if tag in ('a','link','script','img'):
            for k in ('href','src'):
                if k in a: self.links.append(a[k])
        if tag=='script' and a.get('type')=='application/ld+json': self.in_ld=True
    def handle_data(self,data):
        if self.in_ld:self.ld.append(data)
    def handle_endtag(self,tag):
        if tag=='script': self.in_ld=False
errors=[]; pages=list(root.rglob('*.html'))
assert len(pages)>=24, f'Only {len(pages)} pages'
for path in pages:
    p=Page();p.feed(path.read_text())
    if p.title!=1 or p.h1!=1 or not p.meta.get('description') or len(p.canonical)!=1: errors.append(f'{path}: missing or duplicate title, heading, description or canonical')
    for ld in p.ld:
        try: json.loads(ld)
        except ValueError: errors.append(f'{path}: invalid structured data')
    for href in p.links:
        u=urlsplit(href)
        if u.scheme or u.netloc or not u.path: continue
        dest=(root/unquote(u.path.lstrip('/'))) if u.path.startswith('/') else (path.parent/unquote(u.path))
        if dest.is_dir(): dest=dest/'index.html'
        if not dest.is_file(): errors.append(f'{path}: broken local link {href}')
for required in ('robots.txt','sitemap.xml','css/site.css','js/site.js','social.png','favicon.png','index.html'):
    if not (root/required).exists(): errors.append(f'Missing {required}')
ET.parse(root/'sitemap.xml')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages, metadata, structured data, internal links, sitemap and static assets')
