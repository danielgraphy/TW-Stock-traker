import sys,re
sys.path.insert(0,'../opt');import gen
def fuji(cx,py,by,w,u):
    h=by-py;t=.085*w;X=lambda f:round(cx+f*w,1);Y=lambda f:round(py+f*h,1)
    m=f'M{X(-1)} {by}C{X(-.56)} {Y(.86)} {X(-.27)} {Y(.46)} {X(-.085)} {py}L{X(-.04)} {Y(.025)} {X(0)} {Y(.005)} {X(.045)} {Y(.03)} {X(.085)} {py}C{X(.27)} {Y(.46)} {X(.56)} {Y(.86)} {X(1)} {by}Z'
    z=[(-.5,.30),(-.21,.37),(-.165,.29),(-.12,.42),(-.075,.31),(-.02,.46),(.03,.32),(.085,.43),(.125,.30),(.18,.39),(.5,.30)]
    snow='M'+' '.join(f'{X(a)} {Y(b)}' for a,b in z)+f'V{py-9}H{X(-.5)}Z'
    return f'<clipPath id="{u}"><path d="{m}"/></clipPath><path d="{m}" fill="#5f86ab"/><g clip-path="url(#{u})"><path d="M{X(.045)} {py}L{X(.02)} {Y(.4)} {X(.12)} {by}H{X(1)}V{py}Z" fill="#4c7196"/><path d="{snow}" fill="#fff"/><path d="M{X(.045)} {py}L{X(.03)} {Y(.32)} {X(.085)} {Y(.43)} {X(.125)} {Y(.30)} {X(.18)} {Y(.39)} {X(.5)} {Y(.30)}V{py}Z" fill="#dbe4ec"/></g>'
R='/home/user/ig-split/'
ic=gen.icon('ana','side','i').replace('translate(268 240) rotate(-22) scale(.74 .96)','translate(270 304) rotate(-20) scale(.72 .92)').replace(' ><defs>','><defs>')
a=f'<rect x="60" y="76" width="392" height="360" fill="{gen.CREAM}"/>';assert a in ic
ic=ic.replace(a,a+fuji(256,122,440,300,'fj'));open(R+'icon.svg','w').write(ic+'\n')
s=open('p_old.html').read();k=[0]
def sub(m):
    k[0]+=1;u=f'p{k[0]}'
    return f'<rect width="1160" height="450" fill="#eedfc6"/>{fuji(580,52,452,640,u+"f")}<path d="M-40 450V424C160 400 330 432 580 420S1000 404 1200 426V450Z" fill="#23424f"/><filter id="{u}s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#1b2a3a" flood-opacity=".35"/></filter><g filter="url(#{u}s)"><g transform="translate(588 286) rotate(-12) scale(1.4)">{gen.side("ana",u)}</g></g>'
s=re.sub(r'<rect width="1160" height="450" fill="#f3e6d2"/>.*?<g transform="translate\(592 208\) rotate\(58\) scale\(1\.36\)">.*?</g>',sub,s,flags=re.S)
s=s.replace('.dots .on{background:#ff6b47}','.dots .on{background:#123c8c}')
i=s.index('<div class="app">')+17;j=s.index('</svg>',i)+6
open('p.html','w').write(s[:i]+ic+s[j:]);print(k)
