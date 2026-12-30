"""make_index.py [folder]: checks every thing in things/ and writes index.json, the list ZM2 Radiant reads"""
import hashlib,json,re,sys
from pathlib import Path
R=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
KINDS={'prefab','script','texture','sound','model','character','animation'}; KNOWN={'map','gsc','csc','txt','png','jpg','dds','wav','glb'}
PART=re.compile(r'[A-Za-z0-9_][A-Za-z0-9_-]*(\.[A-Za-z0-9_-]+)*'); DEVICE=re.compile(r'(con|prn|aux|nul|com\d|lpt\d)(\..*)?',re.I)
def outside(b):
    """the same as the editor's own check: a value that names a file elsewhere, on this or another computer"""
    if b'\\\\' in b: return True
    i=0
    while i<len(b):
        if b[i:i+2]==b'//':
            i=b.find(b'\n',i)
            if i<0: break
        elif b[i:i+1]==b'"':
            end=b.find(b'"',i+1)
            if end<0: return True
            v=b[i+1:end].strip(); i=end
            if v[:1] in (b'/',b'\\') or v[1:2]==b':' or b'../' in v or b'..\\' in v: return True
        i+=1
    return False
def textures(d):
    """what is wrong with textures.txt: name, kind, surface, colour, bumps, shine; tabs between"""
    try: lines=[l for l in (d/'textures.txt').read_text('latin1').splitlines() if l.strip() and l[0]!='#']
    except OSError: return ['a texture needs a textures.txt']
    out=[] if lines else ['textures.txt is empty']
    for l in lines:
        c=(l.split('\t')+['']*6)[:max(6,len(l.split('\t')))]
        if len(c)!=6 or not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,100}',c[0]) or c[1] not in ('solid','cutout','blended') or not re.fullmatch(r'\d{0,10}',c[2]) or not c[3] or any(x and not (x.endswith('.dds') and (d/x).is_file()) for x in c[3:]): out.append(f'textures.txt: this line is wrong: {l}')
    return out
def sounds(d):
    """what is wrong with sounds.txt: name, file, once or loop, how loud, near, far; tabs between"""
    try: lines=[l for l in (d/'sounds.txt').read_text('latin1').splitlines() if l.strip() and l[0]!='#']
    except OSError: return ['a sound needs a sounds.txt']
    out=[] if lines else ['sounds.txt is empty']
    for l in lines:
        c=l.split('\t')
        if len(c)!=6 or not re.fullmatch(r'[a-z][a-z0-9_]{1,60}',c[0]) or not c[1].endswith('.wav') or not (d/c[1]).is_file() or c[2] not in ('once','loop') or not re.fullmatch(r'0(\.\d{1,4})?|1(\.0{1,4})?',c[3]) or not all(re.fullmatch(r'\d{1,5}',x) and int(x)<65536 for x in c[4:]): out.append(f'sounds.txt: this line is wrong: {l}')
    return out
def models(d,kind):
    """what is wrong with models.txt: name, file, solid or through ( characters and animations: person or zombie ), units of the game per metre; tabs between"""
    try: lines=[l for l in (d/'models.txt').read_text('latin1').splitlines() if l.strip() and l[0]!='#']
    except OSError: return ['a model needs a models.txt']
    out=[] if lines else ['models.txt is empty']
    for l in lines:
        c=l.split('\t'); c+=['39.37']*(len(c)==3)
        if len(c)!=4 or not re.fullmatch(r'[a-z][a-z0-9_]{1,39}',c[0]) or c[2] not in (('solid','through') if kind=='model' else ('person','zombie') if kind=='character' else ('person',)) or not re.fullmatch(r'\d{1,5}(\.\d{1,6})?',c[3]) or float(c[3])<.001: out.append(f'models.txt: this line is wrong: {l}'); continue
        try: raw=(d/c[1]).read_bytes() if c[1].endswith('.glb') else b''
        except OSError: raw=b''
        if raw[:8]!=b'glTF\2\0\0\0': out.append(f'models.txt: {c[1]} is no .glb file'); continue
        head=json.loads(raw[20:20+int.from_bytes(raw[12:16],'little')])
        if kind=='animation' and not head.get('animations'): out.append(f'{c[1]}: there is no animation in it')
        if kind=='character' and not head.get('skins'): out.append(f'{c[1]}: it has no bones')
        out+=[f'{c[1]}: the picture {i.get("name") or i.get("uri","")[:60]} is not inside the file' for i in head.get('images',[]) if 'bufferView' not in i]
    return out+(textures(d) if (d/'textures.txt').is_file() else [])
bad=[]; things=[]
def entry(f,d):
    b=f.read_bytes(); return {'path':f.relative_to(d).as_posix(),'size':len(b),'sha256':hashlib.sha256(b).hexdigest()}
for d in sorted(p for p in (R/'things').iterdir() if p.is_dir()):
    say=lambda s:bad.append(f'{d.name}: {s}')
    if not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,63}',d.name) or DEVICE.fullmatch(d.name): say('the folder name may only have a-z 0-9 _ -')
    try: t=json.loads((d/'thing.json').read_text('utf8'))
    except (OSError,ValueError) as e: say(f'thing.json: {e}'); continue
    for k in ('name','kind','maker','licence','about','version'):
        if not str(t.get(k,'')).strip(): say(f'thing.json has no "{k}"')
    if t.get('kind') not in KINDS: say(f'kind has to be one of {", ".join(sorted(KINDS))}')
    if t.get('call') and not re.fullmatch(r'maps\\[A-Za-z0-9_\\]+::[A-Za-z0-9_]+',t['call']): say('call looks like maps\\_name::main')
    picture=None; rest=[]
    for f in sorted(d.rglob('*')):
        if not f.is_file() or f==d/'thing.json': continue
        rel=f.relative_to(d).as_posix()
        if not all(PART.fullmatch(p) and not DEVICE.fullmatch(p) for p in rel.split('/')) or f.suffix[1:].lower() not in KNOWN:
            say(f'{rel}: this name or kind of file is not taken'); continue
        if f.suffix.lower()=='.map' and outside(f.read_bytes()): say(f'{rel}: points to files outside of its folder')
        if rel in ('picture.jpg','picture.png'): picture=entry(f,d)
        else: rest.append(entry(f,d))
    if t.get('kind')=='texture':
        for w in textures(d): say(w)
    if t.get('kind')=='sound':
        for w in sounds(d): say(w)
    if t.get('kind') in ('model','character','animation'):
        for w in models(d,t['kind']): say(w)
    if not rest: say('nothing in it')
    things.append({'id':d.name,**{k:t[k] for k in ('name','kind','maker','licence','about','version','call') if t.get(k)},**({'picture':picture} if picture else {}),'files':rest})
if bad: print(*bad,sep='\n'); sys.exit(1)
(R/'index.json').write_text(json.dumps({'format':1,'things':things},indent=1,ensure_ascii=False)+'\n','utf8',newline='\n'); print(len(things),'things')
