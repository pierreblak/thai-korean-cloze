import warnings,sys;warnings.filterwarnings('ignore')
from common import *
import base64,io,time
l=sys.argv[1];F=sys.argv[2]
j=json.load(open(F));K=j['clips'];print(l,j['v'],j['r'],len(K),flush=True)
D=json.load(open(f'/home/claude/thai-korean-cloze/{l}.json'))
if l=='th': rec=thai()
else:
    d=glob.glob(M+'sherpa-onnx-sense*/*/')[0];rec=so.OfflineRecognizer.from_sense_voice(model=d+'model.int8.onnx',tokens=d+'tokens.txt',language='ko',use_itn=False,num_threads=1)
DG=str.maketrans('๐๑๒๓๔๕๖๗๘๙','0123456789')
nn=lambda s:norm(s.replace('ํา','ำ').replace('ํ้า','้ำ').replace('ํ่า','่ำ').replace('ํ๊า','๊ำ'))
os.makedirs('g',exist_ok=True);out=[];srs=set()
for c in D:
    full=re.sub('[{}]','',c['s'])
    for k,t in((f"{l}-{c['id']}-s",full),(f"{l}-{c['id']}-w",c['w'])):
        if k not in K:
            if k.endswith('s') or c['c']!='x': out.append((k,'MISSING',t,'',0))
            continue
        a,sr=sf.read(io.BytesIO(base64.b64decode(K[k])),dtype='float32');srs.add(sr)
        if a.ndim>1:a=a.mean(1)
        pk=float(np.abs(a).max()) if len(a) else 0
        if pk<.02: out.append((k,'SILENT',t,'',0));continue
        i=np.where(np.abs(a)>pk*.02)[0];dur=(i[-1]-i[0])/sr
        raw=hear(rec,a,sr);h=nn(raw);x=dist(nn(t),h)
        out.append((k,x,t,raw,round(float(dur),2)))
json.dump(out,open(f'g/{l}.json','w'),ensure_ascii=False)
S=[o for o in out if o[0][-1]=='s'];W=[o for o in out if o[0][-1]=='w']
print(l,srs,'sent exact',sum(o[1]==0 for o in S),len(S),'word exact',sum(o[1]==0 for o in W),len(W),'problems',[o for o in out if isinstance(o[1],str)])
n=lambda o:max(1,len(nn(o[2])))
print('sentences:');[print(*o) for o in S if o[1]!=0]
print('odd length:');[print(*o) for o in out if o[4] and (o[4]/n(o)>(.45 if l=='ko' else .3) and o[4]>1.3 or o[4]<.18)]
