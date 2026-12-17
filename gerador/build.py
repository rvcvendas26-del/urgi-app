import os,json,html,shutil,datetime,urllib.parse as U
from dados import *
from dados2 import K,X
ROOT='/home/claude/urgi-app'; OUT=ROOT+'/servicos'; BASE='https://app.urgi.com.br/servicos/'
WA='5511918313755'; HOJE=datetime.date.today().isoformat()
e=html.escape
IMG={'desentupidora':'desentupidora','chaveiro':'chaveiro','borracheiro':'borracheiro','guincho':'guincho','cacamba':'cacamba','dedetizacao':'dedetizacao'}
def wa(msg): return f'https://wa.me/{WA}?text='+U.quote(msg)
PG=[]
ZAP='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.200-1.200l-.3-.2-3.100.8.8-3-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.300-.4.700-1.300.1-.2 0-.3 0-.5l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.300-.8.800-1 1.700-.8 2.700.3 1.400 1.100 2.600 2.200 3.700 1.700 1.700 3.300 2.200 4.400 2.400 1 .2 1.900-.1 2.400-.7.300-.4.500-.9.400-1.300 0-.2-.2-.3-.8-.6z"/></svg>'
def bt(url,txt,c='bt'): return f'<a class="{c}" href="{e(url)}" rel="nofollow noopener">{ZAP}{txt}</a>'
def det(q,h,o=False): return f'<details{" open" if o else ""}><summary>{e(q)}</summary>{h}</details>'
def par(x): return f'<p>{e(x)}</p>'
def page(slug,srv,nomeh1,linhas,title,desc,sub,cidade,caso,dets,faq,links,trilha,tit_links='Outro problema?'):
    url=BASE+(slug+'/' if slug else ''); x=X[srv] if srv else None
    msg=f'Olá! {caso}' ; b=wa(msg); img=f'/site/img/{IMG[srv]}.webp' if srv else None
    cb=srv=='cacamba'
    ld=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(trilha+[(nomeh1,url)])]}]
    prov={"@type":"Organization","name":"URGI Serviços","legalName":"RVC VENDAS LTDA","url":"https://urgi.com.br/","logo":"https://app.urgi.com.br/site/perfil/logo.jpg","email":"urgiservicos@gmail.com"}
    ld.append({"@type":"Service","name":S[srv][0],"serviceType":S[srv][0],"url":url,"image":"https://app.urgi.com.br"+img,"description":desc,"areaServed":[{"@type":"City","name":c} for c in C.values()],"hoursAvailable":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"},"provider":prov} if srv else prov)
    if faq: ld.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    l1,l2,(f1,f2)=linhas
    h1=f'<h1><span class="l"><span>{e(l1)}</span></span>'+(f'<span class="l"><span class="ol">{e(l2)}</span></span>' if l2 else '')+f'<span class="l"><span>{e(f1)} <span class="it">{e(f2)}</span></span></span></h1>'
    emp=x['emp'] if x else 'Serviços de urgência'
    foto='' if not srv else f'<div class="ft"><img src="{img}" width="900" height="506" alt="{e(emp)} da URGI em atendimento" fetchpriority="high"><span class="il">Imagem ilustrativa</span><div class="tk"><span class="d"></span><div><b>{"Entrega, retirada e descarte" if cb else "Técnico conferido pela URGI"}</b><small>{"Tudo em um valor só" if cb else "Você recebe o nome e a foto antes da visita"}</small></div></div></div>'
    sts=[('24h','para chamar, todos os dias'),('1 valor','com retirada e descarte') if cb else ('90 dias','de garantia por escrito'),('4 cidades','Guarulhos, Arujá, Itaquá e Mogi')]
    corpo=''
    if x:
        corpo+=f'<section class="sec" style="padding-top:10px"><div class="w"><div class="pk rv"><h2>{e(x["perg"])}</h2><p>Toque e a conversa já abre com o seu caso escrito.</p><div class="op">'+''.join(f'<a href="{e(wa(msg+" "+o+"."))}" rel="nofollow noopener">{e(o)}<i>{ZAP}</i></a>' for o in x['op'])+'</div></div></div></section>'
        E4=[('Você chama','Com foto e bairro'),('Recebe o valor','Nada começa sem você aprovar'),('A caçamba chega','No dia combinado') if cb else ('O técnico vai até você','Com nome e foto no seu link'),('Retirada e descarte','Já incluídos no valor') if cb else ('Resolvido','Com garantia por escrito')]
        corpo+='<section class="stg rv"><div><h2>Chamou, <span class="it">'+('chegou.' if cb else 'resolveu.')+'</span></h2>'+''.join(f'<div class="ev"><i>{i+1}</i><div><b>{a}</b><small>{t}</small></div></div>' for i,(a,t) in enumerate(E4))+'</div><div class="ph"><div class="h"><span class="av">U</span><span>URGI Serviços<br><small>Conversa ilustrativa</small></span></div><div class="ch">'+''.join(f'<div class="bu {w}">{t}</div>' for w,t in x['chat'])+'</div></div></section>'
        T3=[('Você sabe o preço antes','O valor final só vale com a sua aprovação.'),('Paga para a URGI','Pix ou cartão, com CNPJ e comprovante. Nada na mão de desconhecido.'),('Sem taxa surpresa','Entrega, retirada e descarte já estão no valor.') if cb else ('Garantia de 90 dias','Voltou o problema? Chame o mesmo número e o técnico volta.')]
        corpo+='<section class="sec"><div class="w tr">'+''.join(f'<div class="rv"><b>{a}</b><p>{t}</p></div>' for a,t in T3)+'</div></section>'
        tk=''.join(f'<span>{e(v["hub"])}</span><span>/</span>' for v in X.values())
        corpo+=f'<div class="tick" aria-hidden="true"><div>{tk*4}</div></div>'
        corpo+=f'<section class="sec"><div class="w mais"><div class="rv"><h2>Quer saber <span class="it">mais?</span></h2></div><div class="rv">{dets}'+''.join(det(q,par(a)) for q,a in faq)+'</div></div></section>'
    corpo+=''.join(f'<section class="sec" style="padding-top:{"0" if x else "34px"}"><div class="w rv"><h2 style="font-size:clamp(26px,3.4vw,44px)">{e(t)}</h2><div class="lk">'+''.join(f'<a href="/servicos/{s}/">{e(n)}</a>' for s,n in L_)+'</div></div></section>' for t,L_ in links)
    h=f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#f4f6fb">
<meta property="og:type" content="website"><meta property="og:site_name" content="URGI Serviços"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://app.urgi.com.br{img or '/site/perfil/capa.jpg'}">
<link rel="icon" href="/icon-192.png"><link rel="preload" href="/servicos/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/servicos/p.css?v={V}"><script>document.documentElement.className='js'</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("</","<\\/")}</script></head><body>
<nav class="nav"><a class="logo" href="https://urgi.com.br/">URGI<i>.</i></a><ul><li><a href="/servicos/">Serviços</a></li><li><a href="https://urgi.com.br/">Conheça a URGI</a></li></ul>{bt(b,"Chamar")}</nav>
<main><header class="hero"><div class="w"><div class="hg"{"" if srv else " style='grid-template-columns:1fr'"}><div><p class="live">{e(emp)}, 24 horas</p>{h1}<p class="sub">{e(sub)}</p>{bt(b,"Chamar no WhatsApp","bt big")}<p class="ob">{e("Diga o bairro e o dia. Você recebe o valor na conversa." if cb else "Mande uma foto. Você recebe a previsão de preço na conversa.")}</p></div>{foto}</div>
<div class="st">{"".join(f"<div><b>{a}</b>{t}</div>" for a,t in sts)}</div></div></header>
{corpo}
<section class="fim"><div class="w rv"><h2>{e("Precisa agora?")}<br><span class="it">Chama a Urgi.</span></h2>{bt(b,"Chamar no WhatsApp","bt big")}</div></section></main>
<footer><div class="w"><a class="logo" href="https://urgi.com.br/">URGI<i>.</i></a><p>RVC VENDAS LTDA<br>CNPJ 66.927.529/0001-63</p><p>Guarulhos, Arujá,<br>Itaquaquecetuba e Mogi das Cruzes</p><p><a href="/servicos/">Todos os serviços</a><br><a href="/politicas/">Privacidade e termos</a></p></div></footer>
<div class="fx">{bt(b,"Chamar no WhatsApp")}</div><script src="/servicos/p.js?v={V}" defer></script></body></html>'''
    d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(h); PG.append((url,title,desc))
def hubslug(srv,c='guarulhos'): return f'{srv}-{c}'
def corta(t,n=155): return t if len(t)<=n else t[:n].rsplit(' ',1)[0].rstrip(',.:;')+'...'
V='5'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
PR={s:[p for p in P if p[1]==s] for s in S}
def pslug(p): return p[0] if 'guarulhos' in p[0] or 'Guarulhos' not in p[2] else p[0]+'-guarulhos'
for srv,(nome,tit,lead,msg) in S.items():
    x=X[srv]
    for c,cn in C.items():
        quanto=[p for p in PR[srv] if p[0].startswith('quanto')][0]
        k=list(C).index(c); src=[p for p in PR[srv] if not p[0].startswith('quanto')]
        fq=[src[(k*2)%7][6][0],src[(k*2+1)%7][6][1]]+([quanto[6][0]] if c=='guarulhos' else [])
        dets=det(f'{nome} em {cn}: como atendemos',par(L[srv,c]),True)+det('Bairros atendidos',par(B[c]+'. Não achou o seu? Pergunte no WhatsApp.'))
        links=[('Qual é o seu caso?',[(pslug(p),K[p[0]]) for p in PR[srv]]),('Outras cidades',[(hubslug(srv,d),f'{nome} em {dn}') for d,dn in C.items() if d!=c])]
        title=f'{x["hub"]} em {cn}: chame no WhatsApp | URGI'
        desc=corta(f'{x["emp"]} em {cn}, com atendimento 24 horas. {lead} Chame no WhatsApp e receba o valor antes.')
        page(hubslug(srv,c),srv,f'{nome} em {cn}',(x['hub'],f'em {cn}?' if len(cn)<11 else f'em {"Itaquá" if c.startswith("ita") else "Mogi"}?',x['fim']),title,desc,x['sub'],cn,f'{msg} em {cn}.',dets,fq,links,[('Serviços',BASE)])
    for p in PR[srv]:
        slug,_,h1a,lead,ag,res,fq=p; pr=slug.startswith('quanto')
        dets=det('O valor muda com o quê?' if pr else 'O que pode ser',par(lead),True)+det('Antes de fechar' if pr else 'Enquanto espera','<ol>'+''.join(f'<li>{e(z)}</li>' for z in ag)+'</ol>')+det('Como funciona na URGI' if pr else 'Como resolvemos',par(res))
        viz=[q for q in PR[srv] if q is not p]
        links=[('Outro problema?',[(hubslug(srv),f'{x["hub"]} em Guarulhos')]+[(pslug(q),K[q[0]]) for q in viz])]
        g='' if 'Dutra' in K[slug] else ' em Guarulhos'
        fim=('Receba no','WhatsApp.') if pr or slug=='tamanho-de-cacamba' else ('Dá para','salvar.') if slug=='xx' else x['fim']
        t=f'{K[slug]}{g}? {x["hub"]} | URGI'
        if pr: t=f'{K[slug]}{g}: receba no WhatsApp | URGI'
        desc=corta(f'{K[slug]}{g}? A URGI é uma empresa que vai até você, 24 horas. Chame no WhatsApp, mande uma foto e receba o valor antes.' if srv!='cacamba' else f'{K[slug]}{g}? A URGI entrega, retira e descarta em um valor só. Chame no WhatsApp e receba o valor antes.')
        if pr: desc=corta(f'{K[slug]}{g}: mande uma foto no WhatsApp e receba a previsão antes da visita. A URGI atende 24 horas, com Pix, cartão e CNPJ.')
        if slug=='quanto-custa-cacamba': desc=f'{K[slug]}{g}: valor único com entrega, retirada e descarte. Chame a URGI no WhatsApp e receba o valor antes.'
        page(pslug(p),srv,h1a,(K[slug],'em Guarulhos?' if g else 'ou na Ayrton?',fim),t,desc,x['sub'],'Guarulhos',f'{msg} em Guarulhos. Meu caso: {K[slug].lower()}.' if g else f'{msg}. Meu caso: carro quebrou na rodovia.',dets,fq,links,[('Serviços',BASE),(S[srv][0],BASE+hubslug(srv)+'/')])
ORD=('borracheiro','chaveiro','guincho','cacamba','desentupidora','dedetizacao')
page('',None,'Serviços de urgência em Guarulhos',('Deu problema','em Guarulhos?',('Chama a','Urgi.')),'Serviços de urgência em Guarulhos, 24 horas | URGI','A URGI é uma empresa de serviços de urgência: borracheiro, chaveiro, guincho, caçamba, desentupidora e dedetização. Chame no WhatsApp.','Borracheiro, chaveiro, guincho, caçamba, desentupidora e dedetização. Um número só para resolver.','Guarulhos','Preciso de um serviço.','',[],[(X[s]['hub'],[(hubslug(s,c),cn) for c,cn in C.items()]+[(pslug(p),K[p[0]]) for p in PR[s]]) for s in ORD],[])
for f in('archivo.woff2','p.css','p.js','serif.woff2'): shutil.copy('/home/claude/seo/'+f,OUT+'/'+f)
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{HOJE}</lastmod></url>\n' for u,_,_ in PG)+'</urlset>\n')
open(ROOT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://app.urgi.com.br/sitemap.xml\n')
print(len(PG)); assert len({u for u,_,_ in PG})==len(PG) and len({t for _,t,_ in PG})==len(PG) and len({d for *_,d in PG})==len(PG)
print([t for _,t,_ in PG if len(t)>65])
