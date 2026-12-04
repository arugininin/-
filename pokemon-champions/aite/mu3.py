exec(open('mu.py').read())
import os,subprocess,itertools,math,pickle
BULK={'わんぱく':'B','ずぶとい':'B','おだやか':'D','しんちょう':'D','のんき':'B','なまいき':'D'}
NAT['なまいき']=('D','S')
def jname(s):
    L=lines(s);i=L.index('種族値')
    for x in L[i-14:i]:
        if x.startswith('No.'): return L[L.index(x)+2]
    return s
def megaslug(s,item):
    if 'ナイト' not in item: return None
    suf={'Ｘ':'-mega-x','Ｙ':'-mega-y','Ｚ':'-mega-z'}.get(item[-1],'-mega')
    b=s.replace('-battle-bond','').replace('-disguised','')
    m=b+suf
    if not os.path.exists(f'dl/pk/{m}.html') or os.path.getsize(f'dl/pk/{m}.html')<5000:
        subprocess.run(['curl','-s','-m','30','-A','Mozilla/5.0','-o',f'dl/pk/{m}.html',f'https://pokest.com/pokemon/{m}'])
    try: base(m);return m
    except Exception: return None
def auto(s,nmoves=None):
    u=use(s);nat=u['性格'][0];item=u['持ち物'][0]
    if nat not in NAT: nat='まじめ';NAT['まじめ']=('X','Y')
    pts={'H':32,BULK[nat]:32} if nat in BULK else ({'A':32,'S':32} if NAT[nat][1]=='C' else {'C':32,'S':32} if NAT[nat][1]=='A' else {'A':32,'C':32,'S':32})
    mg=megaslug(s,item)
    if 'S' in pts and base(mg or s)[0]['S']<=80 and item!='こだわりスカーフ': pts={k:v for k,v in pts.items() if k!='S'};pts['H']=32
    mt=mtab(s);mv=[m for m in u['技'] if m in mt and mt[m][1]!='変化']
    p=mk(jname(s),mg or s,nat,pts,item,mv[:nmoves] if nmoves else mv[:7],None if mg else u['特性'][0],s)
    p.slug=s;p.nat=nat;p.mega=bool(mg);return p
def verdict(o,f):
    (fl,fh),fm=best(f,o);(ol,oh),om=best(o,f)
    first=o.spd>f.spd
    need=math.ceil(100/ol) if ol>0 else 99
    if f.ability=='ばけのかわ': need+=1
    if f.ability=='マルチスケイル' and ol>0: need=1 if ol>=100 else 1+math.ceil((100-ol)/(2*ol))
    taken=need-1 if first else need
    if o.ability=='ばけのかわ': taken-=1
    v=2 if fh*(taken+1)<100 else (1 if fh*taken<100 and need<99 else 0)
    return v,f"{om}{ol:.0f}-{oh:.0f}/被{fm}{fl:.0f}-{fh:.0f}{'先' if first else '後'}"
