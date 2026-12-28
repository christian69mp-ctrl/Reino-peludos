import json, re, subprocess, sys, urllib.parse
def views(s):
    s0=s.lower()
    if not re.search(r'[km]\b|mill|mil\b',s0):
        d=re.sub(r'\D','',s0); return int(d) if d else 0
    s=s.lower().replace('\xa0',' ')
    m=re.search(r'([\d.,]+)\s*(k|m|mil|m\b|mill|b)?',s)
    if not m: return 0
    n=float(m.group(1).replace('.','').replace(',','.')) if ',' in m.group(1) or (m.group(1).count('.')>1) else float(m.group(1).replace(',','.'))
    u=(m.group(2) or '')
    if 'mill' in s or u=='m': n*=1e6
    elif u in('k','mil') : n*=1e3
    elif u=='b': n*=1e9
    return int(n)
def q(query):
    url="https://www.youtube.com/results?search_query="+urllib.parse.quote(query)
    h=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36","-H","Accept-Language: en-US",url+"&sp=CAM%253D"],capture_output=True,text=True).stdout
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h)
    if not m: return []
    d=json.loads(m.group(1)); out=[]
    def walk(o):
        if isinstance(o,dict):
            if 'videoRenderer' in o:
                v=o['videoRenderer']; t=''.join(r.get('text','') for r in v.get('title',{}).get('runs',[]))
                vc=v.get('viewCountText',{}).get('simpleText','')
                out.append((views(vc),t[:70],'V'))
            if 'shortsLockupViewModel' in o:
                v=o['shortsLockupViewModel']; a=v.get('accessibilityText','')
                t=v.get('overlayMetadata',{}).get('primaryText',{}).get('content','')
                vc=v.get('overlayMetadata',{}).get('secondaryText',{}).get('content','')
                out.append((views(vc),t[:70],'S'))
            for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(d)
    seen=set(); r=[]
    for x in sorted(out,reverse=True):
        if x[1] in seen: continue
        seen.add(x[1]); r.append(x)
    return r
if __name__=="__main__":
    for qq in sys.argv[1:]:
        r=q(qq)
        print(f"## {qq} | max {r[0][0] if r else 0:,}")
        for v,t,k in r[:4]: print(f"   {k} {v:>12,}  {t}")
