import re,html,glob,os,hashlib,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
O='site';shutil.rmtree(O,ignore_errors=True)
for d in('img','fonts'):os.makedirs(f'{O}/{d}')
EXT={'image/webp':'webp','image/png':'png','image/jpeg':'jpg','image/svg+xml':'svg','font/woff2':'woff2','image/avif':'avif'}
os.makedirs('cache',exist_ok=True)
def get(u,sub):
    h=hashlib.md5(u.encode()).hexdigest()[:10];c=f'cache/{h}'
    if not os.path.exists(c+'.t'):
        r=subprocess.run(['curl','-sSf','-m','90','--retry','3','-H','Accept: image/webp,image/*,*/*;q=0.8','-H','User-Agent: Mozilla/5.0 Chrome/120','-w','%{content_type}','-o',c,u],capture_output=True,text=True)
        if r.returncode:raise SystemExit(f'FAIL {u} {r.stderr}')
        open(c+'.t','w').write(r.stdout.split(';')[0])
    t=open(c+'.t').read();e=EXT.get(t)
    if not e:
        e='woff2' if sub=='fonts' and open(c,'rb').read(4)==b'wOF2' else None
    assert e,(u,t)
    base=re.sub(r'[^a-z0-9-]','',os.path.basename(u.split('?')[0]).rsplit('.',1)[0].lower())[:50] if sub=='img' else 'f'
    p=f'{sub}/{base}-{h}.{e}';shutil.copy(c,f'{O}/{p}');return p
# fonts: latin + latin-ext (naira sign)
f=open('raw/fonts.css').read();keep=[]
for b in re.findall(r'(?:/\*.*?\*/\s*)?@font-face\s*{[^}]*}',f,re.S):
    u=re.search(r'url\(["\']?([^)"\']+)',b).group(1)
    s=re.search(r'subset=([\w-]+)',u)
    if s and s.group(1) in('latin','latin-ext'):
        keep.append(b.replace(u,get(u.replace(' ','%20'),'fonts')))
assert keep
open(f'{O}/fonts.css','w').write('\n'.join(keep))
shutil.copy('raw/site.css',f'{O}/site.css')
shutil.copy('extra.js',f'{O}/site.js');shutil.copy('extra.css',f'{O}/extra.css')
pages={}
for p in glob.glob('raw/*.html'):
    t=open(p).read()
    t=re.sub(r'<script(?![^>]*ld\+json)[^>]*>.*?</script>','',t,flags=re.S)
    t=re.sub(r'<astro-island[^>]*?props="[^"]*"[^>]*>','<astro-island>',t)
    t=re.sub(r'<link[^>]*rel="(?:preconnect|prefetch|preload|modulepreload)"[^>]*>','',t)
    t=re.sub(r'<link[^>]*cdn\.zyrosite\.com[^>]*>','',t)
    t=re.sub(r'<link[^>]*/_astro[^>]*>','<link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="site.css">',t)
    t=re.sub(r'<meta name="generator"[^>]*>','',t)
    pages[os.path.basename(p)]=t
R=r'https://(?:assets\.zyrosite\.com|images\.unsplash\.com|i\.ytimg\.com)/[^"\'\s)<>]+'
us=sorted({u for t in pages.values() for u in re.findall(R,t)})
with ThreadPoolExecutor(8) as x:m=dict(zip(us,x.map(lambda u:get(html.unescape(u),'img'),us)))
slugs=[n[:-5] for n in pages]
for n,t in pages.items():
    ab=lambda mm:mm.group(1)+'https://joshuaediale.com/'+m[mm.group(2)]
    t=re.sub(r'(<meta[^>]*content=")('+R+')',ab,t)
    ld=lambda mm:re.sub(R,lambda k:'https://joshuaediale.com/'+m[k.group(0)] if k.group(0) in m else k.group(0),mm.group(0))
    t=re.sub(r'<script[^>]*ld\+json.*?</script>',ld,t,flags=re.S)
    t=re.sub(R,lambda k:m[k.group(0)],t)
    t=re.sub(r'href="/"','href="./"',t)
    t=re.sub(r'href="/([a-z0-9-]+)"',lambda k:f'href="{k.group(1)}"',t)
    t=t.replace('</head>','<link rel="stylesheet" href="extra.css"><noscript><style>.transition,.transition *{opacity:1!important;transform:none!important}</style></noscript></head>').replace('</body>','<script src="site.js"></script></body>')
    assert 'zyrosite' not in t,(n,re.findall(r'.{60}zyrosite.{60}',t)[:3])
    open(f'{O}/{n}','w').write(t)

order=['the-anointing-is-not-enough','your-gift-is-not-what-sets-you-apart','loud-is-not-the-same-as-good','your-live-clips-are-your-real-report-card','why-your-voice-shakes-when-people-are-watching','the-trap-of-compensatory-activities','think-like-a-bet-company']
def meta(t,k):
    x=re.search(r'<meta[^>]*content="([^"]*)"[^>]*(?:property|name)="'+k+r'"|<meta[^>]*(?:property|name)="'+k+r'"[^>]*content="([^"]*)"',t);return x[1] or x[2]
cards=''
for sl in order:
    t=open(f'{O}/{sl}.html').read();im=meta(t,'og:image').replace('https://joshuaediale.com/','')
    pl=re.sub(r'[|\s]*\|[|\s]*','|',re.sub(r'<[^>]+>','|',t));k=re.search(r'\|(MUSIC|BUSINESS)\|Joshua Ediale\|([\d/]+)\|(?:[^|]{0,3}\|)?(\d+ min read)',pl);assert k,(sl)
    cards+=f'<a class="post-card" href="{sl}"><img src="{im}" alt="" loading="lazy" width="1440" height="756"><span>{k[1]}</span><h3>{meta(t,"og:title")}</h3><p>{meta(t,"description")}</p><small>Joshua Ediale<br>{k[2]} · {k[3]}</small></a>'
t=open(f'{O}/blog.html').read()
t,c=re.subn(r'<div class="block-blog-list__empty-block".*?</div><div class="pagination.*?</button></div>',lambda _:'<div class="post-grid">'+cards+'</div>',t,count=1,flags=re.S);assert c==1
open(f'{O}/blog.html','w').write(t)
open(f'{O}/404.html','w').write('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Page not found</title><body style="background:#111;color:#fff;font:18px sans-serif;text-align:center;padding:20vh 20px">Page not found. <a style="color:#ff8000" href="https://joshuaediale.com/">Go to the home page</a>')
open(f'{O}/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://joshuaediale.com/sitemap.xml\n')
open(f'{O}/.nojekyll','w').write('')
subprocess.run(['curl','-s','https://joshuaediale.com/sitemap.xml','-o',f'{O}/sitemap.xml'])
# link check
for n in pages:
    t=open(f'{O}/{n}').read()
    for a in re.findall(r'href="([a-z0-9-]+)"',t):
        if a not in slugs:print('BROKEN',n,a)
    for a in re.findall(r'(?:img|fonts)/[\w.-]+',t):
        if not os.path.exists(f'{O}/{a}') and '-' in a and not a.startswith('img/0'):print('MISSING',n,a)
print(len(pages),'pages',len(m),'images')
