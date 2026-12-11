# 計算コーナーの問題を作る（1回だけ実行して q.txt の末尾に足す。答えは分数で正確に計算）
from fractions import Fraction as F
import random, itertools
random.seed(20261211)
def fm(x):
    x=F(x); w=x.numerator//x.denominator; r=x-w
    if r==0: return str(w)
    return (f"{w}_" if w else "")+f"{r.numerator}/{r.denominator}"
def imp(x): x=F(x); return f"{x.numerator}/{x.denominator}"
def dc(x):
    s=f"{float(x):.6f}".rstrip('0').rstrip('.'); assert F(s)==x,(x,s); return s
D=lambda s:(F(s),s)                       # 小数
R=lambda s:(F(int(s.split('_')[0])*1,1)+F(s.split('_')[1]) if '_' in s else F(s),s)   # 分数・帯分数
out=[]
# ---------- M1 小数→分数 / M2 分数→小数 ----------
VALS=["0.5","0.25","0.75","0.125","0.375","0.625","0.875","0.2","0.4","0.6","0.8","0.05","1.25","1.5","1.75","2.25","2.5","2.75","3.75","6.25","1.125","1.375","1.625","1.875"]
def hint(s):
    v=F(s); w=v.numerator//v.denominator; r=v-w; d=r.denominator; n=r.numerator
    base={2:"0.5＝5/10＝1/2",4:"0.25＝25/100＝1/4",8:"0.125＝125/1000＝1/8",5:"0.2＝2/10＝1/5",20:"0.05＝5/100＝1/20"}[d]
    part=base if n==1 else base.split('＝')[0]+'＝'+base.split('＝')[-1]+f"。{dc(r)} はその{n}つ分なので {n}/{d}"
    if w: part+=f"。{s}＝{w}＋{dc(r)}＝{fm(v)}＝{imp(v)}"
    return part
def fdist(v):   # 分数のまぎらわしい選択肢
    n,d=v.numerator,v.denominator; c=[]
    alt={2:[4,5],4:[8,5],8:[4,5],5:[4,8],20:[25,50]}[d]
    for x in [F(n,alt[0]),F(n+1 if d>2 else n+2,d) if d>2 else F(1,alt[1]),F(n,alt[1]),F(n+2,d),F(max(1,n-2),d),F(n+1,alt[0])]:
        if x!=v and x>0 and x not in c: c.append(x)
    return c[:3]
def ddist(v):
    c=[]
    for x in [v+F(1,8),v-F(1,8),v+F(1,20),v-F(1,20),v+F(1,4),v-F(1,4),v*10 if v<F(1,2) else v+F(1,2),v+F(3,8)]:
        if x!=v and x>0 and x not in c: c.append(x)
    random.shuffle(c); return c[:3]
out.append("#M1|計算①　小数→分数（おぼえる）")
for s in VALS:
    v=F(s); a=imp(v) if v>1 else fm(v)
    q=f"{s} を{'仮分数' if v>1 else '分数'}になおすと？"
    out.append(f"{q}|{a}|{';'.join(imp(x) for x in fdist(v))}|{hint(s)}")
out.append("#M2|計算②　分数→小数（おぼえる）")
for s in VALS:
    v=F(s); a=imp(v) if v>1 else fm(v)
    out.append(f"{a} を小数になおすと？|{s}|{';'.join(dc(x) for x in ddist(v))}|{hint(s)}")
