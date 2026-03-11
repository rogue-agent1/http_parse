#!/usr/bin/env python3
"""HTTP request/response parser."""
import sys
def parse_request(raw):
    lines=raw.split('\r\n') if '\r\n' in raw else raw.split('\n')
    method,path,version=lines[0].split(' ',2)
    headers={}
    for l in lines[1:]:
        if ':' in l: k,v=l.split(':',1); headers[k.strip()]=v.strip()
        elif not l: break
    body=raw.split('\r\n\r\n',1)[1] if '\r\n\r\n' in raw else ''
    return {'method':method,'path':path,'version':version,'headers':headers,'body':body}
def parse_response(raw):
    lines=raw.split('\r\n') if '\r\n' in raw else raw.split('\n')
    parts=lines[0].split(' ',2)
    headers={}
    for l in lines[1:]:
        if ':' in l: k,v=l.split(':',1); headers[k.strip()]=v.strip()
        elif not l: break
    body=raw.split('\r\n\r\n',1)[1] if '\r\n\r\n' in raw else ''
    return {'version':parts[0],'status':int(parts[1]),'reason':parts[2] if len(parts)>2 else '','headers':headers,'body':body}
raw=sys.stdin.read() if len(sys.argv)<2 else open(sys.argv[1]).read()
if raw.startswith(('GET','POST','PUT','DELETE','PATCH','HEAD','OPTIONS')):
    r=parse_request(raw); print(f"{r['method']} {r['path']} {r['version']}")
else:
    r=parse_response(raw); print(f"{r['status']} {r['reason']}")
for k,v in r['headers'].items(): print(f"  {k}: {v}")
if r['body']: print(f"\nBody ({len(r['body'])} bytes):\n{r['body'][:200]}")
