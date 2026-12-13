# 計算⑦（むずかしめ）を作る。1回だけ実行して q.txt の末尾に足す
from fractions import Fraction as F
import random,re
src=open(__file__.replace('gen_hard.py','gen_calc.py'),encoding='utf-8').read()
exec(src.split("out=[]")[0])
for nm in ('DEC','DIV','FR','AD'): exec(re.search(r'^'+nm+r'=\[.*?\]$',src,re.M).group(0))
OKD={1,2,3,4,5,6,8,9,10,12,15,16,18,20,24}
random.seed(20261213)
def pick(kind=None):
    k=kind or random.choice('df')
    return D(random.choice(DEC+DIV)) if k=='d' else R(random.choice(FR+AD))
def nice(v,dmax=24,vmax=60): return 0<v<=vmax and v.denominator in OKD and v.denominator<=dmax
def stp(lines): return '　'.join(f"{'①②③④⑤'[i]} {l}" for i,l in enumerate(lines))
def conv(ops):
    c=[]
    for v,s in ops:
        t=f"{s}＝{imp(v)}"
        if '.' in s and t not in c: c.append(t)
    return '、'.join(c)
def make(form):
    X=[pick() for _ in range(6)]; v=[x[0] for x in X]; t=[x[1] for x in X]
    A,B,C,Dv,E,G=v; a,b,c,d,e,g=t; n=5 if form=='H6' else 4 if form!='H3' else 5
    used=X[:6 if form=='H6' else 5]
    nd=sum('.' in x[1] for x in used)
    if nd<2 or nd>len(used)-2 or len({x[1] for x in used})<len(used): return None
    mk=[]
    if form=='H1':   # （A − B × C）÷ D ＋ E
        s1=B*C; s2=A-s1
        if not(nice(s1) and nice(s2,12)): return None
        s3=s2/Dv
        if not nice(s3): return None
        ans=s3+E; q=f"（{a} − {b} × {c}）÷ {d} ＋ {e}"
        st=[f"{b} × {c} ＝ {fm(s1)}",f"{a} − {fm(s1)} ＝ {fm(s2)}",f"{fm(s2)} ÷ {d} ＝ {fm(s3)}",f"{fm(s3)} ＋ {e} ＝ {fm(ans)}"]
        mk=[((A-B)*C/Dv+E,'J'),(s3,'T'),(s2*Dv+E,'G'),(A-B*C/Dv+E,'K')]; h="かっこの中から。かっこの中でも × が先。"
    elif form=='H2': # A ÷（B − C）× D − E
        s1=B-C
        if not nice(s1,12): return None
        s2=A/s1; s3=s2*Dv
        if not(nice(s2) and nice(s3)): return None
        ans=s3-E; q=f"{a} ÷（{b} − {c}）× {d} − {e}"
        st=[f"{b} − {c} ＝ {fm(s1)}",f"{a} ÷ {fm(s1)} ＝ {fm(s2)}",f"{fm(s2)} × {d} ＝ {fm(s3)}",f"{fm(s3)} − {e} ＝ {fm(ans)}"]
        mk=[(A/B-C*Dv-E,'K'),(A/(s1*Dv)-E,'J'),(s3,'T'),(s3+E,'S'),(A*s1*Dv-E,'G')]; h="かっこの中を先に。そのあと ÷ と × を左から順に。− はさいご。"
    elif form=='H3': # （A ＋ B）×（C − D）÷ E
        s1=A+B; s2=C-Dv
        if not(nice(s1,12) and nice(s2,12)): return None
        s3=s1*s2
        if not nice(s3): return None
        ans=s3/E; q=f"（{a} ＋ {b}）×（{c} − {d}）÷ {e}"
        st=[f"{a} ＋ {b} ＝ {fm(s1)}",f"{c} − {d} ＝ {fm(s2)}",f"{fm(s1)} × {fm(s2)} ＝ {fm(s3)}",f"{fm(s3)} ÷ {e} ＝ {fm(ans)}"]
        mk=[(s3*E,'G'),(A+B*C-Dv/E,'K'),(s3,'T')]; h="2つのかっこの中を、それぞれ先に計算する。"
    elif form=='H4': # A − B ÷ C ＋ D × E
        s1=B/C; s2=Dv*E
        if not(nice(s1) and nice(s2) and A>s1): return None
        s3=A-s1; ans=s3+s2; q=f"{a} − {b} ÷ {c} ＋ {d} × {e}"
        st=[f"{b} ÷ {c} ＝ {fm(s1)}",f"{d} × {e} ＝ {fm(s2)}",f"{a} − {fm(s1)} ＝ {fm(s3)}",f"{fm(s3)} ＋ {fm(s2)} ＝ {fm(ans)}"]
        mk=[(((A-B)/C+Dv)*E,'J'),(A-(s1+s2),'S'),(A-B*C+s2,'G'),(s3,'T')]; h="÷ と × を先に、それぞれ計算する。そのあと左から順に、ひいてからたす。"
    elif form=='H5': # ｛A −（B ＋ C）× D｝÷ E
        s1=B+C; s2=s1*Dv
        if not(nice(s1,12) and nice(s2)): return None
        s3=A-s2
        if not nice(s3,24): return None
        ans=s3/E; q=f"｛{a} −（{b} ＋ {c}）× {d}｝÷ {e}"
        st=[f"{b} ＋ {c} ＝ {fm(s1)}",f"{fm(s1)} × {d} ＝ {fm(s2)}",f"{a} − {fm(s2)} ＝ {fm(s3)}",f"{fm(s3)} ÷ {e} ＝ {fm(ans)}"]
        mk=[((A-s1)*Dv/E,'J'),(s3*E,'G'),(A-s2/E,'K'),(s3,'T')]; h="内がわのかっこ（ ）→ × → 外がわのかっこ｛ ｝→ ÷ の順。"
    else:            # （A ÷ B − C）× D ＋ E ÷ G
        s1=A/B; s2=s1-C
        if not(nice(s1) and nice(s2,12)): return None
        s3=s2*Dv; s4=E/G
        if not(nice(s3) and nice(s4)): return None
        ans=s3+s4; q=f"（{a} ÷ {b} − {c}）× {d} ＋ {e} ÷ {g}"
        st=[f"{a} ÷ {b} ＝ {fm(s1)}",f"{fm(s1)} − {c} ＝ {fm(s2)}",f"{fm(s2)} × {d} ＝ {fm(s3)}",f"{e} ÷ {g} ＝ {fm(s4)}",f"{fm(s3)} ＋ {fm(s4)} ＝ {fm(ans)}"]
        mk=[(s3,'T'),((s3+E)/G,'J'),(s3+E*G,'G')]+([(A/(B-C)*Dv+s4,'K')] if B>C else []); h="かっこの中（÷ が先）→ × と ÷ → さいごに ＋。"
    if not nice(ans) or ans<F(1,4) or any(x==1 for x in (s1,)): return None
    seen={ans}; ms=[]
    for x,k in mk:
        if x>0 and x not in seen and x.denominator<1000: seen.add(x); ms.append(f"{fm(x)}:{k}")
    return f"{q} ＝ ？|{fm(ans)}|@NUM|{stp(st)}|{h}小数を分数に：{conv(used)}。|{';'.join(ms)}",ans,tuple(x[1] for x in used)
out=["#M7|計算⑦　かっこのある長い計算（むずかしめ）"]; seenops=[]
for form in ['H1','H2','H3','H4','H5','H6']:
    got=0;ni=0
    while got<4:
        r=make(form)
        if not r: continue
        ln,ans,ops=r
        if ans.denominator==1:
            if ni>=1: continue
            ni+=1
        if any(len(set(ops)&set(o))>=3 for o in seenops): continue
        seenops.append(ops); out.append(ln); got+=1
open('/home/claude/calc/hard.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