# ---------- M3 ÷小数の言いかえ・暗算 ----------
out.append("#M3|計算③　÷小数の言いかえと暗算")
out+= """「÷0.5」は、どの計算と同じ？|×2|×1/2;÷2;×5|0.5＝1/2。わり算は逆数をかけるので、÷1/2 は ×2。
「÷0.25」は、どの計算と同じ？|×4|×1/4;÷4;×25|0.25＝1/4。わり算は逆数をかけるので、÷1/4 は ×4。
「÷0.125」は、どの計算と同じ？|×8|×1/8;÷8;×125|0.125＝1/8。わり算は逆数をかけるので、÷1/8 は ×8。
「÷0.2」は、どの計算と同じ？|×5|×1/5;÷5;×2|0.2＝1/5。わり算は逆数をかけるので、÷1/5 は ×5。
「÷0.75」は、どの計算と同じ？|×4/3|×3/4;÷4/3;×7/5|0.75＝3/4。わり算は逆数をかけるので、÷3/4 は ×4/3。
「÷1.25」は、どの計算と同じ？|×4/5|×5/4;÷4/5;×1/25|1.25＝5/4。わり算は逆数をかけるので、÷5/4 は ×4/5。
「÷1.5」は、どの計算と同じ？|×2/3|×3/2;÷2/3;×1/5|1.5＝3/2。わり算は逆数をかけるので、÷3/2 は ×2/3。
「÷2.5」は、どの計算と同じ？|×2/5|×5/2;÷2/5;×1/25|2.5＝5/2。わり算は逆数をかけるので、÷5/2 は ×2/5。
「÷0.375」は、どの計算と同じ？|×8/3|×3/8;÷8/3;×5/3|0.375＝3/8。わり算は逆数をかけるので、÷3/8 は ×8/3。
「÷0.4」は、どの計算と同じ？|×5/2|×2/5;÷5/2;×4|0.4＝2/5。わり算は逆数をかけるので、÷2/5 は ×5/2。
「×0.25」は、どの計算と同じ？|÷4|×4;÷25;÷1/4|0.25＝1/4。×1/4 は ÷4 と同じ。
「×0.125」は、どの計算と同じ？|÷8|×8;÷125;÷1/8|0.125＝1/8。×1/8 は ÷8 と同じ。
「×0.5」は、どの計算と同じ？|÷2|×2;÷5;÷1/2|0.5＝1/2。×1/2 は ÷2 と同じ。
「×0.2」は、どの計算と同じ？|÷5|×5;÷2;÷1/5|0.2＝1/5。×1/5 は ÷5 と同じ。
3.75 ÷ 0.25 ＝ ？|15|1.5;12;0.9375|「÷0.25」は「×4」。3.75×4＝15。
6.25 ÷ 0.25 ＝ ？|25|2.5;24;1.5625|「÷0.25」は「×4」。6.25×4＝25。
1.75 ÷ 0.25 ＝ ？|7|0.7;8;0.4375|「÷0.25」は「×4」。1.75×4＝7。
2.25 ÷ 0.25 ＝ ？|9|0.9;8;0.5625|「÷0.25」は「×4」。2.25×4＝9。
0.75 ÷ 0.125 ＝ ？|6|0.6;8;0.09375|「÷0.125」は「×8」。0.75×8＝6。
1.5 ÷ 0.125 ＝ ？|12|1.2;8;0.1875|「÷0.125」は「×8」。1.5×8＝12。
2.5 ÷ 0.125 ＝ ？|20|2;25;0.3125|「÷0.125」は「×8」。2.5×8＝20。
4.5 ÷ 0.75 ＝ ？|6|0.6;3.375;60|「÷0.75」は「×4/3」。4.5×4/3＝6。
3.6 ÷ 0.2 ＝ ？|18|1.8;0.72;180|「÷0.2」は「×5」。3.6×5＝18。
3.75 ÷ 1.25 ＝ ？|3|0.3;30;4.6875|3.75＝15/4、1.25＝5/4。15/4÷5/4＝15÷5＝3。
7.5 ÷ 2.5 ＝ ？|3|0.3;30;18.75|7.5＝15/2、2.5＝5/2。15/2÷5/2＝15÷5＝3。
12 × 0.75 ＝ ？|9|8;16;0.9|0.75＝3/4。12×3/4＝9。
16 × 0.375 ＝ ？|6|8;4.8;60|0.375＝3/8。16×3/8＝6。
24 × 0.125 ＝ ？|3|2;30;192|0.125＝1/8。24×1/8＝3。
8 × 1.25 ＝ ？|10|12;8.25;100|1.25＝5/4。8×5/4＝10。
36 × 0.25 ＝ ？|9|8;90;144|0.25＝1/4。36×1/4＝9。""".split('\n')
# ---------- M4 3.14 のかけ算 ----------
out.append("#M4|計算④　3.14のかけ算")
P=F("3.14")
for n in [2,3,4,5,6,7,8,9]:
    a=dc(P*n); out.append(f"3.14 × {n} ＝ ？|{a}|@NUM|3.14 × {n} ＝ {a}|3.14の段は、×2から×9までおぼえてしまおう（6.28、9.42、12.56、15.7、18.84、21.98、25.12、28.26）。|")
