import json,sys
B="https://app.trainual.com/team-minik"
recs=[];subj=None;topic=None
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.rstrip('\n')
    if not line: continue
    tag,rest=line.split('|',1)
    if tag=='S':
        id_,title,typ,mins,desc=rest.split('|',4) if rest.count('|')>=4 else (rest.split('|')+[''])[:5]
        # titles containing '|' (EA onboarding) handled: rejoin
        parts=rest.split('|')
        id_=parts[0];desc=parts[-1];mins=parts[-2];typ=parts[-3];title='|'.join(parts[1:-3])
        subj={'t':title,'u':f"{B}/curriculums/{id_}",'m':mins};topic=None
        recs.append({'k':'subject','t':title,'d':desc,'u':subj['u'],'m':mins,'p':''})
    elif tag=='T':
        kind,id_,title=rest.split('|',2)
        u=f"{B}/courses/{id_}/consume" if kind=='course' else subj['u']
        topic={'t':title,'u':u}
        recs.append({'k':{'course':'topic','survey':'quiz'}.get(kind,kind),'t':title,'u':u,'p':subj['t']})
    elif tag=='s':
        id_,title=rest.split('|',1)
        p=subj['t']+(' › '+topic['t'] if topic and topic['t']!=subj['t'] else '')
        recs.append({'k':'step','t':title,'u':f"{B}/steps/{id_}/consume",'p':p})
print(len(recs),file=sys.stderr)
json.dump(recs,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
