import os,json,html,shutil,datetime,math,zlib,urllib.parse as U
from dados import *
from dados2 import K,X
from lugares import LUG,T
AQUI=os.path.dirname(os.path.abspath(__file__)); ROOT=os.environ.get('RAIZ') or os.path.dirname(AQUI); OUT=ROOT+'/servicos'; BASE='https://app.urgi.com.br/servicos/'
WA='5511918313755'; HOJE=os.environ.get('HOJE') or (datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=3)).date().isoformat(); BASE_DIA='2026-12-17'
e=html.escape
IMG={'desentupidora':'desentupidora','chaveiro':'chaveiro','borracheiro':'borracheiro','guincho':'guincho','cacamba':'cacamba','dedetizacao':'dedetizacao'}
def wa(msg): return f'https://wa.me/{WA}?text='+U.quote(msg)
PG=[]
ZAP='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.200-1.200l-.3-.2-3.100.8.8-3-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.300-.4.700-1.300.1-.2 0-.3 0-.5l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.300-.8.800-1 1.700-.8 2.700.3 1.400 1.100 2.600 2.200 3.700 1.700 1.700 3.300 2.200 4.400 2.400 1 .2 1.900-.1 2.400-.7.300-.4.500-.9.400-1.300 0-.2-.2-.3-.8-.6z"/></svg>'
def bt(url,txt,c='bt'): return f'<a class="{c}" href="{e(url)}" rel="nofollow noopener">{ZAP}{txt}</a>'
def det(q,h,o=False): return f'<details{" open" if o else ""}><summary>{e(q)}</summary>{h}</details>'
def par(x): return f'<p>{e(x)}</p>'
def page(slug,srv,nomeh1,linhas,title,desc,sub,cidade,caso,dets,faq,links,trilha,extra='',area=None,dia=BASE_DIA):
    url=BASE+(slug+'/' if slug else ''); x=X[srv] if srv else None
    msg=f'Olá! {caso}' ; b=wa(msg); img=f'/site/img/{IMG[srv]}.webp' if srv else None
    cb=srv=='cacamba'
    ld=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(trilha+[(nomeh1,url)])]}]
    prov={"@type":"Organization","name":"URGI Serviços","legalName":"RVC VENDAS LTDA","url":"https://urgi.com.br/","logo":"https://app.urgi.com.br/site/perfil/logo.jpg","email":"urgiservicos@gmail.com"}
    ld.append({"@type":"Service","name":S[srv][0],"serviceType":S[srv][0],"url":url,"image":"https://app.urgi.com.br"+img,"description":desc,"areaServed":[{"@type":"Place","name":area}] if area else [{"@type":"City","name":"Guarulhos"},{"@type":"AdministrativeArea","name":"Região Metropolitana de São Paulo"}],"hoursAvailable":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"},"provider":prov} if srv else prov)
    if faq: ld.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    l1,l2,(f1,f2)=linhas
    h1=f'<h1><span class="l"><span>{e(l1)}</span></span>'+(f'<span class="l"><span class="ol">{e(l2)}</span></span>' if l2 else '')+f'<span class="l"><span>{e(f1)} <span class="it">{e(f2)}</span></span></span></h1>'
    emp=x['emp'] if x else 'Serviços de urgência'
    foto='' if not srv else f'<div class="ft"><img src="{img}" width="900" height="506" alt="{e(emp)} da URGI em atendimento" fetchpriority="high"><span class="il">Imagem ilustrativa</span><div class="tk"><span class="d"></span><div><b>{"Entrega, retirada e descarte" if cb else "Técnico conferido pela URGI"}</b><small>{"Tudo em um valor só" if cb else "Você recebe o nome e a foto antes da visita"}</small></div></div></div>'
    sts=[('24h','para chamar, todos os dias'),('1 valor','com retirada e descarte') if cb else ('90 dias','de garantia por escrito'),('Grande SP','e toda Guarulhos')]
    corpo=''
    if x:
        corpo+=f'<section class="sec" style="padding-top:10px"><div class="w"><div class="pk rv"><h2>{e(x["perg"])}</h2><p>Toque e a conversa já abre com o seu caso escrito.</p><div class="op">'+''.join(f'<a href="{e(wa(msg+" "+o+"."))}" rel="nofollow noopener">{e(o)}<i>{ZAP}</i></a>' for o in x['op'])+'</div></div></div></section>'
        E4=[('Você chama','Com foto e bairro'),('Recebe o valor','Nada começa sem você aprovar'),('A caçamba chega','No dia combinado') if cb else ('O técnico vai até você','Com nome e foto no seu link'),('Retirada e descarte','Já incluídos no valor') if cb else ('Resolvido','Com garantia por escrito')]
        corpo+='<section class="stg rv"><div><h2>Chamou, <span class="it">'+('chegou.' if cb else 'resolveu.')+'</span></h2>'+''.join(f'<div class="ev"><i>{i+1}</i><div><b>{a}</b><small>{t}</small></div></div>' for i,(a,t) in enumerate(E4))+'</div><div class="ph"><div class="h"><span class="av">U</span><span>URGI Serviços<br><small>Conversa ilustrativa</small></span></div><div class="ch">'+''.join(f'<div class="bu {w}">{t}</div>' for w,t in [(w,t if not area or cidade=='Guarulhos' else t.replace('Cumbica',cidade).replace('Vila Galvão',cidade).replace('Taboão',cidade).replace('Estou no Macedo','Estou aqui: '+cidade).replace('Gopoúva',cidade).replace('Picanço',cidade)) for w,t in x['chat']])+'</div></div></section>'
        T3=[('Você sabe o preço antes','O valor final só vale com a sua aprovação.'),('Paga para a URGI','Pix ou cartão, com CNPJ e comprovante. Nada na mão de desconhecido.'),('Sem taxa surpresa','Entrega, retirada e descarte já estão no valor.') if cb else ('Garantia de 90 dias','Voltou o problema? Chame o mesmo número e o técnico volta.')]
        corpo+='<section class="sec"><div class="w tr">'+''.join(f'<div class="rv"><b>{a}</b><p>{t}</p></div>' for a,t in T3)+'</div></section>'
        tk=''.join(f'<span>{e(v["hub"])}</span><span>/</span>' for v in X.values())
        corpo+=f'<div class="tick" aria-hidden="true"><div>{tk*4}</div></div>'
        corpo+=extra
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
<footer><div class="w"><a class="logo" href="https://urgi.com.br/">URGI<i>.</i></a><p>RVC VENDAS LTDA<br>CNPJ 66.927.529/0001-63</p><p>Toda Guarulhos<br>e Grande São Paulo</p><p><a href="/servicos/">Todos os serviços</a><br><a href="/politicas/">Privacidade e termos</a></p></div></footer>
<div class="fx">{bt(b,"Chamar no WhatsApp")}</div><script src="/servicos/p.js?v={V}" defer></script></body></html>'''
    d=f'{OUT}/{slug}'; os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(h); PG.append((url,title,desc,dia))
def hubslug(srv,c='guarulhos'): return f'{srv}-{c}'
def corta(t,n=155): return t if len(t)<=n else t[:n].rsplit(' ',1)[0].rstrip(',.:;')+'...'
V='8'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
PR={s:[p for p in P if p[1]==s] for s in S}
def pslug(p): return p[0] if 'guarulhos' in p[0] or 'Guarulhos' not in p[2] else p[0]+'-guarulhos'
# ---------- palavras de busca (pedido do Marcos 19/12): o bairro em destaque e as frases que o cliente digita no Google
KW={'desentupidora':['Desentupidora perto de mim','Empresa de desentupimento','Desentupidora 24 horas','Desentupir pia, vaso e esgoto'],
'dedetizacao':['Dedetizadora perto de mim','Empresa de dedetização','Dedetização de baratas e ratos','Controle de pragas'],
'chaveiro':['Chaveiro perto de mim','Chaveiro 24 horas','Chaveiro automotivo','Abrir porta trancada'],
'borracheiro':['Borracheiro perto de mim','Borracheiro móvel 24 horas','Socorro de pneu','Troca de pneu na rua'],
'guincho':['Guincho perto de mim','Guincho 24 horas','Reboque de carro','Guincho para moto'],
'cacamba':['Caçamba de entulho perto de mim','Aluguel de caçamba','Caçamba para reforma','Retirada de entulho']}
KWT={'desentupidora':['Mandamos o desentupidor que está mais perto de você {em}. Pia, vaso, ralo, caixa de gordura e esgoto.','Somos uma empresa: você paga para a URGI, com CNPJ, comprovante e garantia de 90 dias.','Entupiu de madrugada ou no domingo? Chame a qualquer hora {em}.'],
'dedetizacao':['Mandamos a dedetizadora que atende mais perto de você {em}, para casa, apartamento ou comércio.','Somos uma empresa: o controle é feito por empresa com licença sanitária, com comprovante.','Barata, rato, cupim, formiga e escorpião {em}. Você recebe o orçamento antes.'],
'chaveiro':['Mandamos o chaveiro que está mais perto de você {em}, para porta, portão ou carro.','Somos uma empresa: você sabe quem vai, com nome e foto, e paga para a URGI com comprovante.','Trancado para fora de madrugada {em}? Chame a qualquer hora.'],
'borracheiro':['Mandamos o borracheiro que está mais perto de você {em}. Ele vai até o carro, a moto ou o caminhão.','Somos uma empresa: você recebe o valor antes e paga para a URGI, com comprovante.','Pneu furado na rua {em}, com ou sem estepe? Chame a qualquer hora.'],
'guincho':['Mandamos o guincho que está mais perto de você {em}, para levar o carro ou a moto aonde precisar.','Somos uma empresa: o valor é combinado antes e o pagamento vai para a URGI, com comprovante.','Carro parou {em} de madrugada? Chame a qualquer hora.'],
'cacamba':['Entregamos a caçamba {em} no dia combinado, com retirada e descarte no mesmo valor.','Somos uma empresa: você paga para a URGI, com CNPJ e comprovante.','Reforma, obra, terra ou limpeza {em}. Você recebe o valor antes.']}
def kwsec(srv,em):
    k=KW[srv]; t=KWT[srv]
    return (f'<section class="sec"><div class="w"><div class="rv"><h2>{e(k[0])} <span class="it">{e(em)}</span></h2><p class="sub" style="margin-top:10px">{e(t[0].format(em=em))}</p></div>'
      f'<div class="tr" style="margin-top:22px">'+''.join(f'<div class="rv"><h3 style="font-size:clamp(20px,2.2vw,28px);font-weight:850;text-transform:uppercase;line-height:1.1;margin-bottom:10px">{e(k[i])} {e(em)}</h3><p>{e(t[i if i<3 else 2].format(em=em))}</p></div>' for i in (1,2,3))+'</div></div></section>')
# ---------- fila de lugares: publica N por dia (ritmo.json)
GEO=json.load(open(AQUI+'/geo.json')); RIT=json.load(open(AQUI+'/ritmo.json'))
def h(t): return zlib.crc32(t.encode())
def km(a,b): return math.hypot((a[0]-b[0])*110.6,(a[1]-b[1])*101.9)
G0=GEO['guarulhos']
PT=[dict(x,g=GEO[x['s']]) for x in LUG]+[dict(n=cn,p='em',s=c,g=GEO[c],f='b',t='',ref='',z='') for c,cn in C.items()]
for x in PT: x['viz']=sorted((y for y in PT if y['s']!=x['s'] and not(x['s']=='sao-paulo' and y['f']!='c') and y['s']!='sao-paulo'),key=lambda y:km(x['g'],y['g']))[:9]
PRI=["centro-guarulhos", "macedo-guarulhos", "maia-guarulhos", "paraventi-guarulhos", "porto-da-igreja-guarulhos", "vila-augusta-guarulhos", "gopouva-guarulhos", "cumbica-guarulhos", "pimentas-guarulhos", "bonsucesso-guarulhos", "taboao-guarulhos", "sao-joao-guarulhos", "vila-galvao-guarulhos", "presidente-dutra-guarulhos", "cabucu-guarulhos", "picanco-guarulhos", "cecap-guarulhos", "cocaia-guarulhos"]  # ordem fixa: nunca tirar quem ja saiu
FILA=[(x,s) for x in sorted(PT[:len(LUG)],key=lambda x:(PRI.index(x['s']) if x['s'] in PRI else 999,x['f']!='g',km(x['g'],G0))) for s in ('borracheiro','chaveiro','guincho','cacamba','desentupidora','dedetizacao')]
def agenda():
    d0=datetime.date.fromisoformat(RIT[0][0]); hj=datetime.date.fromisoformat(HOJE); n=0; r=[]; d=d0
    while d<=hj and n<len(FILA):
        q=[v for k,v in RIT if k<=d.isoformat()][-1]
        for it in FILA[n:n+q]: r.append((it,d.isoformat()))
        n+=q; d+=datetime.timedelta(days=1)
    return r
PUB=agenda(); NO={f"{s}-{x['s']}" for (x,s),_ in PUB}|{hubslug(s,c) for s in S for c in C}
for srv,(nome,tit,lead,msg) in S.items():
    x=X[srv]
    for c,cn in C.items():
        quanto=[p for p in PR[srv] if p[0].startswith('quanto')][0]
        k=list(C).index(c); src=[p for p in PR[srv] if not p[0].startswith('quanto')]
        fq=[src[(k*2)%7][6][0],src[(k*2+1)%7][6][1]]+([quanto[6][0]] if c=='guarulhos' else [])
        dets=det(f'{nome} em {cn}: como atendemos',par(L[srv,c]),True)+det('Bairros atendidos',par(B[c]+'. Não achou o seu? Pergunte no WhatsApp.'))
        bz=[(f"{srv}-{y['s']}",y['n']) for (y,q),_ in PUB if q==srv and c=='guarulhos' and y['f']=='g']; bc=[(f"{srv}-{y['s']}",y['n']) for (y,q),_ in PUB if q==srv and c=='guarulhos' and y['f']=='c']
        links=[('Qual é o seu caso?',[(pslug(p),K[p[0]]) for p in PR[srv]])]+([(f'{nome} por bairro de Guarulhos',bz)] if bz else [])+([(f'{nome} em outras cidades',bc)] if bc else [])+[('Outras cidades',[(hubslug(srv,d),f'{nome} em {dn}') for d,dn in C.items() if d!=c])]
        title=f'{KW[srv][0]} em {cn}: 24h no WhatsApp | URGI'
        desc=corta(f'{x["emp"]} em {cn}, com atendimento 24 horas. {lead} Chame no WhatsApp e receba o valor antes.')
        page(hubslug(srv,c),srv,f'{nome} em {cn}',(x['hub'],f'em {cn}?' if len(cn)<11 else f'em {"Itaquá" if c.startswith("ita") else "Mogi"}?',x['fim']),title,desc,x['sub'],cn,f'{msg} em {cn}.',dets,fq,links,[('Serviços',BASE)],kwsec(srv,'em '+cn))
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
def radar(x):
    v=x['viz'][:8]; R=max(km(x['g'],y['g']) for y in v) or 1; o=[]; box=[(250,188,350,232)]
    for y in v:
        dx=(y['g'][1]-x['g'][1])*101.9/R; dy=-(y['g'][0]-x['g'][0])*110.6/R
        px=300+dx*205; py=200+dy*150; w=len(y['n'])*7.4; ax='start' if px<600-w-24 else 'end'; tx=px+11 if ax=='start' else px-11
        bx=(tx if ax=='start' else tx-w,py-11,tx+w if ax=='start' else tx,py+11)
        if any(bx[0]<b[2] and bx[2]>b[0] and bx[1]<b[3] and bx[3]>b[1] for b in box): continue
        box.append(bx); box.append((px-9,py-9,px+9,py+9)); o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="5" fill="#7C93FF"/><text x="{tx:.0f}" y="{py+5:.0f}" text-anchor="{ax}">{e(y["n"])}</text>')
    an=''.join(f'<ellipse cx="300" cy="200" rx="{205*k/3:.0f}" ry="{150*k/3:.0f}" fill="none" stroke="rgba(124,147,255,.28)"/>' for k in(1,2,3))
    L=len(x['n'])*11+30
    return f'<svg class="rd" viewBox="0 0 600 400" role="img" aria-label="{e(x["n"])} e os vizinhos atendidos">{an}<g class="vr"><path d="M300 200L505 200A205 150 0 0 0 445 94z" fill="rgba(124,147,255,.22)"/></g>{"".join(o)}<circle class="po" cx="300" cy="200" r="12" fill="#FF6A1F"/><circle cx="300" cy="200" r="8" fill="#FF6A1F" stroke="#fff" stroke-width="3"/><g><rect x="{300-L/2:.0f}" y="214" width="{L:.0f}" height="28" rx="14" fill="#fff"/><text x="300" y="233" text-anchor="middle" style="fill:#0B1433;font-weight:800">{e(x["n"])}</text></g></svg>'

MOD=['{N} fica perto de {r}. ','Quem está {p} {N} conhece bem {r}. ','A referência {p} {N} é {r}. ','{N}: {r}. ']
for (x,srv),dia in PUB:
    X_=X[srv]; nome,tit,lead,msg=S[srv]; slug=f"{srv}-{x['s']}"; H=h(slug); N=x['n']; em=f"{x['p']} {N}"
    sub_l={'c':'','g':', em Guarulhos','s':f", {'no' if x['z']=='Centro' else 'na Zona'} {x['z']} de São Paulo"}[x['f']]
    ref=x['ref']; a=f"Atendemos {em}{sub_l}. As referências por ali são {ref}. "
    viz=[y['n'] for y in x['viz'][:5]]
    src=[p for p in PR[srv] if not p[0].startswith('quanto')]; q=src[H%7]; al=[f for p in PR[srv] for f in p[6]]; k=(H//7)%len(al); fq=[al[k],al[(k+5)%len(al)],al[(k+11)%len(al)]]
    dets=det(f'{nome} {em}: como atendemos',par(a+T[srv][x['t']]),True)+det('Também atendemos em volta',par(', '.join(viz[:-1])+' e '+viz[-1]+'. Toda Guarulhos e a Grande São Paulo estão na nossa área.'))+det(f'{K[q[0]]}? Faça isso enquanto espera' if srv!='cacamba' else f'{K[q[0]]}: antes de pedir','<ol>'+''.join(f'<li>{e(z)}</li>' for z in q[4])+'</ol>')
    out=[(f"{s}-{x['s']}",X[s]['hub']) for s in S if s!=srv and f"{s}-{x['s']}" in NO]
    per=[(f"{srv}-{y['s']}",y['n']) for y in x['viz'] if f"{srv}-{y['s']}" in NO]+[(hubslug(srv),'Guarulhos')]
    per=list(dict.fromkeys(per))
    links=[(f'{nome} perto de você',per)]+([(f'Outros serviços {em}',out)] if out else [])+[('Qual é o seu caso?',[(pslug(p),K[p[0]]) for p in PR[srv]])]
    ext=f'<section class="sec" style="padding-bottom:0"><div class="stg rv zo"><div><h2>{'Entregamos' if srv=='cacamba' else 'Vamos até você'} <span class="it">{e(em)}.</span></h2><p>{e(f"Vizinhos atendidos: {viz[0]}, {viz[1]} e {viz[2]}.")}</p></div>{radar(x)}</div></section>'
    loc=N if x['f']=='c' else f"{N}, {'Guarulhos' if x['f']=='g' else 'São Paulo'}"
    title=f"{KW[srv][0]} {em}{'' if x['f']=='c' else ', Guarulhos' if x['f']=='g' else ', SP'} | 24h URGI"
    desc=corta(f"{X_['emp']} {em}{sub_l}. {lead} Chame no WhatsApp e receba o valor antes.")
    ext=ext+kwsec(srv,em)
    page(slug,srv,f'{nome} {em}',(X_['hub'],f'{em}?',X_['fim']),title,desc,X_['sub'],N,f"{msg} {em}{'' if x['f']=='c' else ', Guarulhos' if x['f']=='g' else ', São Paulo'}.",dets,fq,links,[('Serviços',BASE),(nome,BASE+hubslug(srv)+'/')],ext,loc,dia)
ORD=('borracheiro','chaveiro','guincho','cacamba','desentupidora','dedetizacao')
page('',None,'Serviços de urgência em Guarulhos',('Deu problema','em Guarulhos?',('Chama a','Urgi.')),'Serviços de urgência em Guarulhos, 24 horas | URGI','A URGI é uma empresa de serviços de urgência: borracheiro, chaveiro, guincho, caçamba, desentupidora e dedetização. Chame no WhatsApp.','Borracheiro, chaveiro, guincho, caçamba, desentupidora e dedetização. Um número só para resolver.','Guarulhos','Preciso de um serviço.','',[],[(X[s]['hub'],[(pslug(p),K[p[0]]) for p in PR[s]]+[(hubslug(s,c),cn) for c,cn in C.items()]+[(f"{s}-{x['s']}",x['n']) for (x,q),_ in PUB if q==s]) for s in ORD],[])
for f in('archivo.woff2','p.css','p.js','serif.woff2'): shutil.copy(AQUI+'/'+f,OUT+'/'+f)
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{max(d,'2026-12-19')}</lastmod></url>\n' for u,_,_,d in PG)+'</urlset>\n')
open(ROOT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://app.urgi.com.br/sitemap.xml\n')
U_={p[0] for p in PG}
assert len(U_)==len(PG)==len({p[1] for p in PG})==len({p[2] for p in PG}),'repetido'
NOVAS=[p[0] for p in PG if p[3]==HOJE]
json.dump(NOVAS,open(AQUI+'/novas.json','w'))
print(len(PG),'paginas,',len(NOVAS),'novas hoje, faltam',len(FILA)-len(PUB))
