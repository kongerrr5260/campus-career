import json,sys,pathlib,urllib.parse
P=pathlib.Path
def build(data):
 seen=set()
 for j in data['jobs']:
  for key in 'company role url rank seen deadline fit info reason draft tasks'.split():
   if key not in j:raise ValueError(key)
  url=urllib.parse.urlsplit(j['url'])
  if url.scheme!='https' or not url.hostname or url.username or j['url'] in seen:raise ValueError('Invalid or repeated listing')
  seen.add(j['url'])
 return P(__file__).with_name('board.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c'))
if __name__=='__main__':
 P(sys.argv[2]).write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Campus Club</title>'+build(json.loads(P(sys.argv[1]).read_text(encoding='utf8'))),encoding='utf8')
