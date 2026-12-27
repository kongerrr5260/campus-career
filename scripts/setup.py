"""Idempotent private workspace installer. Never schedules or sends messages."""
import os,sys,shutil,subprocess as sp,json,tempfile
from pathlib import Path
os.umask(0o077)
here=Path(__file__).resolve().parent
pins={
'ibttf/internio':'5e3f97c4ab37300a7d73cedfb2698ea8c9b8dc46',
'microsoft/playwright-mcp':'1c98b42f8df6dfc2bcc58932e1232087b3a2f995',
'vaibhavarora14/job-application-agent':'24b4d16aa97244e14299dfac7fc3ccf9ee4a5ca0',
'career-ops-hq/career-ops':'c3678c4bdd13eb530da996eb57cc743c294945cb'}
if len(sys.argv)!=2:sys.exit('Pass a private workspace path.')
base=Path(sys.argv[1]).expanduser().resolve()
if base==here.parent or here.parent in base.parents:sys.exit('Choose a location outside the skill.')
base.mkdir(parents=True,exist_ok=True)
marker=base/'.campus-v2'
if not marker.exists() and any(base.iterdir()):sys.exit('Choose a new empty directory.')
marker.touch()
os.chdir(base)
def seed(name,value):
 if not Path(name).exists():Path(name).write_text(json.dumps(value,indent=2),encoding='utf8')
seed('profile.json',{k:None for k in 'name school current_major intended_major graduation target_term industries roles employers geography availability constraints evidence goals timezone'.split()})
seed('alerts.json',{'channels':{},'cadence':None,'quiet_hours':None,'schedule_ids':{},'enabled':False})
seed('jobs.json',{'title':'My career board','jobs':[]})
seed('sent.json',{})
def run(*cmd,cwd=base):
 print('Running',cmd[0],*cmd[1:3],flush=True)
 sp.run(cmd,cwd=cwd,check=True,timeout=900)
npm=shutil.which('npm')
for tool in ['git','node','npm']:
 if not shutil.which(tool):sys.exit('Install '+tool+' and rerun. Use Node 24 LTS with npm.')
ver=tuple(map(int,sp.check_output(['node','-p','process.versions.node'],text=True).strip().split('.')))
if ver<(22,19) or (23,0)<=ver<(23,4):sys.exit('Use Node 24 LTS.')
py=base/'.venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
uv=shutil.which('uv')
if not uv and sys.version_info[:2]!=(3,11):
 run(sys.executable,'-m','venv','.bootstrap')
 b=base/'.bootstrap'/('Scripts' if os.name=='nt' else 'bin')
 run(b/('python.exe' if os.name=='nt' else 'python'),'-m','pip','install','uv')
 uv=str(b/('uv.exe' if os.name=='nt' else 'uv'))
if not py.exists():
 if uv:run(uv,'venv','--python','3.11','.venv')
 else:run(sys.executable,'-m','venv','.venv')
if not Path('.python-ok').exists():
 run(*([uv,'pip','install','--python',py] if uv else [py,'-m','pip','install']),'-r',here/'requirements.txt')
 Path('.python-ok').touch()
for repo,sha in pins.items():
 folder=base/repo.split('/')[1]
 url='https://github.com/'+repo+'.git'
 if not folder.exists():run('git','init','-q',folder)
 if not (folder/'.git').is_dir():sys.exit('Unexpected directory '+str(folder))
 head=sp.run(['git','rev-parse','--verify','HEAD'],cwd=folder,capture_output=True,text=True).stdout.strip()
 if not head:
  run('git','fetch','--depth=1',url,sha,cwd=folder)
  run('git','checkout','--detach',sha,cwd=folder)
 if sp.check_output(['git','rev-parse','HEAD'],cwd=folder,text=True).strip()!=sha:sys.exit('Unexpected revision '+repo)
 project=folder/'frontend' if folder.name=='internio' else folder
 ok=base/('.installed-'+sha)
 if not ok.exists() or not (project/'node_modules').exists():
  run(npm,'install','--ignore-scripts','--legacy-peer-deps','--no-audit','--no-fund',cwd=project)
  ok.touch()
chrome=any(Path(p).exists() for p in ['/Applications/Google Chrome.app','C:/Program Files/Google/Chrome/Application/chrome.exe']) or shutil.which('google-chrome')
if not chrome:run('node','node_modules/playwright/cli.js','install','chromium',cwd='playwright-mcp')
seed('browser.json',{'channel':'chrome' if chrome else 'chromium'})
run(py,'-B',here/'sync.py',base,'--check')
run(py,'-B',here/'sync.py',base)
print('Setup verified. Profile and notifications are separate.',base)
