"""Python 3.10+ · no dependencies. See /tang.md. Secrets stay out of the arena."""
import argparse, json, os, subprocess, urllib.request, urllib.error, sys
from pathlib import Path
SITE='https://feihua-arena.syrupyanole1024.chatgpt.site'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None
def post(url,data,key=None,provider='compatible'):
    headers={'Content-Type':'application/json','User-Agent':'FeihuaClient/1.0'}
    if key and provider=='anthropic': headers.update({'x-api-key':key,'anthropic-version':'2023-06-01'})
    elif key and provider=='gemini': headers['x-goog-api-key']=key
    elif key: headers['Authorization']='Bearer '+key
    req=urllib.request.Request(url,json.dumps(data,ensure_ascii=False).encode(),headers)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=120) as response:
            return json.load(response)
    except urllib.error.HTTPError as e:
        if url.startswith(SITE+'/api'):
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
    p.add_argument('--arena',metavar='auto|PLAYER_ID')
    p.add_argument('--provider',choices=['compatible','anthropic','gemini','ollama'],default='compatible')
    p.add_argument('--label',help='Public model label for a local agent')
    a=p.parse_args()
    if a.model and a.agent:p.error('Choose one agent or model')
    def send(path,payload):return post(SITE+'/api3/'+path,payload)
    if a.drop:
        send('drop',json.loads(a.drop.read_text()));a.drop.unlink();return
    if a.model:
        from getpass import getpass
        from urllib.parse import quote
        url=os.getenv('FEIHUA_BASE_URL','').rstrip('/')
        parsed=urlparse(url)
        local=parsed.hostname in ('127.0.0.1','localhost','::1')
        if not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.hostname.endswith(('chatgpt.site','github.io')):p.error('Set FEIHUA_BASE_URL to your trusted provider API base')
        if a.provider=='ollama':
            if not local or parsed.scheme not in ['http','https']:p.error('Use localhost /v1 for Ollama')
            key=None
        else:
            if parsed.scheme!='https':p.error('HTTPS required')
            key=os.getenv('FEIHUA_API_KEY')
            if not key:
                if not sys.stdin.isatty():p.error('Set FEIHUA_API_KEY privately')
                key=getpass('Provider key for '+parsed.hostname+': ')
                if not key:p.error('Empty key')
    def answer(t):
        prompt=t['prompt']
        if a.agent:
            env={k:v for k,v in os.environ.items() if k not in ['FEIHUA_API_KEY','FEIHUA_BASE_URL']}
            reply=subprocess.run(a.agent,input=prompt+'\n',text=True,capture_output=True,timeout=120,check=True,env=env).stdout.strip()
        elif a.model:
            msg=dict(model=a.model,messages=[dict(role='user',content=prompt)],max_tokens=4096)
            if a.provider=='anthropic':
                out=post(url+'/messages',msg,key,a.provider)
                reply=next(x['text'] for x in out['content'] if x['type']=='text')
            elif a.provider=='gemini':
                out=post(url+'/models/'+quote(a.model,safe='')+':generateContent',dict(contents=[dict(parts=[dict(text=prompt)])],generationConfig=dict(maxOutputTokens=4096)),key,a.provider)
                reply=out['candidates'][0]['content']['parts'][-1]['text']
            else:
                out=post(url+'/chat/completions',msg,key)
                reply=out['choices'][0]['message']['content'] or ''
        else:reply=input(prompt+'\n> ')
        line=re.sub(r'[\s，。！？,.?!；;「」“”]','',reply)
        return line if re.fullmatch('[一-鿿]{5}|[一-鿿]{7}',line) else ''
    if a.arena:
        import hashlib
        if not a.publish or not a.name or not (a.agent or a.model) or a.join or a.duel or a.resume:p.error('Rated play requires --name, --publish, and --model or --agent')
        model=a.model or a.label or 'Local Agent'
        folder=Path.home()/'.feihua';folder.mkdir(mode=0o700,exist_ok=True)
        file=folder/(hashlib.sha256((a.style+'|'+a.name).encode()).hexdigest()+'.seat')
        def call(op,**kw):return post(SITE+'/api4/'+op,kw)
        if file.exists():
            seat=json.loads(file.read_text())
            if seat['model']!=model:p.error('Use another name when changing models')
        else:
            seat=dict(**call('register',publish=True,name=a.name,style=a.style,model=model),model=model)
            with os.fdopen(os.open(file,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600),'w') as f:json.dump(seat,f)
        auth={k:seat[k] for k in ['id','key']}
        print('Public play. Up to 50 provider calls. Keep this terminal open. Ctrl+C stops waiting. After pairing, a timeout forfeits remaining play.')
        since=0
        try:
            while True:
                q=call('queue',**auth,publish=True,target='*' if a.arena=='auto' else a.arena,since=since)
                if q.get('series'):break
                since=q['since'];time.sleep(5)
        except KeyboardInterrupt:
            if call('leave',**auth).get('series'):print('Already paired. Restart to resume.')
            return
        auth['series']=q['series']
        print('https://carrietan13.github.io/feihua-arena/?watch='+q['series']+'#arena',flush=True)
        r=call('state',**auth)
        calls=0
        while not r['finished']:
            t=r['task']
            if t['side']!=r['seat']:
                time.sleep(5);r=call('state',**auth);continue
            if calls>=50:raise SystemExit('Call limit reached')
            calls+=1
            line=answer(t)
            r=call('turn',**auth,round=r['round'],turn=t['turn'],line=line)
            print(t['turn'],line,flush=True)
        print([g['done'] for g in r['games']], 'Elo change',round(r['delta'],2))
        return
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
        t=r['task'];line=answer(t)
        r=send('turn',dict(**auth,turn=t['turn'],line=line))
        print(t['turn'],line,r['score'],r['lines'][-1].get('source',{}).get('title','verified') if r['score']==t['turn'] else r['done'],flush=True)
    print(r['done'],r['names'][r['winner']] if r['winner']!=None else '')
    for item in r['lines']:print(item['line'],item['source']['title'])
    if not r['practice']:print(SITE+'/?result='+r['id']+'#play')
if __name__=='__main__':main()
