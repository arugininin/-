exec(open('mu3.py').read())
import json
def usepct(s):
    L=lines(s);u=L.index('使用率',L.index('種族値'));d={};k=u;cur=None
    while k<len(L)-3:
        if L[k]=='順位': cur=L[k+1]; d.setdefault(cur,[]); k+=2; continue
        if re.fullmatch(r'\d+位',L[k]) and cur:
            if cur=='技': d[cur].append([L[k+1],L[k+2],L[k+3]]);k+=4;continue
            d[cur].append([L[k+1],L[k+2]]);k+=3;continue
        if L[k]=='HP' and cur=='性格': break
        k+=1
    return d
_d=dmg
def dmg(a,d,mv):
    x=_d(a,d,mv)
    if a.item=='くろいメガネ' and mv[1]=='あく': x=(x[0]*1.2,x[1]*1.2)
    if a.ability=='どくぼうそう' and mv[2]=='物理': x=(x[0]*(4 if mv[0]=='からげんき' else 2),x[1]*(4 if mv[0]=='からげんき' else 2))
    return x
O=[mk('ラティオス','latios','おくびょう',{'H':2,'C':32,'S':32},'こだわりメガネ',['ラスターパージ','りゅうせいぐん','れいとうビーム','１０まんボルト']),
mk('アシレーヌ','primarina','ひかえめ',{'H':32,'B':20,'C':14},'とつげきチョッキ',['ムーンフォース','うたかたのアリア','アクアジェット'],'げきりゅう'),
mk('デスカーン','cofagrigus','ずぶとい',{'H':32,'B':32,'D':2},'ナモのみ',['ボディプレス','シャドーボール']),
mk('ハッサム','scizor','わんぱく',{'H':32,'A':2,'B':32},'ゴツゴツメット',['バレットパンチ','とんぼがえり','はたきおとす'],'テクニシャン'),
mk('ドドゲザン','kingambit','いじっぱり',{'H':32,'A':32,'B':2},'くろいメガネ',['ドゲザン','ふいうち','アイアンヘッド'],'そうだいしょう'),
mk('リザードン','charizard-mega-y','ひかえめ',{'H':2,'C':32,'S':32},'リザードナイトＹ',['かえんほうしゃ','ソーラービーム','きあいだま','エアスラッシュ'],'ひでり','charizard')]
out=[];ng=[]
for rank,s in enumerate(open('all.txt').read().split(),1):
    try:
        b,ab=base(s);u=usepct(s);L=lines(s);i=L.index('種族値')
        e={'r':rank,'n':jname(s),'t':[x for x in L[i-12:i] if x in T][:2],'s':b['S'],'mv':u.get('技',[])[:10],'it':u.get('持ち物',[])[:5],'ab':u.get('特性',[])[:3],'na':u.get('性格',[])[:4],'mg':[]}
        for it,_ in e['it']:
            m=megaslug(s,it)
            if m:
                mb,mab=base(m);ML=lines(m);j=ML.index('種族値')
                e['mg'].append({'it':it,'s':mb['S'],'t':[x for x in ML[j-12:j] if x in T][:2],'ab':mab[0] if mab else ''})
        try:
            f=auto(s);mu=[]
            for o in O:
                (fl,fh),fm=best(f,o);(ol,oh),om=best(o,f)
                mu.append([om,round(ol),round(oh),fm,round(fl),round(fh)])
            e['mu']=mu;e['set']=[f.item,f.nat,f.ability,round(f.spd)]
        except Exception as ex: ng.append((s,'mu',repr(ex)[:60]))
        out.append(e)
    except Exception as ex: ng.append((s,repr(ex)[:80]))
json.dump({'ours':[{'n':o.n,'s':round(o.spd)} for o in O],'p':out},open('/home/user/-/pokemon-champions/aite/data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),ng[:20],len(ng));print([ (o.n,o.spd) for o in O])
print(json.dumps(out[0],ensure_ascii=False)[:900]);print([e['n'] for e in out[:40]])