for n in [12,15,16,18,24,25,36,56]:
    t,o=n//10*10,n%10; a=dc(P*n)
    st=f"3.14 × {n} ＝ 3.14 × {t} ＋ 3.14 × {o} ＝ {dc(P*t)} ＋ {dc(P*o)} ＝ {a}" if o else f"3.14 × {n} ＝ {a}"
    out.append(f"3.14 × {n} ＝ ？|{a}|@NUM|{st}|{n} を {t} と {o} に分ける。3.14×{t}＝{dc(P*t)}、3.14×{o}＝{dc(P*o)} をたす。小数点の位置に注意。|")
for q,terms,k in [("3.14 × 7 ＋ 3.14 × 3","7 ＋ 3",10),("3.14 × 12 − 3.14 × 2","12 − 2",10),("3.14 × 13 ＋ 3.14 × 7","13 ＋ 7",20),("6 × 6 × 3.14 − 4 × 4 × 3.14","36 − 16",20),("5 × 5 × 3.14 ＋ 5 × 5 × 3.14","25 ＋ 25",50),("10 × 10 × 3.14 − 8 × 8 × 3.14","100 − 64",36)]:
    a=dc(P*k); out.append(f"{q} ＝ ？|{a}|@NUM|3.14 でまとめる。3.14 ×（{terms}）＝ 3.14 × {k} ＝ {a}|3.14 のかけ算は、先に計算しないで「3.14 ×（…）」の形にまとめてから1回だけかける。|")
# ---------- M5 / M6 小数と分数のまざった計算 ----------
DEC=["0.75","1.25","1.75","2.25","2.75","3.75","6.25","0.375","0.625","1.125","1.5","2.5","4.5","0.5","1.2","2.4","3.6","0.8","1.6","0.25","0.125"]
DIV=["0.25","0.125","0.75","0.5","1.25","2.5","0.375","1.5","0.625","0.2","0.4"]
FR=["3/4","1_1/8","2/3","5/6","1_1/3","4/5","2/5","1_1/2","7/8","3/8","5/8","1_1/4","2_1/2","1_3/5","3/5","1_2/3","5/9","4/9","8/9","2_2/3","1_1/6","1_7/8"]
AD=["1_1/4","2_1/4","1_1/2","2_1/2","3/4","1_3/4","2_3/4","1_1/8","1_3/8","5/8","7/8","1_5/8","2/3","1_1/3","1_2/3","2_1/3","5/6","1_1/6","1/2","3_1/2","3_3/4","4_1/2","5_1/4","6_1/2","8_3/4","10_1/2","12_1/4"]
OKD={1,2,3,4,5,6,8,9,10,12,15,16,18,20,24}
OP={'+':'＋','-':'−','*':'×','/':'÷'}
def ap(a,o,b): return a+b if o=='+' else a-b if o=='-' else a*b if o=='*' else a/b
def nice(v,dmax=24,vmax=60): return v>0 and v<=vmax and v.denominator in OKD and v.denominator<=dmax
def convs(ops):
    c=[]
    for v,s in ops:
        if '.' in s and f"{s}＝{imp(v)}" not in c: c.append(f"{s}＝{imp(v)}")
    return '、'.join(c)
