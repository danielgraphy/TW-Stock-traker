CREAM='#eedfc6'
flower=lambda x,y,r,c:f'<g transform="translate({x} {y})">'+''.join(f'<circle r="{r*.56:.1f}" cx="0" cy="{-r*.62:.1f}" transform="rotate({72*i})" fill="{c}"/>' for i in range(5))+f'<circle r="{r*.24:.1f}" fill="#fff"/></g>'
FUS='M-218-14C-176-34-130-46-84-46H120C172-46 214-24 226 2 214 30 172 46 120 46H-60C-120 42-180 18-218-14Z'
FIN='M-196-18-233-126Q-237-140-223-140H-192Q-182-140-176-131L-108-40Z'
FTOP='M0-210C19-210 28-180 28-146V126C28 160 14 190 0 200-14 190-28 160-28 126V-146C-28-180-19-210 0-210Z'
L={
'eva':dict(n='長榮',fin='#006b4b',find='<path d="M-240-84C-200-70-160-84-130-112L-118-92C-154-60-200-48-236-60Z" fill="#f58220"/>',body='<path d="M-240-80H-190C-150 0-80 20 30 20H240V60H-240Z" fill="#006b4b"/><path d="M-190-80C-150 0-80 20 30 20H240" fill="none" stroke="#f58220" stroke-width="10"/>',eng='#006b4b',
 top='<path d="M-40 70C-20 96 20 96 40 70V210H-40Z" fill="#006b4b"/><path d="M-40 66C-20 92 20 92 40 66" fill="none" stroke="#f58220" stroke-width="10"/>',stab='#006b4b',tf='#f58220',tip='#006b4b'),
'ana':dict(n='ANA',fin='#123c8c',find='<path d="M-250-60-120-150H-96L-236-20Z" fill="#1ea0e6"/>',body='<path d="M-240-70H-186C-150-4-90 10 20 10H240V24H20C-110 24-170 6-210-50Z" fill="#123c8c"/><path d="M-216-50C-176 6-110 24 20 24H240V34H10C-130 34-190 10-230-40Z" fill="#1ea0e6"/>',eng='#123c8c',
 top='<path d="M-40 84 40 40V210H-40Z" fill="#123c8c"/><path d="M-40 84 40 40V62L-40 106Z" fill="#1ea0e6"/>',stab='#123c8c',tf='#1ea0e6',tip='#123c8c'),
'jal':dict(n='JAL',fin='#ffffff',find='<circle cx="-178" cy="-84" r="31" fill="#d1001f"/>',body='<path d="M-240 24H240V60H-240Z" fill="#d5d3d0"/>',eng='#c9c6c2',
 top='<circle cx="0" cy="118" r="23" fill="#d1001f"/>',stab='#ffffff',tf='#d1001f',tip='#d1001f'),
'cal':dict(n='華航',fin='#ffffff',find=flower(-178,-86,34,'#e4578a'),body='<path d="M-240-10H-206C-150 16-80 20 30 20H240V60H-240Z" fill="#8f9ad0"/><path d="M-206-10C-150 16-80 20 30 20H240" fill="none" stroke="#33408f" stroke-width="8"/>',eng='#33408f',
 top='<path d="M-40 40H-20V210H-40ZM40 40H20V210H40Z" fill="#8f9ad0" opacity="0"/>'+flower(0,112,25,'#e4578a'),stab='#8f9ad0',tf='#33408f',tip='#33408f')}
