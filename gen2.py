import re
import json
V1,V2,V3='/_blob/2f20c7127d341b0a536c6cbbc6131d27','/_blob/7a6720d44599cf4be7a76b007c040789','/_blob/b4cb957df22b5c7010a8ed4d18f4fb61'
H1,H2,H3='/_blob/a7e974f36622a0f4f3a51f3932594583','/_blob/33239c69ba616529feb799fd607c9955','/_blob/ca8325a43806886166909dadfadbb556'
INK='#2B211B';MUT='#6B5F57';LINE='#E8DFD3';BG='#FBF8F3';ACC='#B4532A';GRN='#2E6B3F';TINT='#F6EBE1'
SERIF="'Fraunces',Georgia,serif";SANS="'DM Sans',system-ui,sans-serif"
P={'home':'<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
'pin':'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
'cal':'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/>',
'tag':'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>',
'food':'<path d="M6 3v8M10 3v8M6 7h4M8 11v10M17 3c-2 2-2.5 5-2.5 8h2.5v10"/>',
'book':'<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 8h8M8 12h8M8 16h5"/>',
'spark':'<path d="M11 3l1.8 5.2L18 10l-5.2 1.8L11 17l-1.8-5.2L4 10l5.2-1.8z"/><path d="M19 15l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
'mic':'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
'up':'<path d="M12 19V5M5 12l7-7 7 7"/>','x':'<path d="M6 6l12 12M18 6 6 18"/>','back':'<path d="M15 5l-7 7 7 7"/>',
'heart':'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 3-5.5 6.5-5.5s6.5 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18.5 14.8c2 .7 3 2.2 3 5"/>',
'down':'<path d="m6 9 6 6 6-6"/>','check':'<path d="m5 12.5 4.5 4.5L19 7"/>','chev':'<path d="m9 5 7 7-7 7"/>','arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
'party':'<path d="M4 20 9 7l8 8z"/><path d="M14 4v2M19 8h2M17 11l1.5-1.5"/>',
'sliders':'<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>'}
def ic(n,s=20,c='currentColor',w=1.8,fill='none'):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none">{P[n]}</svg>'
def star(): return f'<svg width="13" height="13" viewBox="0 0 24 24" fill="{INK}" aria-hidden="true"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/></svg>'
def page(title,body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap">
<style>
body{{margin:0;font-family:{SANS};color:{INK}}}
a{{text-decoration:none;color:inherit}}
button{{font-family:inherit}}
.sc::-webkit-scrollbar{{display:none}}
</style>
</helmet>
<div style="position:relative;width:390px;height:844px;overflow:hidden;background:{BG};font-family:{SANS};color:{INK};box-sizing:border-box">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def nav(active='Home'):
    items=[('Home','home','x-static'),('Offers','tag','x-static'),('Food','food','x-static'),('Bookings','book','x-static')]
    o=''
    for n,i,h in items:
        a=n==active;c=ACC if a else MUT
        o+=f'<a href="{h}" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;padding-top:10px;color:{c};font-size:11px;font-weight:{600 if a else 500}">{ic(i,22,c,2 if a else 1.7)}<span>{n}</span></a>'
    return f'<nav aria-label="Primary" style="position:absolute;left:0;right:0;bottom:0;height:72px;background:#fff;border-top:1px solid {LINE};display:flex;padding:0 8px 8px;box-sizing:border-box">{o}</nav>'
def chip(t,icn=None,bg=TINT,col=ACC):
    return f'<span style="display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border-radius:999px;background:{bg};color:{col};font-size:13px;font-weight:600;white-space:nowrap">{ic(icn,14,col,2) if icn else ""}{t}</span>'
def btn(t,href,bg=ACC,col='#fff',h=52,extra=''):
    return f'<a href="{href}" style="display:flex;align-items:center;justify-content:center;gap:8px;height:{h}px;border-radius:14px;background:{bg};color:{col};font-size:16px;font-weight:600;{extra}">{t}</a>'
def status(): return f'<div style="height:44px;flex:none"></div>'

# ---------- HOME ----------
def villa(img,name,loc,price,guests):
    return f'''<a href="Search.dc.html" style="flex:none;width:100%;display:block"><div style="position:relative;height:190px;border-radius:16px;overflow:hidden"><img src="{img}" alt="{name}" style="width:100%;height:100%;object-fit:cover;display:block"><div style="position:absolute;top:10px;right:10px;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,.92);display:flex;align-items:center;justify-content:center">{ic('heart',16,INK)}</div></div><div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-top:10px"><div style="min-width:0"><div style="font-family:{SERIF};font-size:18px;font-weight:600">{name}</div><div style="display:flex;align-items:center;gap:6px;font-size:13px;color:{MUT};margin-top:4px"><span style="display:flex;align-items:center;gap:4px;font-weight:600;color:{INK}">{star()}5.0</span><span>·</span><span>{loc} · Up to {guests} guests</span></div></div><div style="text-align:right;flex:none"><div style="font-size:16px;font-weight:700">{price}</div><div style="font-size:12px;color:{MUT};margin-top:2px">per night</div></div></div></a>'''
def hall(img,name,loc,price,guests,w=236):
    return f'''<a href="Results.dc.html" style="flex:none;width:{w}px"><div style="height:160px;border-radius:16px;overflow:hidden"><img src="{img}" alt="{name}" style="width:100%;height:100%;object-fit:cover;display:block"></div><div style="font-family:{SERIF};font-size:18px;font-weight:600;margin-top:10px">{name}</div><div style="font-size:13px;color:{MUT};margin-top:2px">{loc} · Up to {guests} guests</div><div style="font-size:14px;margin-top:6px"><b>{price}</b> <span style="color:{MUT}">for 6 hrs</span></div></a>'''
def sec(title,sub,cards):
    return f'''<section style="margin-top:32px"><div style="padding:0 20px;display:flex;align-items:baseline;justify-content:space-between"><h2 style="margin:0;font-family:{SERIF};font-size:22px;font-weight:600;letter-spacing:-.01em">{title}</h2><a href="Search.dc.html" style="font-size:14px;font-weight:600;color:{ACC}">See all</a></div><div style="padding:0 20px;font-size:14px;color:{MUT};margin-top:2px">{sub}</div><div class="sc" style="display:flex;flex-direction:column;gap:22px;padding:16px 20px 4px;">{cards}</div></section>'''
def field(icn,label,val,ph=False,href='Search.dc.html'):
    return f'''<a href="{href}" style="display:flex;align-items:center;gap:14px;height:64px;padding:0 16px;border:1px solid {LINE};border-radius:14px;background:#fff">{ic(icn,22,ACC)}<span style="display:flex;flex-direction:column;gap:2px"><span style="font-size:12px;font-weight:600;color:{MUT};letter-spacing:.04em;text-transform:uppercase">{label}</span><span style="font-size:16px;font-weight:500;color:{MUT if ph else INK}">{val}</span></span></a>'''
PH={'goa':(V1,1,'50% 50%'),'lonavala':(V2,1.7,'25% 35%'),'alibag':(V3,1.6,'85% 30%'),'coorg':(V1,2.1,'20% 90%'),'karjat':(V2,1.9,'75% 85%'),'mahabaleshwar':(V3,1.8,'25% 75%')}
def scene(k):
    img,sc,o=PH[k]
    return f'<img src="{img}" alt="" style="width:100%;height:100%;object-fit:cover;display:block;transform:scale({sc});transform-origin:{o}">'
def dest(kind,name,sub):
    return f'''<span style="display:block"><span style="display:block;height:128px;border-radius:16px;overflow:hidden;position:relative">{scene(kind)}<span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(43,33,27,0) 40%,rgba(43,33,27,.6) 100%)"></span><span style="position:absolute;left:12px;bottom:10px;right:12px;color:#fff"><span style="display:block;font-family:{SERIF};font-size:20px;font-weight:600;line-height:1.1">{name}</span><span style="display:block;font-size:12px;opacity:.92;margin-top:2px">{sub}</span></span></span></span>'''
dests=f'''<section style="margin-top:32px;padding:0 20px"><div style="display:flex;align-items:baseline;justify-content:space-between"><h2 style="margin:0;font-family:{SERIF};font-size:22px;font-weight:600;letter-spacing:-.01em">Popular destinations</h2><span style="display:flex;align-items:center;gap:2px;font-size:14px;font-weight:600;color:{ACC}">View more{ic('chev',15,ACC,2.2)}</span></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px">{dest('goa','Goa','Beach villas')}{dest('lonavala','Lonavala','Hill-view villas')}{dest('alibag','Alibag','Weekend escapes')}{dest('coorg','Coorg','Estate stays')}{dest('karjat','Karjat','Poolside getaways')}{dest('mahabaleshwar','Mahabaleshwar','Valley views')}</div></section>'''
BODIES={}
home=f'''<div style="position:absolute;top:0;left:0;right:0;height:340px;background:linear-gradient(180deg,{TINT} 0%,{BG} 100%)"></div>
{status()}
<header style="position:relative;display:flex;align-items:center;justify-content:space-between;padding:6px 20px 0;height:64px">
<span style="display:block"><span style="display:block;font-family:{SERIF};font-size:24px;font-weight:600;line-height:1.15">Hi, Aarav</span><span style="display:block;font-size:14px;color:{MUT};font-weight:500;margin-top:2px">Good evening</span></span>
<a href="x-static" aria-label="Profile" style="width:42px;height:42px;border-radius:50%;border:1px solid rgba(180,83,42,.2);background:#fff;display:flex;align-items:center;justify-content:center;color:{ACC};box-shadow:0 2px 8px rgba(43,33,27,.08)">{ic('user',20)}</a></header>
<div class="sc" style="position:absolute;top:108px;bottom:72px;left:0;right:0;overflow-y:auto;padding-bottom:150px">
<section style="padding:16px 20px 0">
<h1 style="margin:0;font-family:{SERIF};font-size:34px;line-height:1.1;font-weight:600;letter-spacing:-.025em">Find a <span style="color:{ACC};font-style:italic">private villa</span> for your next getaway</h1>
<div style="margin-top:20px;padding:14px;background:#fff;border:1px solid {LINE};border-radius:20px;box-shadow:0 8px 24px rgba(43,33,27,.08);display:flex;flex-direction:column;gap:10px">
{field('pin','Where','Search city or area',True)}
{field('cal','When','Add date',True,'x-date')}
{btn(ic('search',20,'#fff',2)+'Search villas','x-find',h=54)}
</div>
</section>
{dests}
</div>
<a href="Assistant.dc.html" aria-label="Ask Spacez Assistant" style="position:absolute;right:16px;bottom:88px;height:52px;padding:0 18px 0 14px;border-radius:999px;background:{INK};color:#fff;display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600;box-shadow:0 8px 20px rgba(43,33,27,.28)">{ic('spark',20,'#F3C9A8',1.8)}Ask AI</a>
{nav('Home')}'''
BODIES['Main']=home
open('c/project/Main.dc.html','w').write(page('Spacez Home',home))

# ---------- SEARCH ----------
def sug(pre,rest,sub,sel=False,icn='pin'):
    bg=TINT if sel else '#fff'
    return f'<div style="display:flex;align-items:center;gap:12px;height:56px;padding:0 12px;border-radius:12px;background:{bg}"><span style="width:36px;height:36px;border-radius:10px;background:{"#fff" if sel else TINT};display:flex;align-items:center;justify-content:center">{ic(icn,18,ACC)}</span><span style="display:flex;flex-direction:column"><span style="font-size:15px;font-weight:600"><span style="color:{ACC}">{pre}</span>{rest}</span><span style="font-size:13px;color:{MUT}">{sub}</span></span></div>'
cells=''
hdr=''.join(f'<span style="text-align:center;font-size:12px;font-weight:600;color:{MUT}">{d}</span>' for d in 'MTWTFSS')
cells+='<span></span>'*4
CALHDR=hdr
for d in range(1,32):
    if d==1: cells+=f'<span style="height:44px;display:flex;align-items:center;justify-content:center"><span style="width:40px;height:40px;border-radius:50%;background:{ACC};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:15px">1</span></span>'
    else: cells+=f'<span style="height:44px;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:500;color:{INK}">{d}</span>'
search=f'''{status()}
<header style="display:flex;align-items:center;justify-content:space-between;padding:0 20px;height:56px">
<a href="Main.dc.html" aria-label="Close" style="width:40px;height:40px;border-radius:50%;border:1px solid {LINE};background:#fff;display:flex;align-items:center;justify-content:center">{ic('x',18)}</a>
<span style="font-family:{SERIF};font-size:20px;font-weight:600">Where &amp; when</span><span style="width:40px"></span></header>
<div style="padding:8px 16px 0;display:flex;flex-direction:column;gap:12px">
<section style="background:#fff;border:1.5px solid {ACC};border-radius:20px;padding:14px 12px 8px;box-shadow:0 8px 24px rgba(43,33,27,.08)">
<div style="display:flex;align-items:center;gap:12px;padding:0 4px 12px"><span style="display:flex;flex-direction:column;flex:1"><span style="font-size:12px;font-weight:600;color:{MUT};letter-spacing:.04em;text-transform:uppercase">Where</span><span style="font-size:18px;font-weight:500;margin-top:2px">Go<span style="display:inline-block;width:2px;height:20px;background:{ACC};vertical-align:middle;margin-left:1px"></span></span></span>{ic('x',18,MUT)}</div>
<div style="height:1px;background:{LINE};margin:0 4px 6px"></div>
{sug('Go','a','India · Private villas',True)}
{sug('Go','karna','Karnataka · Beach villas')}
{sug('Go','nikoppa','Coorg · Estate villas')}
</section>
<section style="background:#fff;border:1px solid {LINE};border-radius:20px;padding:16px 16px 8px">
<div style="display:flex;justify-content:space-between;align-items:center"><span style="display:flex;flex-direction:column"><span style="font-size:12px;font-weight:600;color:{MUT};letter-spacing:.04em;text-transform:uppercase">When</span><span style="font-size:18px;font-weight:500;margin-top:2px">Fri, 1 Jan 2027</span></span><span style="display:flex;gap:8px"><span style="width:36px;height:36px;border-radius:50%;border:1px solid {LINE};display:flex;align-items:center;justify-content:center;color:{MUT}">{ic('back',16)}</span><span style="width:36px;height:36px;border-radius:50%;border:1px solid {LINE};display:flex;align-items:center;justify-content:center">{ic('chev',16)}</span></span></div>
<div style="font-family:{SERIF};font-size:17px;font-weight:600;margin:14px 0 8px">January 2027</div>
<div style="display:grid;grid-template-columns:repeat(7,minmax(0,1fr));row-gap:0">{hdr}{cells}</div>
</section>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:12px 16px 28px;background:#fff;border-top:1px solid {LINE}">
<div style="margin-bottom:10px;text-align:center;font-size:13px;color:{MUT}">Goa · Fri, 1 Jan</div>
{btn('View 18 available villas','Results.dc.html',h=54)}</div>'''
CITIES=[('Goa','North & South Goa','Beach villas'),('Lonavala','Maharashtra','Hill-view villas'),('Alibag','Maharashtra','Weekend escapes'),('Coorg','Karnataka','Estate stays'),('Karjat','Maharashtra','Poolside getaways'),('Mahabaleshwar','Maharashtra','Valley views')]
def crow(n,st,sub):
    return f'<a href="x-pick-{n}" style="display:flex;align-items:center;gap:14px;padding:14px 4px"><span style="flex:1;min-width:0"><span style="display:block;font-size:18px;font-weight:600">{n}</span><span style="display:block;font-size:13px;color:{MUT};margin-top:3px">{st} · {sub}</span></span>{ic("chev",18,MUT,2)}</a>'
search=f'''{status()}
<header style="display:flex;align-items:center;gap:12px;padding:0 20px;height:56px">
<a href="Main.dc.html" aria-label="Back" style="width:40px;height:40px;border-radius:50%;border:1px solid {LINE};background:#fff;display:flex;align-items:center;justify-content:center">{ic('back',18)}</a>
<span style="font-family:{SERIF};font-size:20px;font-weight:600">Select location</span></header>
<div style="padding:8px 20px 0">
<div style="display:flex;align-items:center;gap:10px;height:52px;padding:0 16px;border:1.5px solid {ACC};border-radius:14px;background:#fff">{ic('search',20,ACC,2)}<span style="flex:1;font-size:16px;color:{MUT}">Try "Goa" or "Lonavala"</span></div>
<div style="font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{ACC};margin:28px 0 6px">Popular destinations</div>
{''.join(crow(*c) for c in CITIES)}
</div>'''
BODIES['Search']=search
open('c/project/Search.dc.html','w').write(page('Spacez Select location',search.replace('href="x-pick-','href="#x-pick-')))

# ---------- ASSISTANT ----------
def mini(img,name,loc,price,cap):
    return f'''<a href="x-static" style="display:flex;gap:12px;padding:10px;background:#fff;border:1px solid {LINE};border-radius:16px"><img src="{img}" alt="{name}" style="width:84px;height:84px;border-radius:12px;object-fit:cover;flex:none"><span style="display:flex;flex-direction:column;justify-content:center;gap:2px;min-width:0"><span style="font-family:{SERIF};font-size:16px;font-weight:600">{name}</span><span style="font-size:13px;color:{MUT}">{loc} · Up to {cap} guests</span><span style="font-size:14px;margin-top:4px"><b>{price}</b> <span style="color:{MUT};font-size:13px">night</span> <span style="color:{GRN};font-weight:600;font-size:13px">· Free 1 Jan</span></span></span></a>'''
def hdr(href,title='Spacez Assistant'):
    return f"""<header style="display:flex;align-items:center;gap:12px;padding:0 20px;height:56px"><a href="{href}" aria-label="Back" style="width:40px;height:40px;border-radius:50%;border:1px solid {LINE};background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}">{ic('back',18)}</a><span style="font-family:{SERIF};font-size:20px;font-weight:600">{title}</span></header>"""
def inputbar(ph,live=True):
    return f"""<div style="display:flex;align-items:center;gap:8px;height:52px;padding:0 6px 0 18px;border:1px solid {LINE};border-radius:999px;background:#fff"><span style="flex:1;font-size:15px;color:{MUT}">{ph}</span><a href="{'Chat.dc.html' if live else 'x-static'}" aria-label="Voice input" style="width:40px;height:40px;border-radius:50%;border:1px solid {LINE};background:#fff;color:{INK};display:flex;align-items:center;justify-content:center">{ic('mic',20)}</a><a href="{'Chat.dc.html' if live else 'x-static'}" aria-label="Send" style="width:40px;height:40px;border-radius:50%;background:{ACC};color:#fff;display:flex;align-items:center;justify-content:center">{ic('up',20,'#fff',2.2)}</a></div>"""
def sugg(href,t):
    return f"""<a href="{href}" style="display:flex;align-items:center;gap:12px;padding:16px 16px 16px 18px;background:#fff;border:1px solid {LINE};border-radius:18px"><span style="flex:1;font-size:16px;line-height:1.4;font-weight:500;color:{INK}">{t}<span style="display:block;font-size:13px;line-height:1.3;font-weight:400;color:{MUT};margin-top:3px">Goa · January 1</span></span><span style="flex:none;width:32px;height:32px;border-radius:50%;background:{TINT};display:flex;align-items:center;justify-content:center">{ic('arrow',16,ACC,2.2)}</span></a>"""
assist=f"""{status()}
{hdr('Main.dc.html')}
<div style="position:absolute;top:116px;left:0;right:0;padding:32px 20px 0">
<div style="font-family:{SERIF};font-size:34px;line-height:1.1;font-weight:600;letter-spacing:-.02em">Hi, where are you headed?</div>
<div style="font-size:15px;line-height:1.5;color:{MUT};margin-top:12px">Type or speak. I'll find the villa and date, no filters needed.</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:10px 16px 28px">{inputbar('Ask anything about villas…')}</div>"""
chat=f"""{status()}
{hdr('Main.dc.html')}
<div class="sc" style="position:absolute;top:100px;bottom:92px;left:0;right:0;overflow-y:auto;padding:16px 16px 20px;display:flex;flex-direction:column;gap:14px">
<div style="align-self:flex-end;max-width:84%;background:{ACC};color:#fff;padding:12px 16px;border-radius:18px 18px 4px 18px;font-size:15px;line-height:1.45">@@MSG@@</div>
<div style="align-self:flex-start;max-width:94%;display:flex;flex-direction:column;gap:10px">
<div style="font-size:13px;color:{MUT};padding-left:4px">18 villas are free that day. Top matches:</div>
{mini(V1,'Jasmine House','Anjuna','₹13,500',6)}
{mini(V2,'Casa Poolside','Assagao','₹16,800',8)}
<a href="Results.dc.html" style="display:flex;align-items:center;justify-content:center;gap:8px;height:46px;margin-top:2px;border-radius:12px;background:{GRN};color:#fff;font-size:15px;font-weight:600">View all 18 villas{ic('arrow',18,'#fff',2)}</a>
</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid {LINE};padding:10px 16px 26px;display:flex;flex-direction:column;gap:10px">
{inputbar('Ask a follow-up…',False)}</div>"""
BODIES['Assistant']=assist
BODIES['Chat']=chat
def _lit(b):
    b=b.replace('@@MSG@@','Show me private villas in Goa for January 1.').replace('@@EXTRA@@','')
    for f in ['A','B','C']: b=b.replace('Chat'+f+'.dc.html','Chat.dc.html')
    return b
open('c/project/Assistant.dc.html','w').write(page('Spacez AI assistant',_lit(assist)))
open('c/project/Chat.dc.html','w').write(page('Spacez AI chat',_lit(chat)))


# ---------- RESULTS ----------
def rc(img,name,loc,guests,beds,price,city='Goa',ds='1 Jan'):
    m=''.join(f'<span style="display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:600;color:{GRN}">{ic("check",13,GRN,2.4)}{w}</span>' for w in ['Private villa','Free '+ds,city])
    return f'''<article style="background:#fff;border:1px solid {LINE};border-radius:20px;overflow:hidden;box-shadow:0 4px 16px rgba(43,33,27,.06)">
<div style="position:relative;height:160px"><img src="{img}" alt="{name}" style="width:100%;height:100%;object-fit:cover;display:block"><span style="position:absolute;left:12px;top:12px;height:28px;padding:0 10px;border-radius:999px;background:#fff;color:{GRN};font-size:12px;font-weight:700;display:flex;align-items:center;gap:6px"><span style="width:7px;height:7px;border-radius:50%;background:{GRN}"></span><span>Available&nbsp;{ds}</span></span><span style="position:absolute;right:12px;top:12px;width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.92);display:flex;align-items:center;justify-content:center">{ic('heart',17)}</span></div>
<div style="padding:14px 16px 16px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-family:{SERIF};font-size:20px;font-weight:600">{name}</span><span style="display:flex;align-items:center;gap:4px;font-size:13px;font-weight:600">{star()}5.0</span></div>
<div style="display:flex;align-items:center;gap:14px;font-size:13px;color:{MUT};margin-top:4px"><span style="display:flex;align-items:center;gap:5px">{ic('pin',14,MUT)}{loc}</span><span style="display:flex;align-items:center;gap:5px">{ic('users',14,MUT)}Up to {guests} · {beds} bedrooms</span></div>
<div style="display:flex;flex-wrap:wrap;gap:4px 12px;margin-top:10px">{m}</div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:14px"><span style="font-size:13px;color:{MUT}"><b style="font-size:18px;color:{INK}">{price}</b> / night</span><a href="x-static" style="display:flex;align-items:center;height:44px;padding:0 20px;border-radius:12px;background:{GRN};color:#fff;font-size:15px;font-weight:600">Book&nbsp;{ds}</a></div>
</div></article>'''
def cat(title,n,cards):
    return f'''<section><div style="display:flex;align-items:baseline;justify-content:space-between;margin:6px 4px 12px"><h2 style="margin:0;font-family:{SERIF};font-size:20px;font-weight:600">{title}</h2><span style="font-size:13px;color:{MUT}">{n}</span></div><div style="display:flex;flex-direction:column;gap:14px">{cards}</div></section>'''
def tab(t,on=False):
    return f'<span style="flex:none;display:inline-flex;align-items:center;height:36px;padding:0 16px;border-radius:999px;font-size:14px;font-weight:600;white-space:nowrap;'+(f'background:{INK};color:#fff' if on else f'background:#fff;color:{INK};border:1px solid {LINE}')+f'">{t}</span>'
def res_html(dyn):
    if dyn:
        _c="{{placeName}}"
        POOL='<sc-for list="{{poolList}}" as="v">'+rc('{{v.img}}','{{v.name}}','{{v.loc}}','{{v.guests}}','{{v.beds}}','{{v.price}}','{{placeName}}','{{dshort}}')+'</sc-for>'
        PETS='<sc-for list="{{petList}}" as="v">'+rc('{{v.img}}','{{v.name}}','{{v.loc}}','{{v.guests}}','{{v.beds}}','{{v.price}}','{{placeName}}','{{dshort}}')+'</sc-for>'
        PLACE,DATE,BACK='{{placeName}}','{{dateLabel}} · {{total}} villas free','x-back'
    else:
        POOL=rc(V2,'Casa Poolside','Assagao, North Goa',8,4,'₹16,800')+rc(V1,'Jasmine House','Anjuna, North Goa',6,3,'₹13,500')
        PETS=rc(V3,'The Sage Villa','Siolim, North Goa',6,3,'₹11,200')
        PLACE,DATE,BACK='Goa','Fri, 1 Jan 2027 · 18 villas free','Chat.dc.html'
    return f'''{status()}
<header style="display:flex;align-items:center;gap:10px;padding:0 20px;height:60px">
<a href="{BACK}" aria-label="Back" style="flex:none;width:40px;height:40px;border-radius:50%;border:1px solid {LINE};background:#fff;display:flex;align-items:center;justify-content:center">{ic('back',18)}</a>
<a href="Search.dc.html" aria-label="Change location and date" style="flex:1;min-width:0;display:flex;align-items:center;gap:10px"><span style="min-width:0"><span style="display:flex;align-items:center;gap:6px;font-family:{SERIF};font-size:20px;font-weight:600;line-height:1.1">{PLACE}{ic('down',18,INK,2)}</span><span style="display:block;font-size:13px;color:{MUT};margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{DATE}</span></span></a>
</header>
<div class="sc" style="display:flex;gap:8px;overflow-x:auto;padding:4px 20px 12px;position:absolute;top:108px;left:0;right:0">{tab('All villas',True)}{tab('Private pool')}{tab('Pet-friendly')}{tab('Sleeps 8+')}{tab('Under ₹15,000')}</div>
<div class="sc" style="position:absolute;top:164px;bottom:92px;left:0;right:0;overflow-y:auto;padding:4px 16px 24px;display:flex;flex-direction:column;gap:22px">
{cat('Private pool','2 villas',POOL)}
{cat('Pet-friendly','1 villa',PETS)}
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid {LINE};padding:10px 16px 26px">
<a href="Chat.dc.html" style="display:flex;align-items:center;gap:8px;height:52px;padding:0 6px 0 18px;border:1px solid {LINE};border-radius:999px;background:{BG}"><span style="flex:1;font-size:15px;color:{MUT}">Refine: "with a pool, under ₹15,000"</span><span style="width:40px;height:40px;border-radius:50%;border:1px solid {LINE};background:#fff;display:flex;align-items:center;justify-content:center">{ic('mic',20)}</span><span style="width:40px;height:40px;border-radius:50%;background:{ACC};display:flex;align-items:center;justify-content:center">{ic('up',20,'#fff',2.2)}</span></a></div>'''

results=res_html(False)
results_dyn=res_html(True)
BODIES['Results']=results_dyn
open('c/project/Results.dc.html','w').write(page('Spacez AI search results',results))
#('c/project/Results.dc.html','w').write(page('Spacez AI search results',results))

import re as _re
import json as _json
MSGS=["Private villas in Goa for January 1.", "Villa with a private pool in Goa for January 1.", "Pet-friendly villa in Goa for January 1.", "Villa for 8 guests in Goa for January 1.", "Beachside villa in Goa for January 1.", "Villa with a chef in Goa for January 1.", "Villa under ₹15,000 in Goa for January 1.", "Villa with a lawn in Goa for January 1."]
EXTRAS=["", "Private pool", "Pet-friendly", "8 guests", "Near the beach", "Chef included", "Under ₹15,000", "Lawn"]
def conv(b):
    b=re.sub(r'<a href="x-static"([^>]*)>(.*?)</a>',lambda m:'<div'+m.group(1)+'>'+m.group(2)+'</div>',b,flags=re.S)
    b=b.replace('href="Chat.dc.html" aria-label="Voice input"','href="#" onClick="{{goVoice}}" aria-label="Voice input"').replace('href="Chat.dc.html" aria-label="Send"','href="#" onClick="{{goSend}}" aria-label="Send"')
    b=b.replace('<span style="flex:1;font-size:15px;color:'+MUT+'">Ask anything about villas…</span>','<input type="text" placeholder="Ask anything about villas…" onInput="{{onDraft}}" onKeyDown="{{onKey}}" style="flex:1;min-width:0;border:0;outline:0;background:transparent;font:inherit;font-size:15px;color:'+INK+'">')
    for c in [x[0] for x in CITIES]:
        b=b.replace('href="x-pick-'+c+'"','href="#" onClick="{{pick'+c+'}}"')
    b=b.replace('margin-top:2px">Good evening<','margin-top:2px">{{greeting}}<')
    b=b.replace('href="x-date"','href="#" onClick="{{goDate}}"').replace('href="x-find"','href="#" onClick="{{goFind}}"').replace('href="x-back"','href="#" onClick="{{goBack}}"')
    b=b.replace('color:'+MUT+'">Search city or area<','color:{{placeColor}}">{{placeVal}}<').replace('color:'+MUT+'">Add date<','color:{{dateColor}}">{{dateVal}}<')
    for f,g in [('Main','goHome'),('Search','goSearch'),('Assistant','goAssistant'),('ChatA','goChatA'),('ChatB','goChatB'),('ChatC','goChatC'),('Chat','goChat'),('Results','goResults')]:
        b=b.replace('href="'+f+'.dc.html"','href="#" onClick="{{'+g+'}}"')
    b=re.sub(r'(<a href="#" onClick="\{\{goAssistant\}\}" aria-label="Ask Spacez Assistant".*?</a>)',r'<sc-if value="{{showAI}}" hint-placeholder-val="{{ true }}">\1</sc-if>',b,flags=re.S)
    return b
def fill(b):
    return b.replace('@@MSG@@','{{userMsg}}').replace('@@EXTRA@@','<sc-if value="{{hasExtra}}" hint-placeholder-val="{{ false }}">'+chip('{{extraChip}}','check')+'</sc-if>')
DSHEET=('<sc-if value="{{showDate}}" hint-placeholder-val="{{ false }}"><div style="position:absolute;inset:0;z-index:30;background:#fff;display:flex;flex-direction:column">'
 +'<div style="height:44px;flex:none"></div>'
 +'<div style="flex:none;display:flex;align-items:center;gap:14px;height:56px;padding:0 20px"><a href="#" onClick="{{closeDate}}" aria-label="Back" style="width:40px;height:40px;border-radius:50%;border:0;background:transparent;display:flex;align-items:center;justify-content:center;color:'+INK+'">'+ic('back',18)+'</a><span style="flex:1;font-family:'+SERIF+';font-size:22px;font-weight:600">Select dates</span><a href="#" onClick="{{closeDate}}" aria-label="Close" style="width:40px;height:40px;border-radius:50%;border:0;background:transparent;display:flex;align-items:center;justify-content:center;color:'+INK+'">'+ic('x',18)+'</a></div>'
 +'<div style="flex:none;display:flex;align-items:center;justify-content:space-between;padding:6px 16px 10px"><a href="#" onClick="{{goPrev}}" aria-label="Previous month" style="width:40px;height:40px;border-radius:50%;border:1px solid '+LINE+';display:flex;align-items:center;justify-content:center;color:'+INK+';opacity:{{prevOp}};transform:rotate(180deg)">'+ic('chev',18,INK,2)+'</a><span style="font-size:16px;font-weight:500;color:'+INK+'">{{monthTitle}}</span><a href="#" onClick="{{goNext}}" aria-label="Next month" style="width:40px;height:40px;border-radius:50%;border:1px solid '+LINE+';display:flex;align-items:center;justify-content:center;color:'+INK+';opacity:{{nextOp}}">'+ic('chev',18,INK,2)+'</a></div>'
 +'<div style="flex:none;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));padding:10px 8px;border-bottom:1px solid '+LINE+'">'+''.join(f'<span style="text-align:center;font-size:12px;font-weight:600;color:{ACC if d in ("Sat","Sun") else MUT}">{d}</span>' for d in ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'])+'</div>'
 +'<div class="sc" style="flex:1;min-height:0;overflow-y:auto;padding:0 8px"><div style="display:grid;grid-template-columns:repeat(7,minmax(0,1fr))"><sc-for list="{{cells}}" as="c"><button onClick="{{c.pick}}" style="{{c.sb}}"><span style="{{c.s2}}">{{c.t2}}</span><span style="{{c.s3}}"></span></button></sc-for></div></div>'
 +'<div style="flex:none;padding:12px 16px 28px;border-top:1px solid '+LINE+';background:#fff"><div style="position:relative;display:flex;gap:10px"><div style="flex:1;padding:12px 14px;border:1.5px solid '+ACC+';border-radius:14px"><div style="font-size:11px;font-weight:700;letter-spacing:.1em;color:'+ACC+'">CHECK-IN DATE</div><div style="margin-top:4px;font-size:20px;font-weight:700">{{inBig}}</div><div style="font-size:13px;color:'+MUT+'">{{inSub}}</div></div><div style="flex:1;padding:12px 14px;border:1px solid '+LINE+';border-radius:14px;text-align:right"><div style="font-size:11px;font-weight:700;letter-spacing:.1em;color:'+ACC+'">CHECK-OUT DATE</div><div style="margin-top:4px;font-size:20px;font-weight:700">{{outBig}}</div><div style="font-size:13px;color:'+MUT+'">{{outSub}}</div></div><span style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);padding:5px 12px;border-radius:999px;background:#fff;border:1px solid '+LINE+';font-size:12px;font-weight:600;color:'+MUT+';white-space:nowrap">{{nightPill}}</span></div>'
 +'<a href="#" onClick="{{goContinue}}" style="margin-top:12px;display:flex;align-items:center;justify-content:center;height:54px;border-radius:14px;background:{{continueBg}};color:#fff;font-size:16px;font-weight:600;text-decoration:none">{{continueLabel}}</a></div>'
 +'</div></sc-if>')
def wrap(flag,b):
    return '<sc-if value="{{'+flag+'}}" hint-placeholder-val="{{ false }}"><div style="position:relative;width:390px;height:844px;overflow:hidden;background:'+BG+';font-family:'+SANS+';color:'+INK+';box-sizing:border-box">'+conv(fill(b))+(DSHEET if flag=='showHome' else '')+'</div></sc-if>'
inner=wrap('showHome',BODIES['Main'])+wrap('showSearch',BODIES['Search'])+wrap('showAssistant',BODIES['Assistant'])+wrap('showChat',BODIES['Chat'])+wrap('showResults',BODIES['Results'])
proto=page('Spacez Prototype','').replace('<div style="position:relative;width:390px;height:844px;overflow:hidden;background:'+BG+';font-family:'+SANS+';color:'+INK+';box-sizing:border-box">\n\n</div>',inner)
JS="""class Component extends DCLogic {
constructor(props) { super(props); this.state = { screen: null, msg: 0, pick: this.shuffle(), place: null, date: null, out: null, awaitOut: false, mo: 0, dateOpen: false, from: 'home' }; }
shuffle() { const a = [0,1,2,3,4,5,6,7]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a.slice(0, 3); }
renderVals() {
  const cur = this.state.screen || (this.props.start || 'home');
  const msgs = __MSGS__;
  const extras = __EXTRAS__;
  const go = (s, m) => (e) => { if (e && e.preventDefault) e.preventDefault(); const n = { screen: s, dateOpen: false }; if (s === 'results') n.from = cur; if (m !== undefined) n.msg = this.state.pick[m]; if (s === 'assistant') n.pick = this.shuffle(); this.setState(n); };
  const pk = this.state.pick;
__PRE__
  const send = (e) => { if (e && e.preventDefault) e.preventDefault(); const t = (this.draft || '').trim(); if (!t) return; this.draft = ''; this.setState({ screen: 'chat', msg: -1, sent: t }); };
  const mi = this.state.msg || 0;
  return {
__RET__    showAI: true, showHome: cur === 'home', showSearch: cur === 'search', showAssistant: cur === 'assistant', showChat: cur === 'chat', showResults: cur === 'results',
    userMsg: this.state.msg === -1 ? this.state.sent : msgs[mi], extraChip: this.state.msg === -1 ? '' : extras[mi], hasExtra: this.state.msg !== -1 && !!extras[mi],
    onDraft: (e) => { this.draft = e.target.value; },
    onKey: (e) => { if (e.key === 'Enter') send(e); },
    goSend: send,
    goVoice: (e) => { if (e && e.preventDefault) e.preventDefault(); this.setState({ screen: 'chat', msg: Math.floor(Math.random() * msgs.length) }); },
    goHome: go('home'), goSearch: go('search'), goAssistant: go('assistant'), goResults: go('results'),
    goChat: go('chat'), goChatA: go('chat', 0), goChatB: go('chat', 1), goChatC: go('chat', 2),
    qA: msgs[pk[0]].replace(' in Goa for January 1.', ''), qB: msgs[pk[1]].replace(' in Goa for January 1.', ''), qC: msgs[pk[2]].replace(' in Goa for January 1.', '')
  };
}
}""".replace('__MSGS__',_json.dumps(MSGS)).replace('__EXTRAS__',_json.dumps(EXTRAS)).replace('__PRE__',_json.load(open('jsparts.json'))['PRE']).replace('__RET__',_json.load(open('jsparts.json'))['RET'])
proto=proto.replace("class Component extends DCLogic {\nrenderVals() { return {}; }\n}",JS)
proto=proto.replace('data-props=\'{"$preview":{"width":390,"height":844}}\'','data-props=\'{"start":{"editor":"enum","options":["home","search","assistant","chat","results"],"default":"home"},"$preview":{"width":390,"height":844}}\'')
open('c/project/Prototype.dc.html','w').write(proto)
print('proto',len(proto),proto.count('sc-if'))