def recip(v,s):
    r=1/v; return f"「÷{s}」は「×{imp(r) if r.denominator>1 else r.numerator}」と同じ。"
def make(form):
    """式の形ごとに (問題文, 答え, 解き方, ヒント, ミス候補) を返す。条件に合わなければ None"""
    A=R(random.choice(AD)); B=D(random.choice(DEC)); C=D(random.choice(DIV)); Dd=R(random.choice(FR))
    a,b,c,d=A[0],B[0],C[0],Dd[0]; sa,sb,sc,sd=A[1],B[1],C[1],Dd[1]
    mk=[]; rule="×と÷を先に、左から順に計算する。＋と−はさいご。"
    def stp(lines): return '　'.join(f"{'①②③④'[i]} {l}" for i,l in enumerate(lines))
    if form in ('F1','F2','F2b'):      # A ± B ÷ C × D ,  B ÷ C × D − A
        if b==c: return None
        s1=b/c; s2=s1*d
        if not(nice(s1,12) and nice(s2) and s1!=1): return None
        if form=='F1': ans=a+s2; q=f"{sa} ＋ {sb} ÷ {sc} × {sd}"; last=f"{sa} ＋ {fm(s2)} ＝ {fm(ans)}"; mk=[(s2,'T'),((a+b)/c*d,'J'),(a+b/(c*d),'J'),(a+b*c*d,'G'),(a+b/c/d,'G')]
        elif form=='F2': ans=a-s2; q=f"{sa} − {sb} ÷ {sc} × {sd}"; last=f"{sa} − {fm(s2)} ＝ {fm(ans)}"; mk=[(s2,'T'),((a-b)/c*d,'J'),(a-b/(c*d),'J'),(a-b*c*d,'G'),(a+s2,'S')]
        else: ans=s2-a; q=f"{sb} ÷ {sc} × {sd} − {sa}"; last=f"{fm(s2)} − {sa} ＝ {fm(ans)}"; mk=[(s2,'T'),(b/(c*d)-a,'J'),(b*c*d-a,'G'),(b/c*(d-a),'J'),(s2+a,'S')]
        steps=stp([f"{sb} ÷ {sc} ＝ {fm(s1)}",f"{fm(s1)} × {sd} ＝ {fm(s2)}",last]); h=f"小数を分数に：{convs([B,C])}。{recip(c,sc)}{rule}"
    elif form=='F3':                    # A ＋ B × D ÷ C
        s1=b*d; s2=s1/c
        if not(nice(s1,24) and nice(s2)): return None
        ans=a+s2; q=f"{sa} ＋ {sb} × {sd} ÷ {sc}"; mk=[(s2,'T'),((a+b)*d/c,'J'),(a+b*d*c,'G')]
        steps=stp([f"{sb} × {sd} ＝ {fm(s1)}",f"{fm(s1)} ÷ {sc} ＝ {fm(s2)}",f"{sa} ＋ {fm(s2)} ＝ {fm(ans)}"]); h=f"小数を分数に：{convs([B,C])}。{recip(c,sc)}{rule}"
    elif form in ('F5','F5b'):          # D × B ± A ÷ C
        s1=d*b; s2=a/c
        if not(nice(s1,24) and nice(s2,24)): return None
        if form=='F5': ans=s1+s2; q=f"{sd} × {sb} ＋ {sa} ÷ {sc}"; mk=[((s1+a)/c,'J'),(s1+a*c,'G'),(d*(b+a)/c,'J')]
        else: ans=s1-s2; q=f"{sd} × {sb} − {sa} ÷ {sc}"; mk=[((s1-a)/c,'J'),(s1-a*c,'G'),(s1+s2,'S')]
        steps=stp([f"{sd} × {sb} ＝ {fm(s1)}",f"{sa} ÷ {sc} ＝ {fm(s2)}",f"{fm(s1)} {'＋' if form=='F5' else '−'} {fm(s2)} ＝ {fm(ans)}"]); h=f"小数を分数に：{convs([B,C])}。{recip(c,sc)}かけ算とわり算を先に、それぞれ計算してから、さいごに{'たす' if form=='F5' else 'ひく'}。"
    elif form=='F6':                    # （A ＋ B）÷ C × D
        s1=a+b; s2=s1/c
        if not(nice(s1,8) and nice(s2,24)): return None
        ans=s2*d; q=f"（{sa} ＋ {sb}）÷ {sc} × {sd}"; mk=[(a+b/c*d,'K'),(s1/(c*d),'J'),(s1*c*d,'G')]
        steps=stp([f"{sa} ＋ {sb} ＝ {fm(s1)}",f"{fm(s1)} ÷ {sc} ＝ {fm(s2)}",f"{fm(s2)} × {sd} ＝ {fm(ans)}"]); h=f"かっこの中を先に計算する。小数を分数に：{convs([B,C])}。{recip(c,sc)}"
    elif form=='F6b':                   # （A − B）× D ÷ C
        s1=a-b
        if s1<=0: return None
        s2=s1*d
        if not(nice(s1,8) and nice(s2,24)): return None
        ans=s2/c; q=f"（{sa} − {sb}）× {sd} ÷ {sc}"; mk=[(a-b*d/c,'K'),(s1*d*c,'G')]
        steps=stp([f"{sa} − {sb} ＝ {fm(s1)}",f"{fm(s1)} × {sd} ＝ {fm(s2)}",f"{fm(s2)} ÷ {sc} ＝ {fm(ans)}"]); h=f"かっこの中を先に計算する。小数を分数に：{convs([B,C])}。{recip(c,sc)}"
    elif form=='F7':                    # A ÷ C − B × D
        s1=a/c; s2=b*d
        if not(nice(s1,24) and nice(s2,24)): return None
        ans=s1-s2; q=f"{sa} ÷ {sc} − {sb} × {sd}"; mk=[((s1-b)*d,'J'),(a*c-s2,'G'),(s1+s2,'S')]
        steps=stp([f"{sa} ÷ {sc} ＝ {fm(s1)}",f"{sb} × {sd} ＝ {fm(s2)}",f"{fm(s1)} − {fm(s2)} ＝ {fm(ans)}"]); h=f"小数を分数に：{convs([B,C])}。{recip(c,sc)}わり算とかけ算を先に、それぞれ計算してから、さいごにひく。"
    if not nice(ans) or ans<F(1,4): return None
    seen={ans}; ms=[]
    for v,k in mk:
        if v>0 and v not in seen: seen.add(v); ms.append(f"{fm(v)}:{k}")
    return q,ans,steps,h,';'.join(ms),(sb,sc,sd,sa)
def unit(title,plan):
    out.append(title); used=set(); nint=0
    for form,n in plan:
        got=0; tries=0
        while got<n and tries<200000:
            tries+=1; r=make(form)
            if not r: continue
            q,ans,steps,h,ms,key=r
            if key[:2] in used or key[2] in [k[2] for k in list(used)[-3:]]: continue
            if ans.denominator==1:
                if nint>=n//3+1: continue
                nint+=1
            used.add(key); got+=1
            out.append(f"{q} ＝ ？|{fm(ans)}|@NUM|{steps}|{h}|{ms}")
        assert got==n,(form,got)
unit("#M5|計算⑤　小数と分数のまざった計算（基本）",[('F1',12),('F2',6),('F2b',6)])
unit("#M6|計算⑥　小数と分数のまざった計算（いろいろな形）",[('F3',5),('F5',4),('F5b',4),('F6',5),('F6b',3),('F7',3)])
open('calc_units.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(out))
