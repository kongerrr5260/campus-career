import os,sys,json,subprocess as sp,pathlib,secrets
from pathlib import Path
os.umask(0o077)
root=Path(sys.argv[1]).resolve()
if not (root/'.campus-v2').exists():sys.exit('Run setup first')
check='--check' in sys.argv
tmp=__import__('tempfile').TemporaryDirectory() if check else None
out=Path(tmp.name) if check else root
os.chdir(root)
sys.path.insert(0,str(root/'internio/back'))
os.environ.update(DJANGO_SETTINGS_MODULE='back.settings',SECRET_KEY=secrets.token_urlsafe(48))
import django
from django.conf import settings
settings.DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':str(out/'internio.sqlite3')}}
settings.EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend'
import django.contrib.postgres.fields as fields
from django.db import models,connection,transaction
original_array=fields.ArrayField
fields.ArrayField=lambda base_field,**opts:models.JSONField(**opts)
django.setup()
fields.ArrayField=original_array
from Scraper.models import JobListings,Emails
from Scraper.serializers import JobListingSerializer
with connection.schema_editor() as editor:
 for model in [Emails,JobListings]:
  if model._meta.db_table not in connection.introspection.table_names():editor.create_model(model)
class MCP:
 def __init__(self,args):
  self.p=sp.Popen(['node',*args],stdin=sp.PIPE,stdout=sp.PIPE,text=True)
  self.i=0
  self.call('initialize',dict(protocolVersion='2025-06-18',capabilities={},clientInfo=dict(name='Campus',version='1')))
  self.call('notifications/initialized',{},True)
 def call(self,method,params={},notify=False):
  self.i+=1
  msg=dict(jsonrpc='2.0',method=method,params=params)
  if not notify:msg['id']=self.i
  print(json.dumps(msg),file=self.p.stdin,flush=True)
  if notify:return
  for line in self.p.stdout:
   r=json.loads(line)
   if r.get('id')==self.i:
    if 'error' in r:raise ValueError(r['error'])
    return r['result']
  raise RuntimeError('MCP stopped')
 def tool(self,name,**args):
  r=self.call('tools/call',dict(name=name,arguments=args))
  if r.get('isError'):raise ValueError(r)
  return r['content'][0]['text']
 def close(self):self.p.stdin.close();self.p.wait(timeout=10)
agent=MCP(["--input-type=module","-e","import {runMcpServer} from './job-application-agent/installer/src/mcp-server.mjs';await runMcpServer()"])
schema=next(t['inputSchema'] for t in agent.call('tools/list')['tools'] if t['name']=='apply_review_prompt')

from build import build
data=json.loads(Path('jobs.json').read_text(encoding='utf8'))
if check:
 data=dict(title='Test',jobs=[dict(company='Example',role='Intern '+str(i),url='https://example.org/jobs/'+str(i),rank=i,seen='',deadline='',fit='Test',info='',reason='Test',draft='Sample',tasks=['Review']) for i in range(2)])
build(data)
reviews=[]
with transaction.atomic():
 for j in data['jobs']:
  obj,_=JobListings.objects.update_or_create(apply_link=j['url'],defaults=dict(company=j['company'],title=j['role'],locations=[j['info'].split(' · ')[0]],categories=['Internship'],date=j['seen']))
  record=JobListingSerializer(obj).data
  j['role']=record['title']
  review=agent.tool('apply_review_prompt',url=record['apply_link'])
  reviews.append(dict(listing=record,review=review))
agent.close()
for i,j in enumerate(data['jobs']):
 if i:
  reviews[i]['cv']=json.loads(sp.check_output(['node','--input-type=module','-e',"""import {recommendCvReuse as check} from './career-ops/jd-similarity.mjs';console.log(JSON.stringify(check(...JSON.parse(process.argv[1]))))""",json.dumps([x['role']+' '+x['reason'] for x in (j,data['jobs'][i-1])])]))
(out/'reviews.json').write_text(json.dumps(reviews,indent=2))
fragment=build(data)
html='<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Campus Club</title>'+fragment
(out/'Board.html').write_text(html,encoding='utf8')
if check:
 import http.server,threading
 class Handler(http.server.BaseHTTPRequestHandler):
  def do_GET(self):
   self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(html.encode())
 server=http.server.HTTPServer(('127.0.0.1',0),Handler)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 browser=MCP(['playwright-mcp/cli.js','--headless','--isolated','--browser',json.loads(Path('browser.json').read_text())['channel']])
 try:
  view=browser.tool('browser_navigate',url='http://127.0.0.1:'+str(server.server_port))
  
  assert 'Campus Club' in view
  result=browser.tool('browser_evaluate',function="""()=>{document.querySelector('#ccPick').click();document.querySelector('article button').click();document.querySelector('input').click();return [document.querySelectorAll('article').length,document.querySelector('#ccCount').textContent,document.querySelector('article button').textContent]}""")
  assert 'Starred' in result and '1 /' in result
 finally:browser.close();server.shutdown()
