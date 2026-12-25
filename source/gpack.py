# put Google recordings into the site: trims, evens out loudness, writes numbered packs
import re,sys,warnings;warnings.filterwarnings('ignore')
from common import *
import base64,io,lameenc
R='/home/claude/thai-korean-cloze/'
KEEP={'th':{'th-315-w'},'ko':{f'ko-{i}-w' for i in(4,75,76,116,118,345,459,23,113,492)}} # too short or silent: keep the earlier clip
FILES={'th':'/mnt/user-data/uploads/5e29eef5-google-voice-thai.json','ko':'/mnt/user-data/uploads/5df42ae4-google-voice-korean.json'}
def clean(a,sr):
    if sr!=24000:a=res(a,sr,24000)
    e=np.abs(a);i=np.where(e>max(e)*.015)[0];a=a[max(0,i[0]-1400):i[-1]+3600].copy()
    r=np.sqrt(np.mean(a[np.abs(a)>.02]**2));a*=min(.13/r,.95/max(abs(a)))
    a[:240]*=np.linspace(0,1,240);a[-1200:]*=np.linspace(1,0,1200);return a
def mp3(a):
    e=lameenc.Encoder();e.set_bit_rate(64);e.set_in_sample_rate(24000);e.set_channels(1);e.set_quality(2);e.silence()
    return e.encode((a*32767).astype('<i2').tobytes())+e.flush()
rd=lambda b:sf.read(io.BytesIO(b),dtype='float32')
for l in('th','ko'):
    K=json.load(open(FILES[l]))['clips'];D=json.load(open(R+l+'.json'));old={};packs={}
    for n,c in enumerate(D):
        op=l+(f"-{c['f']}" if c.get('f') else '')
        if op not in old: old[op]=open(R+op+'.mp3','rb').read()
        a=c['a'];f=f'g{n//100+1}';b=packs.setdefault(f,bytearray());na=[]
        for j,k in enumerate((f"{l}-{c['id']}-s",f"{l}-{c['id']}-w")[:len(a)//2]):
            src=old[op][a[2*j]:a[2*j]+a[2*j+1]] if k in KEEP[l] else base64.b64decode(K[k])
            x,sr=rd(bytes(src));m=mp3(clean(x,sr));na+=[len(b),len(m)];b+=m
        c['a']=na;c['f']=f
    for f,b in packs.items(): open(f'{R}{l}-{f}.mp3','wb').write(b)
    open(R+l+'.json','w').write('[\n'+',\n'.join(json.dumps(c,ensure_ascii=False,separators=(',',':')) for c in D)+'\n]')
    print(l,len(D),{f:round(len(b)/1e6,2) for f,b in packs.items()})