def side(k,u):
    l=L[k];win=''.join(f'<rect x="{x}" y="-18" width="9" height="13" rx="4"/>' for x in range(-88,150,24))
    ln='stroke="#cdbb9b" stroke-width="3"' if l['fin']=='#ffffff' else ''
    return f'''<clipPath id="{u}a"><path d="{FUS}"/></clipPath><clipPath id="{u}b"><path d="{FIN}"/></clipPath>
<path d="{FIN}" fill="{l['fin']}" {ln}/><g clip-path="url(#{u}b)">{l['find']}</g>
<path d="{FUS}" fill="#fff"/><g clip-path="url(#{u}a)">{l['body']}</g>
<g fill="#2d3438">{win}<path d="M170-26H190Q204-18 212-8H176Q170-8 170-14Z"/></g>
<path d="M-168-6-222 34Q-228 42-216 42H-200L-118 8Z" fill="#d9d5ce"/>
<rect x="12" y="50" width="78" height="38" rx="17" fill="{l['eng']}"/><path d="M74 50h4a16 19 0 0 1 0 38h-4z" fill="#2d3438"/>
<path d="M36 14-78 128Q-86 140-72 140H-54Q-44 140-37 132L112 24Z" fill="#fff"/><path d="M-54 140Q-44 140-37 132L112 24 90 18-68 140Z" fill="#c9c4bb"/>'''
def top(k,u):
    l=L[k];w='M20-58 196 62Q202 67 202 76V92L20 44Z';st='M12 138 76 180Q80 183 80 190V202L10 180Z'
    half=lambda sh:f'<path d="{w}" fill="{sh}"/><path d="M176 48 196 62Q202 67 202 76V92L176 85Z" fill="{l["tip"]}"/><rect x="70" y="-52" width="26" height="58" rx="12" fill="{l["eng"]}"/><path d="{st}" fill="{l["stab"]}"/>'
    return f'''<clipPath id="{u}a"><path d="{FTOP}"/></clipPath><g transform="scale(-1 1)">{half('#fff')}</g>{half('#dcd7ce')}
<path d="{FTOP}" fill="#fff"/><g clip-path="url(#{u}a)">{l['top']}<rect x="8" y="-220" width="30" height="430" fill="#000" opacity=".1"/></g><path d="M-15-172Q0-186 15-172L12-158Q0-166-12-158Z" fill="#2d3438"/><path d="M-4 150H4L3 206H-3Z" fill="{l['tf']}"/>'''
def icon(k,v,u,size=''):
    clips=''.join(f'<rect x="{x}" y="76" width="122" height="360" rx="18"/>' for x in(60,195,330))
    g=side(k,u) if v=='side' else top(k,u)
    t='translate(268 240) rotate(-22) scale(.74 .96)' if v=='side' else 'translate(284 228) rotate(45) scale(.92)'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" {size}><defs><clipPath id="{u}c">{clips}</clipPath><filter id="{u}s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="9" stdDeviation="7" flood-color="#5a4320" flood-opacity=".38"/></filter></defs>
<rect width="512" height="512" fill="#1b1b1d"/><g clip-path="url(#{u}c)"><rect x="60" y="76" width="392" height="360" fill="{CREAM}"/><g filter="url(#{u}s)"><g transform="{t}">{g}</g></g></g></svg>'''
if __name__=='__main__':
    h='<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@500;700&display=block"><style>body{margin:0;width:1240px;background:#fff;color:#1b1b1d;font:500 22px "Noto Sans TC";padding:40px;box-sizing:border-box}section{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin:16px 0 36px}h2{font-size:28px;margin:0}figure{margin:0}.b svg{display:block;width:100%;border-radius:58px}figcaption{display:flex;align-items:center;gap:14px;margin-top:14px}.s{width:60px;height:60px;border-radius:14px;overflow:hidden}.s svg{display:block}</style>'
    for v,t,c in(('top','A　俯視','A'),('side','B　側面','B')):
        h+=f'<h2>{t}</h2><section>'
        for i,k in enumerate(('ana','jal','cal','eva'),1):
            h+=f'<figure><div class="b">{icon(k,v,f"{v}{k}1")}</div><figcaption><div class="s">{icon(k,v,f"{v}{k}2")}</div>{c}{i}　{L[k]["n"]}風</figcaption></figure>'
        h+='</section>'
    open('sheet.html','w').write(h)
