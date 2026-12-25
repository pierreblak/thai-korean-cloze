# re-render given th1 cards with corrected pronunciations, rebuilding their pack
import sys;src=open('render_new.py').read();sys.argv=['x','th1','1'];exec(src[:src.index("SZ=125")])
CD={'สุก':'/suk̚˨˩/','ชวน':'/t͡ɕʰua̯n˧/','อย่างไรก็ตาม':'/jaːŋ˨˩.raj˧.kɔː˥˩.taːm˧/'}
par.set_custom_dict(CD)
d=json.load(open('th1.json'))
packs={k:open(f'th-{k}.mp3','rb').read() for k in {c['f'] for c in d}}
new={k:b'' for k in packs}
for c,o in zip(d,C):
    b=packs[c['f']];clips=[b[c['a'][i]:c['a'][i]+c['a'][i+1]] for i in range(0,len(c['a']),2)]
    if c['w'] in CD:
        clips=[]
        for t in (o['full'],c['w']):
            print(t,par._g2p.convert(t));x,h,a,sr,q=make(t,4);print('  heard',h,x);clips.append(mp3(clean(a,sr)))
    c['a']=[]
    for m in clips: c['a']+=[len(new[c['f']]),len(m)];new[c['f']]+=m
for k in new: open(f'th-{k}.mp3','wb').write(new[k])
json.dump(d,open('th1.json','w'),ensure_ascii=False)
