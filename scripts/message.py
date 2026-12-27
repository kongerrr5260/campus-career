"""Send one opted-in alert through the student's own macOS Messages app."""
import json,sys,subprocess,re
from pathlib import Path
if len(sys.argv)!=3 or sys.argv[2] not in ('--test','--alert'):
 sys.exit('Usage: message.py WORKSPACE --test or --alert (plain text on stdin)')
base=Path(sys.argv[1]).resolve()
if not (base/'.campus-v2').is_file():sys.exit('Unknown workspace')
cfg=json.loads((base/'alerts.json').read_text(encoding='utf8'))
channel=cfg.get('channels',{}).get('imessage',{})
test=sys.argv[2]=='--test'
if channel.get('approved') is not True or (channel.get('test_allowed') if test else cfg.get('enabled')) is not True:
 sys.exit('iMessage disabled or approval missing')
target=channel.get('destination','')
if not re.fullmatch(r'\+[1-9][0-9]{7,14}|[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+',target):sys.exit('Confirm one personal address')
if sys.platform!='darwin':sys.exit('Messages requires macOS')
body='Campus Career test. Your internship alerts can reach this device.' if test else sys.stdin.read().strip()
if not body or len(body)>800:sys.exit('Provide a short alert')
script='''on run argv
 tell application "Messages"
  set svc to first service whose service type is iMessage
  if connection status of svc is not connected then error "Sign in to Messages"
  set recipientBuddy to buddy (item 1 of argv) of svc
  send (item 2 of argv) to recipientBuddy
 end tell
end run'''
if test:
 channel['test_allowed']=False
 (base/'alerts.json').write_text(json.dumps(cfg,indent=2),encoding='utf8')
subprocess.run(['/usr/bin/osascript','-e',script,'--',target,body],check=True,timeout=60)
print('Handed to Messages. Receipt unconfirmed.')
