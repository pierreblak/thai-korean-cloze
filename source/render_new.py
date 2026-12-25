import warnings,sys;warnings.filterwarnings('ignore')
from common import *
import lameenc
SRC=sys.argv[1];L=SRC[:2]
C=cards(SRC)
nn=lambda s:norm(s.replace('ํา','ำ').replace('ํ้า','้ำ').replace('ํ่า','่ำ').replace('ํ๊า','๊ำ'))
if L=='th':
    from pythaitts.pretrained.makham.paradee_tts import MakHamTTSParadee
    par=MakHamTTSParadee();rec=thai()
    rec2=None
    def gen(t,k):
        par.speed=[.95,.88,1.03,.82][k];return par.generate(t),24000
else:
    st=tts('sherpa-onnx-supertonic');sd=glob.glob(M+'sherpa-onnx-sense*/*/')[0];rec=so.OfflineRecognizer.from_sense_voice(model=sd+'model.int8.onnx',tokens=sd+'tokens.txt',language='ko',use_itn=False,num_threads=1)
    def gen(t,k):
        g=so.GenerationConfig();g.sid=[6,1,6,0,2,7][k];g.num_steps=10;g.speed=[.78,.76,.72,.78,.75,.75][k];g.extra={'lang':'ko'}
        a=st.generate(t if t[-1] in '?.' else t+'.',g);return np.array(a.samples,'float32'),a.sample_rate
def clean(a,sr):
    a=res(a,sr,24000);e=np.abs(a);th=max(e)*.015;i=np.where(e>th)[0];a=a[max(0,i[0]-1400):i[-1]+3600]
    r=np.sqrt(np.mean(a[np.abs(a)>.02]**2));a=a*min(.13/r,.95/max(abs(a)))
    n=240;a[:n]*=np.linspace(0,1,n);a[-1200:]*=np.linspace(1,0,1200);return a
def mp3(a):
    e=lameenc.Encoder();e.set_bit_rate(48);e.set_in_sample_rate(24000);e.set_channels(1);e.set_quality(2);e.silence()
    return e.encode((a*32767).astype('<i2').tobytes())+e.flush()
def make(t,n):
    best=None
    for k in range(n):
        a,sr=gen(t,k)
        raw=hear(rec,a,sr);h=nn(raw).replace('๕','ห้า');x=dist(nn(t),h)
        if L=='ko' and re.search('[0-9]',raw): x=max(0,x-2)
        if L=='th' and h.startswith('ครับ') and not t.startswith('ครับ'): x=min(x,dist(nn(t),h[4:]))
        if best is None or x<best[0]: best=(x,h,a,sr,k)
        if x==0: break
    return best
SZ=125;bad=[];out=[];buf=b''
def flush(k):
    global buf
    open(f'{L}-{k}.mp3','wb').write(buf);buf=b''
START=int(sys.argv[2])
for i,c in enumerate(C):
    k=START+i//SZ
    r=dict(c);r['a']=[];r['f']=k
    for kind,t in [('S',c['full'])]+([('W',c['w'])] if c['c']!='x' else []):
        x,h,a,sr,q=make(t,4 if L=='th' else (4 if kind=='S' else 3))
        a=clean(a,sr);m=mp3(a);r['a']+=[len(buf),len(m)];buf+=m
        if x: bad.append((i,kind,x,t,h,q,round(len(a)/24000,2)))
    r.pop('full');out.append(r)
    if (i+1)%SZ==0 or i==len(C)-1: flush(k);print('pack',k,flush_ok:=True,flush.__name__,file=sys.stderr)
json.dump(out,open(SRC+'.json','w'),ensure_ascii=False)
print(SRC,len(out),'mismatch',len(bad));[print(*b) for b in bad]
