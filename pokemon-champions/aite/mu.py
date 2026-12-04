import re,math,sys
exec(open('mx.py').read().split("ours=")[0])
KEY={'HP':'H','こうげき':'A','ぼうぎょ':'B','とくこう':'C','とくぼう':'D','すばやさ':'S'}
def base(s):
    L=lines(s);i=L.index('種族値');d={}
    for k in range(i,i+40):
        if L[k] in KEY and KEY[L[k]] not in d and L[k+1].isdigit(): d[KEY[L[k]]]=int(L[k+1])
    j=L.index('特性',i);e=L.index('弱点・タイプ相性',j)
    ab=[L[k] for k in range(j+1,e) if L[k+1] in('通常','隠れ特性')]
    return d,ab
def mtab(s):
    L=lines(s);i=max(k for k,x in enumerate(L) if x=='覚える技');d={}
    for k in range(i,len(L)-3):
        if L[k+1] in T and L[k+2] in('物理','特殊','変化'):
            d[L[k]]=(L[k+1],L[k+2],int(L[k+3]) if L[k+3].isdigit() else 0)
    return d
def use(s):
    L=lines(s);u=L.index('使用率',L.index('種族値'));d={};k=u;cur=None
    while k<len(L)-3:
        if L[k]=='順位': cur=L[k+1]; d.setdefault(cur,[]); k+=2; continue
        if re.fullmatch(r'\d+位',L[k]) and cur:
            d[cur].append(L[k+1]);k+=3;continue
        if L[k]=='HP' and cur=='性格': break
        k+=1
    return d
NAT={'いじっぱり':('A','C'),'ようき':('S','C'),'ひかえめ':('C','A'),'おくびょう':('S','A'),'むじゃき':('S','D'),'せっかち':('S','B'),'わんぱく':('B','C'),'ずぶとい':('B','A'),'おだやか':('D','A'),'しんちょう':('D','C'),'のんき':('B','S'),'れいせい':('C','S'),'ゆうかん':('A','S')}
def real(b,pts,nat):
    r={}
    for k in 'HABCDS':
        p=pts.get(k,0)
        if k=='H': r[k]=b[k]+75+p
        else:
            v=b[k]+20+p
            if NAT[nat][0]==k: v=math.floor(v*1.1)
            if NAT[nat][1]==k: v=math.floor(v*0.9)
            r[k]=v
    return r
OV={'おはかまいり':50,'みずしゅりけん':60,'スケイルショット':100,'ウェーブタックル':120,'トリプルアクセル':120,'ロックブラスト':75}
class P: pass
def mk(name,slug,nat,pts,item,moves,ability=None,learn=None):
    p=P();p.n=name;p.b,p.ab=base(slug);p.c=chart(slug);p.r=real(p.b,pts,nat);p.item=item;p.ability=ability or p.ab[0]
    mt=mtab(learn or slug);p.mv=[(m,)+mt[m] for m in moves if m in mt and mt[m][1]!='変化']
    L=lines(slug);i=L.index('種族値');p.types=[x for x in L[i-12:i] if x in T][:2]
    p.spd=p.r['S']*(1.5 if item=='こだわりスカーフ' else 1)
    return p
def dmg(a,d,mv):
    m,ty,cat,pw=mv;pw=OV.get(m,pw)
    if not pw: return (0,0)
    if m=='はたきおとす' and 'ナイト' not in d.item: pw*=1.5
    if a.ability=='テクニシャン' and pw<=60: pw*=1.5
    if a.ability=='スカイスキン' and ty=='ノーマル': ty='ひこう';pw*=1.2
    if a.ability=='トランジスタ' and ty=='でんき': pw*=1.3
    if a.ability=='グラスメイカー' and ty=='くさ': pw*=1.3
    if a.ability=='ひでり' and ty=='ほのお': pw*=1.5
    if d.ability=='ひでり' and ty=='みず': pw*=0.5
    if a.ability=='ひでり' and ty=='みず': pw*=0.5
    if a.ability=='かたいツメ' and cat=='物理': pw*=1.3
    if a.ability=='ちからもち' and cat=='物理': pw*=2
    if m=='イカサマ': return (0,0)
    A=a.r['A' if cat=='物理' else 'C']
    if m=='ボディプレス': A=a.r['B']
    if cat=='物理' and a.item=='こだわりハチマキ': A*=1.5
    if cat=='特殊' and a.item=='こだわりメガネ': A*=1.5
    if cat=='物理' and d.ability=='いかく' and m!='ボディプレス': A*=2/3
    D=d.r['B' if cat=='物理' else 'D']
    if cat=='特殊' and d.item=='とつげきチョッキ': D*=1.5
    stab=1
    if ty in a.types or (a.ability=='へんげんじざい'): stab=2 if a.ability=='てきおうりょく' else 1.5
    eff=d.c.get(ty,1)
    if a.ability=='かたやぶり' and eff==0 and ty=='じめん': eff=1
    if d.item=='ふうせん' and ty=='じめん': eff=0
    b=math.floor(math.floor(22*pw*A/D)/50)+2
    x=b*stab*eff*(1.3 if a.item=='いのちのたま' else 1)
    if d.ability in('ハードロック','フィルター') and eff>1: x*=0.75
    if d.ability=='マルチスケイル': x*=0.5
    return (x*0.85/d.r['H']*100,x/d.r['H']*100)
def best(a,d):
    r=[(dmg(a,d,mv),mv[0]) for mv in a.mv]
    return max(r,key=lambda z:z[0][1]) if r else ((0,0),'-')
