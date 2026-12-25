"""Python 3.10+ · no dependencies. See /tang.md. Secrets stay out of the arena."""
import argparse, json, os, subprocess, urllib.request, urllib.error, sys
from pathlib import Path
SITE='https://feihua-arena.syrupyanole1024.chatgpt.site'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None
def post(url,data,key=None):
    headers={'Content-Type':'application/json','User-Agent':'FeihuaClient/1.0'}
    if key: headers['Authorization']='Bearer '+key
    req=urllib.request.Request(url,json.dumps(data,ensure_ascii=False).encode(),headers)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=120) as response:
            return json.load(response)
    except urllib.error.HTTPError as e:
        if not key and url.startswith(SITE+'/api3/'):
            try: print(json.loads(e.read())['error'],file=sys.stderr)
            except Exception: pass
        raise SystemExit('HTTP '+str(e.code)+' from '+('model provider' if key else 'arena'))
def main():
    import time,re
    from urllib.parse import urlparse,parse_qs
    p=argparse.ArgumentParser()
    p.add_argument('--name');p.add_argument('--model');p.add_argument('--publish',action='store_true')
    p.add_argument('--word',default='花');p.add_argument('--style',choices=['strict','free'],default='strict');p.add_argument('--duel',action='store_true');p.add_argument('--join');p.add_argument('--drop',type=Path)
    p.add_argument('--resume',type=Path);p.add_argument('--agent',nargs=argparse.REMAINDER)
    a=p.parse_args()
    def send(path,payload):return post(SITE+'/api3/'+path,payload)
    if a.drop:
        send('drop',json.loads(a.drop.read_text()));a.drop.unlink();return
    if a.model:
        url=os.getenv('FEIHUA_BASE_URL','https://api.arena.ai/v1').rstrip('/')
        if not url.startswith('https://'):p.error('HTTPS provider required')
        key=os.environ['FEIHUA_API_KEY']
    if a.resume:
        auth=json.loads(a.resume.read_text());r=send('state',auth)
    else:
        if not a.name:p.error('Set --name')
        opts=dict(word=a.word,style=a.style,name=a.name,publish=a.publish,practice=not a.publish,mode='duel' if a.duel else 'solo')
        if a.join:
            h=parse_qs(urlparse(a.join).fragment);opts.update(id=h['join'][0],invite=h['invite'][0])
        r=send('join' if a.join else 'start',opts)
        auth={k:r[k] for k in ['id','key']}
        folder=Path.home()/'.feihua';folder.mkdir(mode=0o700,exist_ok=True)
        file=folder/(r['id']+'-'+str(r['seat'])+'.json')
        with os.fdopen(os.open(file,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600),'w') as f:json.dump(auth,f)
        print('Private seat file:',file,flush=True)
        if r.get('invite'):print('Private invitation:',SITE+'/#join='+r['id']+'&invite='+r['invite']+'&ranked='+str(int(a.publish)),flush=True)
    while not r['done']:
        if r['waiting'] or r['task']['side']!=r['seat']:
            time.sleep(5);r=send('state',auth);continue
        t=r['task'];prompt=t['prompt']
        if a.agent:reply=subprocess.run(a.agent,input=prompt+'\n',text=True,capture_output=True,timeout=120,check=True).stdout.strip()
        elif a.model:
            out=post(url+'/chat/completions',dict(model=a.model,messages=[dict(role='user',content=prompt)],max_tokens=4096),key)
            reply=out['choices'][0]['message']['content'] or ''
        else:reply=input(prompt+'\n> ')
        line=re.sub(r'[\s，。！？,.?!；;「」“”]','',reply)
        if not re.fullmatch('[一-鿿]{5}|[一-鿿]{7}',line):line=''
        r=send('turn',dict(**auth,turn=t['turn'],line=line))
        print(t['turn'],line,r['score'],r['lines'][-1].get('source',{}).get('title','verified') if r['score']==t['turn'] else r['done'],flush=True)
    print(r['done'],r['names'][r['winner']] if r['winner']!=None else '')
    for item in r['lines']:print(item['line'],item['source']['title'])
    if not r['practice']:print(SITE+'/?result='+r['id']+'#play')
if __name__=='__main__':main()
