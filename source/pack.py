import json,re,warnings;warnings.filterwarnings('ignore')
from pythaitts.pretrained.fastthaig2p.g2p import G2P
from korean_romanizer.romanizer import Romanizer
g=G2P();g.set_custom_dict({'สุก':'/suk̚˨˩/','ชวน':'/t͡ɕʰua̯n˧/','อย่างไรก็ตาม':'/jaːŋ˨˩.raj˧.kɔː˥˩.taːm˧/'})
def th(w):
    o=[]
    for s in re.split(r'[./\s]+',g.convert(w)):
        if not s: continue
        t=''.join(re.findall('[˥˦˧˨˩]',s));s=re.sub('[˥˦˧˨˩\u031a]','',s)
        for a,b in (('t͡ɕʰ','ch'),('t͡ɕ','j'),('kʰ','kh'),('pʰ','ph'),('tʰ','th'),('ʔ',''),('\u032f','')): s=s.replace(a,b)
        s=s.replace('j','Y') if 0 else s
        s=re.sub(r'([aeiouɛɔɯɤ])j$',r'\1i',s);s=re.sub(r'(ː)j$',r'\1i',s)
        s=re.sub(r'(ɯa|ua|ia)j$',r'\1i',s)
        if g.convert and re.search(r'^j',s) and 't͡ɕ' not in w: pass
        s=re.sub(r'([aeiouɛɔɯɤ])ː',r'\1\1',s)
        s=s.replace('ŋ','ng').replace('ɯ','ʉ').replace('ɤ','ə')
        m={'˧':'','˨˩':'\u0300','˥˩':'\u0302','˦˥':'\u0301','˩˩˦':'\u030c'}[t]
        s=re.sub(r'([aeiouɛɔʉə])',lambda x:x[1]+m,s,count=1);o.append(s)
    return '-'.join(o)
def thw(w):
    # initial /j/ is "y", /t͡ɕ/ is "j"
    old=g.convert
    ipa=old(w);ipa=re.sub(r'(?<![ɕ])j','Y',ipa)
    class X: convert=staticmethod(lambda _:ipa)
    globals()['g']=X
    try: r=th(w)
    finally: globals()['g']=type('G',(),{'convert':staticmethod(old)})
    r=re.sub(r'Y(?=-|$)','i',r);return r.replace('Y','y')
for l in ('th','ko'):
    try: d=json.load(open(l+'0.json'))+json.load(open(l+'1.json'))
    except FileNotFoundError: print('no',l);continue
    out=[]
    for i,c in enumerate(d):
        c={k:v for k,v in c.items() if v is not None};c['id']=i
        if l=='th': c['wr']=thw(c['w'])
        else:
            FX=(('lr','ll'),('jaknyeon','jangnyeon'),('gati','gachi'),('makhyeo','makyeo'),('kkeutna','kkeunna'),('mot meog','mon meog'),('yeoseot mari','yeoseon mari'),('geojitmal','geojinmal'),('bakmul','bangmul'),('jeongryu','jeongnyu'),('hangukmal','hangungmal'),('hapnida','hamnida'))
            def rom(s):
                r=Romanizer(s).romanize()
                for a,b in FX: r=r.replace(a,b)
                return r
            c['r']=rom(re.sub('[{}]','',c['s']))
            if c['c']!='x': c['wr']=rom(c['w'])
            # romanized sentence with the blank left open
            c['rb']=re.sub(r'\s+',' ',' … '.join(rom(p.strip()) if p.strip() else '' for p in re.split(r'\{.*?\}',c['s']))).strip()
        out.append(c)
    open(f'../site/{l}.json','w').write('[\n'+',\n'.join(json.dumps(c,ensure_ascii=False,separators=(',',':')) for c in out)+'\n]')
    import shutil,glob;[shutil.copy(f,'../site/') for f in [l+'.mp3',*glob.glob(l+'-*.mp3')]]
    print(' ; '.join(c['w']+' '+c.get('wr','')+(' | '+c['r'] if l=='ko' else '') for c in out[::(4 if l=='th' else 5)]))
