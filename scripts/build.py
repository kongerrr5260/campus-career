"""Render the same standalone dashboard for private workspaces and GitHub Pages."""
import json, sys, urllib.parse
from pathlib import Path
HERE = Path(__file__).resolve().parent

def build(data, *, demo=False):
    seen=set()
    for j in data['jobs']:
        for key in 'company role url rank seen deadline fit info reason draft tasks'.split():
            if key not in j:
                raise ValueError(key)
        url=urllib.parse.urlsplit(j['url'])
        if not demo and (url.scheme!='https' or not url.hostname or url.username or j['url'] in seen):
            raise ValueError('Invalid or repeated listing')
        seen.add(j['url'])
    fragment=(HERE/'board.html').read_text(encoding='utf8')
    fields={
        'INSTALL': (HERE/'install.html').read_text(encoding='utf8') if demo else '<span>Personal board</span></nav>',
        'MODE':'demo' if demo else 'private',
        'LABEL':'Interactive demo &nbsp; / &nbsp; Summer 2027' if demo else 'Your internship board',
        'ROLES':'Sample roles' if demo else 'Roles',
        'RESET':'Reset demo' if demo else 'Clear filters',
        'FOOT':'Fictional roles · Changes stay in this browser. Nothing is submitted.' if demo else 'Progress is saved in this browser. You submit applications yourself.',
        'DATA':json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
    }
    for key,value in fields.items():
        fragment=fragment.replace(key+'_HERE',value)
    return fragment

def document(data, *, demo=False):
    title='Campus Career · Interactive demo' if demo else 'Campus Career · My board'
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<style>body{margin:0;background:#101017}</style><title>'+title+'</title></head><body>'
            +build(data,demo=demo)+'</body></html>')

if __name__=='__main__':
    demo=sys.argv[1:]==['--demo']
    source=HERE/'sample.json' if demo else Path(sys.argv[1])
    target=HERE.parent/'docs/index.html' if demo else Path(sys.argv[2])
    target.write_text(document(json.loads(source.read_text(encoding='utf8')),demo=demo),encoding='utf8')
