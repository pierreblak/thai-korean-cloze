import re,os,json,glob,numpy as np,soundfile as sf,sherpa_onnx as so
M='/home/claude/m/'
def cards(l):
    t='';o=[]
    for r in open(f'/home/claude/app/build/{l}.txt',encoding='utf8'):
        r=r.rstrip('\n')
        if r.startswith('#'): t=r[2:];continue
        if not r: continue
        f=r.split('|');o.append(dict(s=f[0],full=re.sub('[{}]','',f[0]),w=re.search('{(.*?)}',f[0])[1],en=f[1],g=f[2],c=f[3],d=f[4].split(',') if len(f)>4 else None,t=t))
    return o
def norm(s): return re.sub(r'[^\u0e01-\u0e5b\uac00-\ud7a3]','',s).replace('ๆ','')
def dist(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a):
        q=[i+1]
        for j,y in enumerate(b): q.append(min(p[j+1]+1,q[-1]+1,p[j]+(x!=y)))
        p=q
    return p[-1]
def res(a,sr,to=16000):
    import scipy.signal as s; from math import gcd
    g=gcd(sr,to); return s.resample_poly(a,to//g,sr//g).astype('float32')
def thai():
    d=glob.glob(M+'sherpa-onnx-zipformer-thai*/sherpa*/')[0]
    return so.OfflineRecognizer.from_transducer(encoder=d+'encoder-epoch-12-avg-5.int8.onnx',decoder=d+'decoder-epoch-12-avg-5.onnx',joiner=d+'joiner-epoch-12-avg-5.int8.onnx',tokens=d+'tokens.txt',num_threads=1)
def whisper(l):
    d=glob.glob(M+'sherpa-onnx-whisper-turbo/sherpa*/')[0]
    return so.OfflineRecognizer.from_whisper(encoder=d+'turbo-encoder.int8.onnx',decoder=d+'turbo-decoder.int8.onnx',tokens=d+'turbo-tokens.txt',language=l,num_threads=1)
def hear(r,a,sr):
    a=np.concatenate([np.zeros(4800,'float32'),res(a,sr),np.zeros(8000,'float32')])
    s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);return s.result.text
def tts(kind):
    d=glob.glob(M+kind+'*/*/')[0]
    if 'mms' in kind: m=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=d+'model.onnx',tokens=d+'tokens.txt'),num_threads=1)
    else: m=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=1)
    return so.OfflineTts(so.OfflineTtsConfig(model=m))
