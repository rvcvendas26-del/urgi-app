import os,json,html,shutil,datetime,urllib.parse as U
from dados import *
ROOT='/home/claude/urgi-app'; OUT=ROOT+'/servicos'; BASE='https://app.urgi.com.br/servicos/'
WA='5511918313755'; HOJE=datetime.date.today().isoformat()
e=html.escape
IMG={'desentupidora':'desentupidora','chaveiro':'chaveiro','borracheiro':'borracheiro','guincho':'guincho','cacamba':'cacamba','dedetizacao':'dedetizacao'}
CSS='''@font-face{font-family:Archivo;src:url(/servicos/archivo.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%;font-display:swap}
:root{--ac:#1A3FE0;--sig:#FF6A1F;--ink:#0B1433;--bg:#f4f6fb;--mut:#525b72;--line:rgba(11,20,51,.14);--wa:#128C4A}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%}
body{font:17px/1.6 Archivo,system-ui,sans-serif;color:var(--ink);background:var(--bg);padding-bottom:84px}
a{color:var(--ac)}a:focus-visible{outline:3px solid var(--sig);outline-offset:3px}
.w{max-width:1040px;margin:0 auto;padding:0 20px}
header{background:#fff;border-bottom:1px solid var(--line)}header .w{display:flex;justify-content:space-between;align-items:center;min-height:62px;gap:16px}
.lg{font-weight:800;font-stretch:125%;font-size:24px;text-decoration:none;color:var(--ink);letter-spacing:-.01em}.lg i{color:var(--sig);font-style:normal}
header nav a{font-size:15px;font-weight:600;text-decoration:none;display:inline-block;padding:12px 0}
.mg{font-size:14px;color:var(--mut);padding:16px 0 0}.mg a{color:var(--mut)}
.hero{display:grid;gap:26px;padding:20px 0 36px}
h1{font-size:clamp(31px,6.4vw,54px);line-height:1.06;font-weight:800;font-stretch:112%;letter-spacing:-.02em;text-wrap:balance}
h2{font-size:clamp(23px,3.6vw,31px);line-height:1.18;font-weight:800;font-stretch:108%;letter-spacing:-.01em;margin-bottom:14px;text-wrap:balance}
h3{font-size:18px;line-height:1.35;margin-bottom:4px}
.ld{font-size:19px;line-height:1.55;margin:16px 0 22px;max-width:60ch}
.bt{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:12px 26px;border-radius:14px;background:var(--wa);color:#fff;font-weight:700;font-size:18px;text-decoration:none;text-align:center}
.bt:hover{background:#0e763e}.sb{font-size:15px;color:var(--mut);margin-top:10px}
.hero img{width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;border-radius:18px;display:block}
.cap{font-size:13px;color:var(--mut);margin-top:6px}
section{padding:34px 0;border-top:1px solid var(--line)}p{max-width:68ch}p+p{margin-top:12px}
.ag{background:var(--ink);color:#fff;border-radius:18px;padding:26px 24px;margin:0 0 34px}.ag ol{padding-left:24px}.ag li{margin:10px 0;max-width:64ch}.ag li::marker{color:var(--sig);font-weight:800}
.ps{display:grid;gap:18px}.ps div{border-left:4px solid var(--ac);padding-left:16px}.ps p{color:var(--mut)}
.fq{display:grid;gap:22px}.fq p{color:#333c55}
.ls{list-style:none;display:grid;gap:0 28px}.ls a{display:block;padding:13px 0;border-bottom:1px solid var(--line);text-decoration:none;font-weight:600}.ls a:hover{text-decoration:underline}
.fim{background:var(--ac);color:#fff;border-radius:18px;padding:30px 24px;margin:10px 0 40px}.fim p{margin:0 0 18px}
footer{font-size:14px;color:var(--mut);padding:24px 0 34px;border-top:1px solid var(--line)}footer p+p{margin-top:6px}
.fx{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid var(--line);padding:10px 16px calc(10px + env(safe-area-inset-bottom));z-index:5}.fx .bt{width:100%;min-height:54px}
@media(min-width:800px){body{padding-bottom:0}.fx{display:none}.hero{grid-template-columns:1.15fr .85fr;gap:44px;align-items:center;padding:30px 0 50px}.ps{grid-template-columns:repeat(3,1fr)}.ls{grid-template-columns:1fr 1fr}.ag{padding:32px 36px}.fim{padding:40px}.fq{grid-template-columns:1fr 1fr;gap:28px 44px}section{padding:46px 0}}'''
def wa(msg): return f'https://wa.me/{WA}?text='+U.quote(msg)
PG=[]
def page(slug,srv,h1,title,desc,lead,msg,corpo,faq,trilha):
    url=BASE+(slug+'/' if slug else ''); b=e(wa(msg)); img=f'/site/img/{IMG[srv]}.webp' if srv else None
    ld=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(trilha+[(h1,url)])]}]
    if srv: ld.append({"@type":"Service","name":S[srv][0],"serviceType":S[srv][0],"url":url,"areaServed":[{"@type":"City","name":c} for c in C.values()],"provider":{"@type":"Organization","name":"URGI Serviços","legalName":"RVC VENDAS LTDA","url":"https://urgi.com.br/","email":"urgiservicos@gmail.com"}})
    if faq: ld.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    fq='' if not faq else '<section><div class="w"><h2>Dúvidas comuns</h2><div class="fq">'+''.join(f'<div><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q,a in faq)+'</div></div></section>'
    h=f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#1A3FE0">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://app.urgi.com.br{img or '/icon-512.png'}">
<link rel="icon" href="/icon-192.png"><link rel="preload" href="/servicos/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/servicos/p.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("</","<\\/")}</script></head><body>
<header><div class="w"><a class="lg" href="https://urgi.com.br/">URGI<i>.</i></a><nav><a href="/servicos/">Todos os serviços</a></nav></div></header>
<main><div class="w"><p class="mg">{' / '.join(f'<a href="{u}">{e(n)}</a>' for n,u in trilha) or 'URGI Serviços'}</p>
<div class="hero"{'' if img else ' style="grid-template-columns:1fr"'}><div><h1>{e(h1)}</h1><p class="ld">{e(lead)}</p><a class="bt" href="{b}" rel="nofollow">Chamar no WhatsApp</a><p class="sb">Atendimento 24 horas. Você sabe o preço antes.</p></div>{f'<div><img src="{img}" width="900" height="506" alt="{e(S[srv][0])}: profissional atendendo" fetchpriority="high"><p class="cap">Imagem ilustrativa</p></div>' if img else ''}</div></div>
{corpo}{fq}
<div class="w"><div class="fim"><h2>{e("Conte o que aconteceu" if srv!="cacamba" else "Peça a sua caçamba")}</h2><p>{e("Mande o bairro e uma foto, se puder. A central responde com a previsão de preço." if srv!="cacamba" else "Mande o bairro, o dia e o que vai jogar fora. A central responde com o valor.")}</p><a class="bt" href="{b}" rel="nofollow">Chamar no WhatsApp</a></div></div></main>
<footer><div class="w"><p>URGI Serviços, RVC VENDAS LTDA, CNPJ 66.927.529/0001-63</p><p>Guarulhos, Arujá, Itaquaquecetuba e Mogi das Cruzes</p><p><a href="/politicas/">Políticas</a></p></div></footer>
<div class="fx"><a class="bt" href="{b}" rel="nofollow">Chamar no WhatsApp</a></div></body></html>'''
    d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(h); PG.append((url,title,desc))
def sec(t,x): return f'<section><div class="w"><h2>{e(t)}</h2>{x}</div></section>'
def lista(l): return '<ul class="ls">'+''.join(f'<li><a href="/servicos/{s}/">{e(n)}</a></li>' for s,n in l)+'</ul>'
def passos(srv):
    if srv=='cacamba': x=[('Conte o que precisa','Bairro, dia e tipo de material.'),('Pague antes da entrega','Um valor só, com entrega, retirada e descarte, por Pix ou cartão.'),('Receba a caçamba','Encha até a borda e avise quando for para retirar.')]
    else: x=[('Conte o que aconteceu','Foto ou vídeo ajuda a acertar o preço.'),('Receba a previsão','E o nome e a foto do profissional antes da visita.'),('Pague para a URGI','Pix ou cartão, com garantia de 90 dias por escrito.')]
    return sec('Como a URGI atende','<div class="ps">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in x)+'</div>')
def hubslug(srv,c='guarulhos'): return f'{srv}-{c}'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
PR={s:[p for p in P if p[1]==s] for s in S}
def pslug(p): return p[0] if 'guarulhos' in p[0] or 'Guarulhos' not in p[2] else p[0]+'-guarulhos'
for srv,(nome,tit,lead,msg) in S.items():
    for c,cn in C.items():
        g=c=='guarulhos'; h1=tit if g else (f'{nome} 24 horas em {cn}' if srv not in('cacamba','dedetizacao') else (f'Aluguel de caçamba de entulho em {cn}' if srv=='cacamba' else f'Dedetização em {cn}'))
        quanto=[p for p in PR[srv] if p[0].startswith('quanto')][0]
        # cidades nao repetem o FAQ do hub: cada uma pega perguntas de problemas diferentes
        k=list(C).index(c); src=[p for p in PR[srv] if not p[0].startswith('quanto')]
        fq=[src[(k*2)%7][6][0],src[(k*2+1)%7][6][1]]+([quanto[6][0]] if g else [])
        corpo=sec(f'{nome} em {cn}: o que muda na sua região',f'<p>{e(L[srv,c])}</p><p><b>Bairros atendidos:</b> {e(B[c])}. Não achou o seu? Pergunte no WhatsApp.</p>')
        corpo+=sec('Qual é o seu caso?',lista([(pslug(p),p[2]) for p in PR[srv]]))+passos(srv)
        corpo2=sec(f'{nome} em outras cidades',lista([(hubslug(srv,d),f'{nome} em {dn}') for d,dn in C.items() if d!=c]))
        title=h1+' | URGI'; desc=(f'{nome} em {cn}. '+lead)[:155].rsplit(' ',1)[0].rstrip(',.:')+'.' if len(f'{nome} em {cn}. '+lead)>155 else f'{nome} em {cn}. '+lead
        page(hubslug(srv,c),srv,h1,title,desc,lead,f'{msg} em {cn}',corpo+corpo2,fq,[('Serviços',BASE)])
    for p in PR[srv]:
        slug,_,h1,lead,ag,res,fq=p
        corpo='<div class="w"><div class="ag"><h2>'+('Antes de fechar' if slug.startswith('quanto') else 'Antes de chamar' if srv=='cacamba' or slug in('transporte-de-veiculo','desentupidora-para-condominio','chaveiro-para-empresa','dedetizacao-para-comercio','trocar-fechadura') else 'O que fazer agora')+'</h2><ol>'+''.join(f'<li>{e(x)}</li>' for x in ag)+'</ol></div></div>'
        corpo+=sec('Como funciona na URGI' if slug.startswith('quanto') else 'Como é resolvido',f'<p>{e(res)}</p>')+passos(srv)
        i=PR[srv].index(p); viz=[PR[srv][(i+j)%len(PR[srv])] for j in(1,2,3)]
        rel=sec('Veja também',lista([(hubslug(srv),S[srv][1])]+[(pslug(q),q[2]) for q in viz]))
        d=lead if len(lead)<=155 else lead[:155].rsplit(' ',1)[0].rstrip(',.:;')+'...'
        t=h1+' | URGI'; t=t if len(t)<=65 else h1
        page(pslug(p),srv,h1,t,d,lead,'Oi! Meu caso: '+h1.replace(' em Guarulhos','').rstrip('?'),corpo+rel,fq,[('Serviços',BASE),(S[srv][0],BASE+hubslug(srv)+'/')])
# indice
corpo=''.join(sec(S[s][0],lista([(hubslug(s,c),f'{S[s][0]} em {cn}') for c,cn in C.items()]+[(pslug(p),p[2]) for p in PR[s]])) for s in('borracheiro','chaveiro','guincho','cacamba','desentupidora','dedetizacao'))
page('',None,'Qual é a sua urgência?','Serviços de urgência em Guarulhos e região | URGI','Borracheiro, chaveiro, guincho, caçamba, desentupidora e dedetização em Guarulhos, Arujá, Itaquaquecetuba e Mogi das Cruzes. Atendimento 24 horas.','Ache o seu problema na lista ou conte direto no WhatsApp. A URGI atende Guarulhos, Arujá, Itaquaquecetuba e Mogi das Cruzes.','Oi! Preciso de um serviço',corpo,[],[])
shutil.copy('/home/claude/seo/archivo.woff2',OUT+'/archivo.woff2')
open(OUT+'/p.css','w').write(CSS)
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{HOJE}</lastmod></url>\n' for u,_,_ in PG)+'</urlset>\n')
open(ROOT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://app.urgi.com.br/sitemap.xml\n')
print(len(PG)); assert len({u for u,_,_ in PG})==len(PG) and len({t for _,t,_ in PG})==len(PG) and len({d for *_,d in PG})==len(PG)
print([t for _,t,_ in PG if len(t)>65])
