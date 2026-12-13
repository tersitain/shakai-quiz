# 生成した問題を、式の文字列から計算しなおして確かめる（作るときとは別の方法）
from fractions import Fraction as F
import re,sys
def num(t):
    t=t.strip()
    if '_' in t: w,r=t.split('_'); return int(w)+F(r)
    return F(t)
def ev(s):
    # 先に数（分数の「/」をふくむ）を取り出してから、記号をおきかえる（÷ と分数の / をまぜない）
    s=re.sub(r'(\d+_\d+/\d+|\d+/\d+|\d+\.\d+|\d+)',lambda m:f"N('{m.group(1)}')",s)
    s=s.replace('（','(').replace('）',')').replace('｛','(').replace('｝',')').replace('＋','+').replace('−','-').replace('×','*').replace('÷','/').replace(' ','').replace('\u3000','')
    return eval(s,{'N':num})
bad=0;cnt={};unit=None
for ln in open(sys.argv[1] if len(sys.argv)>1 else 'calc_units.txt',encoding='utf-8').read().split('\n'):
    if not ln: continue
    if ln[0]=='#': unit=ln[1:3]; continue
    if unit[0]!='M': continue
    f=ln.split('|'); cnt[unit]=cnt.get(unit,0)+1
    if f[2]=='@NUM':
        q=f[0].replace(' ＝ ？',''); a=num(f[1])
        if ev(q)!=a: print('ANS',ln[:60],ev(q)); bad+=1
        if len(f)!=6: print('FIELDS',ln[:50]); bad+=1
        for stp in re.split(r'[①②③④⑤]',f[3]):
            parts=[p for p in stp.replace('3.14 でまとめる。','').split('＝') if p.strip()]
            if len(parts)>=2:
                vals=[ev(p) for p in parts]
                if len(set(vals))!=1: print('STEP',stp,vals); bad+=1
        if '＝ '+f[1] not in f[3]: print('STEPEND',ln[:60]); bad+=1
        for c in filter(None,f[5].split(';')):
            v,k=c.split(':')
            if num(v)==a or k not in 'TJKGS': print('MIST',c,ln[:40]); bad+=1
    else:
        q,a,d,h=f; ds=d.split(';'); assert len(ds)==3
        m=re.match(r'^(\S+) を(?:仮分数|分数|小数)になおすと？$',q)
        if m:
            if num(m.group(1))!=num(a): print('CONV',ln); bad+=1
            if any(num(x)==num(a) for x in ds) or len({num(x) for x in ds})!=3: print('DIST',ln); bad+=1
        elif q.endswith('＝ ？'):
            if ev(q[:-4])!=num(a): print('M3',ln,ev(q[:-4])); bad+=1
            if any(num(x)==num(a) for x in ds) or len(set(ds))!=3: print('DIST',ln); bad+=1
        else:
            m=re.match(r'^「([÷×])([\d.]+)」は、どの計算と同じ？$',q); o,x=m.group(1),F(m.group(2)); cor=x if o=='×' else 1/x
            eff=lambda t:(num(t[1:]) if t[0]=='×' else 1/num(t[1:]))
            if eff(a)!=cor: print('RECIP',ln); bad+=1
            for t in ds:
                if eff(t)==cor: print('DIST-EQ',ln,t); bad+=1
print(cnt,sum(cnt.values()),'bad',bad)
sys.exit(1 if bad else 0)
