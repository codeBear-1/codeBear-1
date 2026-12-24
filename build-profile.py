"""Build a self-contained GitHub profile. Python 3.10+, standard library only."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from datetime import date
from urllib.request import Request, urlopen
import json
import re

ROOT = Path(__file__).resolve().parent
C = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__(); self.days = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-date' in a and 'data-level' in a:
            self.days[a['data-date']] = int(a['data-level'])

def calendar():
    req = Request(f"https://github.com/users/{C['username']}/contributions", headers={'User-Agent':'GitHub-Profile','Accept-Language':'en-US'})
    with urlopen(req, timeout=30) as r: raw = r.read().decode()
    p = Calendar(); p.feed(raw)
    if len(p.days) < 300 or any(v not in range(5) for v in p.days.values()):
        raise ValueError('Invalid GitHub calendar; existing artwork is preserved.')
    return sorted(p.days.items())

def svg(w,h,body,dark=False):
    fg,muted,line,bg = ('#e6e5e1','#9aabc0','#34445a','#0d1117') if dark else ('#252a35','#7a8595','#dce2ec','#ffffff')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><style>text{{font-family:Georgia,'Times New Roman','Microsoft YaHei',serif;fill:{fg}}}.m{{fill:{muted}}}.a{{fill:#6b83d8}}.l{{stroke:{line};fill:none}}.s{{font-family:'Microsoft YaHei',sans-serif}}.i{{font-style:italic}}</style><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>'''

def txt(x,y,s,text,cls='',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{s}" class="{cls}" {extra}>{escape(str(text))}</text>'

def landscape(x,y,scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale})"><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#c3cee9"/><stop offset="1" stop-color="#f5e0d1"/></linearGradient></defs><rect width="380" height="205" rx="2" fill="url(#sky)"/><circle cx="291" cy="49" r="22" fill="#fff6e3"/><path d="M0 137L61 65L127 125L207 44L307 135L380 91V205H0" fill="#9aaacb"/><path d="M154 96L207 44L252 88L220 78L205 62L185 88Z" fill="#e9edf7"/><path d="M0 167L87 110L169 162L280 103L380 160V205H0" fill="#697fa5"/><path d="M0 180Q100 156 188 181T380 171V205H0" fill="#425c7e"/><path d="M183 180Q270 182 225 188T246 199" stroke="#e5cbbb" fill="none" stroke-width="2"/><g fill="#293f5d"><path d="M29 173l12-34l12 34h-9v24h-6v-24Z"/><path d="M335 163l15-45l15 45h-12v38h-6v-38Z"/></g><path d="M0 205H380" stroke="#7185ae"/></g>'''

def bear(x,y,scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke="#556a94" stroke-width="2"><ellipse cx="57" cy="108" rx="61" ry="5" fill="#e5eaf5" stroke="none"/><circle cx="26" cy="24" r="15" fill="#9aacd0"/><circle cx="86" cy="24" r="15" fill="#9aacd0"/><rect x="15" y="19" width="82" height="70" rx="32" fill="#b9c7e0"/><ellipse cx="57" cy="63" rx="22" ry="17" fill="#f5ecdf" stroke="none"/><g fill="#344565" stroke="none"><circle cx="37" cy="45" r="3"/><circle cx="76" cy="45" r="3"/><ellipse cx="57" cy="59" rx="5" ry="3"/></g><path d="M57 63v6m-6-1q6 6 12 0" fill="none"/><rect x="7" y="77" width="101" height="29" rx="3" fill="#e9edf6"/><path d="M0 107h116"/><path d="M49 87l-5 5l5 5m17-10l5 5l-5 5m-9-12l-3 14" fill="none"/></g>'''

def hero(w,dark):
    narrow=w<600; h=530 if narrow else 370
    b=txt(0,30,12,'A SMALL CORNER OF THE INTERNET','m', 'letter-spacing="2"')
    b+=txt(0,103,61 if narrow else 67,C['name'],'i')+txt(280 if narrow else 305,103,48,'·','a')
    b+='<path d="M0 119Q150 108 343 119" stroke="#8192df" stroke-width="1.5" fill="none"/>'
    b+=txt(0,155,20,C['tagline'])+txt(0,182,14,'Learning, building, one small step at a time.','m i')
    b+=txt(0,213,14,'github.com / '+C['username']+' ↗','a i')
    if narrow:
        b+=landscape(0,245,1.08)+txt(0,503,17,'Still learning. Always curious.','i')+bear(300,440,.65)
    else:
        b+=landscape(429,25,1)+txt(809,249,12,'a quiet place to begin','m i','text-anchor="end"')
        b+=txt(0,283,22,'Stay curious.','i')+txt(151,283,17,'保持好奇，慢慢生长。','m')
        b+=txt(0,316,14,C['focus'],'m')+txt(0,342,12,'CODE · LEARN · REPEAT','a','letter-spacing="2"')+bear(664,255,.9)
    return svg(w,h,b,dark)

def label(w,zh,en,num,dark):
    b=txt(0,39,19,zh)+txt(120,39,13,en,'m i')
    b+=f'<path d="M{270 if w>600 else 260} 34H{w-38}" class="l"/>'+txt(w-20,39,12,num,'a i')
    return svg(w,65,b,dark)

def card(w,item,i,dark):
    n=w<600
    b=txt(0,32,16,['i.','ii.','iii.','iv.'][i],'a i')+txt(38,32,24,item['repo'])
    if not n: b+=f'<path d="M390 25H{w-66}" class="l" stroke-dasharray="1 5"/>'+txt(w-5,32,14,'Fork ↗','m i','text-anchor="end"')
    b+=txt(38,61,14 if n else 16,item['zh'])+txt(38,85,12 if n else 13,item['en'],'m i')
    if n: b+=txt(38,108,11,'FORK · 学习与实践','a')
    return svg(w,125 if n else 108,b,dark)

def year(w,days,dark):
    n=w<600; active=sum(level>0 for _,level in days)
    b=txt(0,38,31,active)+txt(57,37,14,'个活跃日 · active days','m')
    b+=txt(0,66,13,days[0][0]+' — '+days[-1][0],'m i')
    cols=27 if n else 53; pitch=15; size=11; start=date.fromisoformat(days[0][0]); pad=(start.weekday()+1)%7
    colors=['#e9edf3','#c4d0f1','#8da5e0','#5f7ac2','#3b5595'] if not dark else ['#1d2736','#2b3e65','#486098','#6c87c5','#a2b7eb']
    for j,(d,level) in enumerate(days):
        idx=j+pad; col=idx//7; row=idx%7
        block=col//cols; x=(col%cols)*pitch; y=92+row*pitch+block*134
        b+=f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2" fill="{colors[level]}"><title>{d}: GitHub activity level {level}</title></rect>'
    base=340 if n else 221
    b+=txt(0,base,12,'每一点，都是走过的路。','m')+txt(w,base,11,'GitHub · public activity','m i','text-anchor="end"')
    return svg(w,base+20,b,dark)

def pause(w,dark):
    n=w<600
    b=landscape(0,0,w/380)+txt(0,(w/380)*205+35,16,'给代码一点时间，也给生活留一点空白。','m')
    return svg(w,(w/380)*205+62,b,dark)

def footer(w,dark):
    b=f'<path d="M0 15H{w}" class="l"/>'+txt(0,60,18,'慢慢来，写下的每一行都算数。','i')+txt(0,88,12,C['name']+' / '+C['username'],'m i')+txt(w,88,13,'✧','a','text-anchor="end"')
    return svg(w,111,b,dark)

def picture(name,alt,url=None):
    p=f'''<picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="{name}-narrow-dark.svg"><source media="(max-width: 600px)" srcset="{name}-narrow-light.svg"><source media="(prefers-color-scheme: dark)" srcset="{name}-dark.svg"><img src="{name}-light.svg" alt="{escape(alt,quote=True)}" width="100%"></picture>'''
    return f'<a href="{url}">{p}</a>' if url else p

def main():
    days=calendar()  # Fetch and validate before writing any files.
    for narrow,w in [(False,820),(True,420)]:
        for dark in [False,True]:
            suffix=('-narrow' if narrow else '')+('-dark' if dark else '-light')+'.svg'
            art={'hero':hero(w,dark),'label-work':label(w,'一些探索','selected explorations','01',dark),'label-year':label(w,'这一年','the past year','02',dark),'label-pause':label(w,'片刻留白','a little breathing room','03',dark),'year':year(w,days,dark),'pause':pause(w,dark),'footer':footer(w,dark)}
            for i,item in enumerate(C['projects']): art['work-'+str(i+1)]=card(w,item,i,dark)
            for name,content in art.items(): (ROOT/(name+suffix)).write_text(content,encoding='utf-8')
    parts=[picture('hero',C['name']+' — '+C['tagline']),picture('label-work','一些探索 · selected explorations')]
    for i,p in enumerate(C['projects']): parts.append(picture('work-'+str(i+1),p['repo']+'（Fork 学习项目）：'+p['zh'],'https://github.com/'+C['username']+'/'+p['repo']))
    parts+=['<sub>以上为 Fork 学习项目，原作者与来源请见各仓库。 · Learning from open source.</sub>',f'<a href="https://github.com/{C["username"]}?tab=repositories">全部仓库 / All repositories ↗</a>',picture('label-year','这一年 · the past year'),picture('year',str(sum(v>0 for _,v in days))+' 个活跃日；公开 GitHub 活动，更新于 '+days[-1][0],f'https://github.com/{C["username"]}#contribution-activity'),picture('label-pause','片刻留白 · a little breathing room'),picture('pause','原创矢量山水插画 · A quiet landscape'),picture('footer','慢慢来，写下的每一行都算数。')]
    (ROOT/'README.md').write_text('<!-- Generated by build-profile.py. Edit profile.json to personalize. -->\n\n'+'\n\n'.join('<p>'+p+'</p>' for p in parts)+'\n',encoding='utf-8')
    print(f'Built 44 SVGs and README. {len(days)} real calendar days; {sum(v>0 for _,v in days)} active days.')

if __name__=='__main__': main()
