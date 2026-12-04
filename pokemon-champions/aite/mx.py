import re,html
def lines(s):
    t=open(f'dl/pk/{s}.html',encoding='utf8',errors='ignore').read()
    t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',t)
    return [x.strip() for x in html.unescape(re.sub(r'<[^>]+>','\n',t)).split('\n') if x.strip()]
T='ノーマル ほのお みず でんき くさ こおり かくとう どく じめん ひこう エスパー むし いわ ゴースト ドラゴン あく はがね フェアリー'.split()
def chart(s):
    L=lines(s);i=L.index('弱点・タイプ相性');c={t:1 for t in T};k=i+1;cur=None
    while k<len(L) and L[k]!='使用率':
        x=L[k]
        if x.startswith('x') or x=='無効': cur=0 if x=='無効' else float(x[1:])
        else:
            for w in x.split():
                if w in T and cur is not None:c[w]=cur
        k+=1
    return c
def moves(s):
    L=lines(s);i=max(k for k,x in enumerate(L) if x=='覚える技');d={}
    for k in range(i,len(L)-1):
        if L[k+1] in T and L[k] not in T: d[L[k]]=L[k+1]
    return d
ours={'ラティオス':'latios','ハッサム':'scizor','ラグラージ':'swampert','ガブリアス':'garchomp','アシレーヌ':'primarina','ミミッキュ':'mimikyu'}
foe={'グライオン':('gliscor',['じしん','どくどく','はたきおとす','とんぼがえり']),'ザングース':('zangoose',['からげんき','ねこだまし','でんこうせっか','ほのおのパンチ','インファイト','はたきおとす']),'マスカーニャ':('meowscarada',['トリックフラワー','トリプルアクセル','とんぼがえり','はたきおとす','ふいうち','かみなりパンチ','けたぐり'])}
myset={'ラティオス':['ラスターパージ','りゅうせいぐん','れいとうビーム','１０まんボルト'],'ハッサム':['バレットパンチ','とんぼがえり','はたきおとす'],'ラグラージ':['じしん','クイックターン'],'ガブリアス':['じしん','げきりん','がんせきふうじ','かえんほうしゃ'],'アシレーヌ':['ムーンフォース','うたかたのアリア','アクアジェット'],'ミミッキュ':['じゃれつく','かげうち','シャドークロー']}
C={n:chart(s) for n,s in ours.items()}
for f,(s,mv) in foe.items():
    fc=chart(s);fm=moves(s)
    print('■',f,'の技 → こちら')
    for m in mv:
        ty=fm.get(m,'?');print('  ',m,ty,' '.join(f"{n}:{C[n].get(ty,'?')}" for n in ours))
    print('  こちらの技 →',f)
    for n,ms in myset.items():
        om=moves(ours[n]);print('  ',n,' '.join(f"{m}({om.get(m)}):{fc.get(om.get(m),'?')}" for m in ms))
