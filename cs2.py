import json
INK='#2B211B';MUT='#6B5F57';LINE='#E8DFD3';BG='#FBF8F3';ACC='#B4532A';GRN='#2E6B3F';TINT='#F6EBE1';SAND='#F1E7DB'
SERIF="'Fraunces',Georgia,serif";SANS="'DM Sans',system-ui,sans-serif"
BEFORE='/_blob/e1ef7204c467aad14decf3f4ec142790'
def phone(name,label,k=0.62):
    w=int(406*k);h=int(860*k)
    return ('<div style="flex:none;width:'+str(w)+'px;height:'+str(h)+'px"><div style="transform:scale('+str(k)+');transform-origin:top left;width:406px;padding:8px;box-sizing:border-box;border-radius:50px;background:#1D1713;box-shadow:0 30px 60px -20px rgba(43,33,27,.35)">'
    '<div style="border-radius:42px;overflow:hidden;width:390px;height:844px;background:'+BG+'"><dc-import name="Prototype" start="'+{"Main":"home","Search":"search","Assistant":"assistant","Results":"results"}[name]+'" hint-size="390px,844px"></dc-import></div></div></div>')
def eyebrow(n,t,col=ACC):
    return '<div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+col+'">'+n+' &nbsp;—&nbsp; '+t+'</div>'
def h2(t,col=INK):
    return '<h2 style="margin:14px 0 0;font-family:'+SERIF+';font-weight:600;font-size:clamp(32px,4.4vw,52px);line-height:1.08;letter-spacing:-.02em;color:'+col+';max-width:820px">'+t+'</h2>'
def lead(t,col=MUT):
    return '<p style="margin:20px 0 0;font-size:19px;line-height:1.6;color:'+col+';max-width:680px">'+t+'</p>'
def sec(inner,bg='transparent',pad='120px'):
    return '<section class="cs-sec" style="background:'+bg+';padding:'+pad+' 0"><div class="cs-in" style="max-width:1120px;margin:0 auto;padding:0 32px;box-sizing:border-box">'+inner+'</div></section>'
def num(n,col=ACC):
    return '<span style="flex:none;width:26px;height:26px;border-radius:50%;background:'+col+';color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:1px">'+str(n)+'</span>'
def li(n,title,body,col=INK,mut=MUT):
    return '<li style="display:flex;gap:14px;list-style:none;padding:14px 0;border-top:1px solid '+LINE+'">'+num(n)+'<span style="font-size:16px;line-height:1.55;color:'+mut+'"><b style="color:'+col+';font-weight:600">'+title+'</b> '+body+'</span></li>'
def ul(items):
    return '<ul style="margin:24px 0 0;padding:0">'+''.join(li(i+1,*x) for i,x in enumerate(items))+'</ul>'
def why(t):
    return '<div style="margin-top:24px;padding:18px 22px;background:'+TINT+';border-radius:16px;font-size:15px;line-height:1.6;color:'+INK+'"><b style="color:'+ACC+'">Why it works.</b> '+t+'</div>'
def screen(step,title,body,items,w,name,flip=False):
    txt=('<div style="flex:1 1 380px;min-width:0"><div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+ACC+'">'+step+'</div>'
    '<h3 style="margin:12px 0 0;font-family:'+SERIF+';font-weight:600;font-size:34px;line-height:1.12;letter-spacing:-.015em">'+title+'</h3>'
    '<p style="margin:16px 0 0;font-size:17px;line-height:1.6;color:'+MUT+'">'+body+'</p>'+ul(items)+why(w)+'</div>')
    ph='<div style="flex:none;display:flex;justify-content:center;max-width:100%">'+phone(name,step)+'</div>'
    return '<div style="display:flex;flex-wrap:wrap;gap:64px;align-items:center;justify-content:center;margin-top:96px;flex-direction:row'+('-reverse' if flip else '')+'">'+ph+txt+'</div>'


meta=''.join('<div style="flex:1 1 180px"><div style="font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:'+MUT+'">'+k+'</div><div style="font-size:16px;margin-top:6px;line-height:1.45">'+v+'</div></div>' for k,v in [('Role','Senior Product Designer'),('Scope','Home, search, AI assistant, results'),('Platform','Mobile app'),('Focus','Relevance, search effort, conversion')])
hero=('<section style="background:'+BG+'"><div style="max-width:1120px;margin:0 auto;padding:96px 32px 72px;box-sizing:border-box">'
'<div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+ACC+'">Product design case study · Spacez</div>'
'<h1 style="margin:22px 0 0;font-family:'+SERIF+';font-weight:600;font-size:clamp(42px,7vw,88px);line-height:1.02;letter-spacing:-.03em;max-width:960px">The right villa, for the right dates.</h1>'
'<p style="margin:28px 0 0;font-size:21px;line-height:1.55;color:'+MUT+';max-width:680px">Spacez opened on a feed of villas from every city. I redesigned it to ask <b style="color:'+INK+'">where and when</b> first, and added an AI assistant that turns one sentence into a finished search.</p>'
'<div style="display:flex;flex-wrap:wrap;gap:28px;margin-top:56px;padding-top:28px;border-top:1px solid '+LINE+'">'+meta+'</div></div>'
'</section>')


def callout(side,top,tag,issue,fix=None):
    pos='left:0' if side=='L' else 'right:0'
    return ('<div style="position:absolute;'+pos+';top:'+str(top)+'px;width:220px;box-sizing:border-box;transform:translateY(-50%);padding:16px 18px;background:#fff;border:1px solid '+LINE+';border-radius:16px;box-shadow:0 8px 24px rgba(43,33,27,.08)">'
    '<div style="font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:'+ACC+'">'+tag+'</div>'
    '<div style="font-size:15px;font-weight:600;line-height:1.35;margin-top:6px;color:'+INK+'">'+issue+'</div>'
    +(('<div style="font-size:13px;line-height:1.4;margin-top:8px;padding-top:8px;border-top:1px solid '+LINE+';color:'+GRN+';font-weight:600">'+fix+'</div>') if fix else '')+'</div>')
def link(x1,x2,y):
    l=min(x1,x2);w=abs(x2-x1)
    return '<div style="position:absolute;left:'+str(l)+'px;top:'+str(y)+'px;width:'+str(w)+'px;border-top:2px dotted '+ACC+'"></div>'
def dot(x,y):
    return '<div style="position:absolute;left:'+str(x-5)+'px;top:'+str(y-5)+'px;width:10px;height:10px;border-radius:50%;background:'+ACC+';box-shadow:0 0 0 2px #fff"></div>'
PX=290  # phone left in stage (stage 880 wide, phone 300 + bezel)
stage=('<div style="position:relative;width:880px;height:700px;margin:0 auto">'
 '<div style="position:absolute;left:'+str(PX)+'px;top:0;width:300px;padding:8px;box-sizing:border-box;border-radius:44px;background:#1D1713;box-shadow:0 30px 60px -20px rgba(43,33,27,.35);width:316px">'
 '<div style="border-radius:36px;overflow:hidden"><img src="'+BEFORE+'" alt="Current Spacez Explore page" style="display:block;width:100%;height:auto"></div></div>'
 +callout('R',48,'Top bar','Logo, search and hamburger crowd the header.')
 +link(PX+312,880-220,48)+dot(PX+312,48)
 +callout('L',340,'The feed','A Goa villa shows before a place is chosen.')
 +link(220,PX+4,340)+dot(PX+4,340)
 +callout('L',623,'Navigation','\"Explore\" sounds like a section.')
 +link(220,PX+4,623)+dot(PX+4,623)
 +'</div>')
prob=sec(eyebrow('01','Problem')+h2('A feed that ignores the guest\'s plan.')+lead('Planning a weekend in Lonavala? The first villa you see is in Anjuna, North Goa. Nothing says search is the first step.')
+'<div style="margin-top:56px;overflow-x:auto">'+stage+'</div>'
+'<div style="margin-top:24px;text-align:center;font-size:14px;line-height:1.6;color:'+MUT+'">Current Explore page. Based on a heuristic review, not user research.</div>')


def pico(p): return '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="'+ACC+'" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'
ICONS={'pin':'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/><path d="M3 3l18 18"/>',
'type':'<rect x="3" y="6" width="18" height="12" rx="3"/><path d="M7 10h.01M11 10h.01M15 10h.01M7 14h10"/>',
'compass':'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>'}
def pp(n,ic,t,b,eff):
    return ('<div style="padding:28px;border-radius:24px;background:'+BG+';border:1px solid '+LINE+';display:flex;flex-direction:column;gap:0">'
    '<div style="display:flex;align-items:center;justify-content:space-between"><span style="width:52px;height:52px;border-radius:16px;background:'+TINT+';display:flex;align-items:center;justify-content:center">'+pico(ICONS[ic])+'</span><span style="font-family:'+SERIF+';font-size:18px;font-weight:600;color:#A99C91">0'+str(n)+'</span></div>'
    '<h3 style="margin:24px 0 0;font-family:'+SERIF+';font-size:24px;line-height:1.2;font-weight:600;letter-spacing:-.01em">'+t+'</h3>'
    '<p style="margin:10px 0 0;font-size:16px;line-height:1.55;color:'+MUT+'">'+b+'</p>'
    '<div style="margin-top:20px;padding-top:16px;border-top:1px solid '+LINE+';font-size:13px;font-weight:600;color:'+ACC+'">'+eff+'</div></div>')
pain=sec(eyebrow('02','User pain points')+h2('Three ways guests work too hard.')
+'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px;margin-top:56px">'
+pp(1,'pin','Irrelevant results','Villas in the wrong city. Guests scroll, then search anyway.','Effect: wasted scrolling')
+pp(2,'type','Too much typing','City, date, filters. Many steps for a request they could say in one line.','Effect: extra effort')
+pp(3,'compass','No clear start','\"Explore\", a logo and a hamburger give no obvious home base.','Effect: lost orientation')
+'</div>','#fff')

def fcall(side,top,tag,head,why):
    pos='left:0' if side=='L' else 'right:0'
    return ('<div style="position:absolute;'+pos+';top:'+str(top)+'px;width:220px;box-sizing:border-box;transform:translateY(-50%);padding:16px 18px;background:#fff;border:1px solid '+LINE+';border-radius:16px;box-shadow:0 8px 24px rgba(43,33,27,.08)">'
    '<div style="font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:'+GRN+'">'+tag+'</div>'
    '<div style="font-size:15px;font-weight:600;line-height:1.35;margin-top:6px;color:'+INK+'">'+head+'</div>'
    '<div style="font-size:13px;line-height:1.4;margin-top:8px;color:'+MUT+'">'+why+'</div></div>')
def fdot(x,y):
    return '<div style="position:absolute;left:'+str(x-5)+'px;top:'+str(y-5)+'px;width:10px;height:10px;border-radius:50%;background:'+GRN+';box-shadow:0 0 0 2px #fff"></div>'
def flink(x1,x2,y):
    return '<div style="position:absolute;left:'+str(min(x1,x2))+'px;top:'+str(y)+'px;width:'+str(abs(x2-x1))+'px;border-top:2px dotted '+GRN+'"></div>'

def fst(name,items):
    out='<div style="position:relative;width:880px;height:660px;margin:0 auto"><div style="position:absolute;left:290px;top:0">'+phone(name,'x',0.74)+'</div>'
    for side,y,tag,head,why in items:
        out+=fcall(side,y,tag,head,why)
        if side=='R': out+=flink(290+296,880-220,y)+fdot(290+296,y)
        else: out+=flink(220,290+4,y)+fdot(290+4,y)
    return out+'</div>'
def pblock(n,prob,sol,desc,stage):
    return ('<div style="margin-top:96px"><div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 20px"><span style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+ACC+'">Problem '+str(n)+'</span>'
      '<span style="font-size:15px;color:'+MUT+'">'+prob+'</span></div>'
      '<h3 style="margin:10px 0 0;font-family:'+SERIF+';font-weight:600;font-size:34px;line-height:1.12;letter-spacing:-.015em">'+sol+'</h3>'
      '<p style="margin:12px 0 0;font-size:17px;line-height:1.6;color:'+MUT+';max-width:640px">'+desc+'</p>'
      '<div style="margin-top:40px;overflow-x:auto">'+stage+'</div></div>')
st1=fst('Search',[('L',169,'Fix · Autocomplete','Suggestions as you type.','Matched letters are highlighted.'),
 ('R',391,'Fix · Calendar','Pick the date up front.','Only villas free that day appear.'),
 ('L',590,'Fix · Outcome button','\"View 18 available villas.\"','The guest sees the result before tapping.')])
st2=fst('Assistant',[('R',280,'Fix · Understanding','Three chips show what it heard.','Private villa, Goa, Fri 1 Jan 2027.'),
 ('L',372,'Fix · Inline results','Top matches in the chat.','No filter form, no second step.'),
 ('R',592,'Fix · Text and voice','Type or tap the mic.','One sentence replaces many fields.')])
st3=fst('Main',[('R',58,'Fix · Top bar','Profile icon only.','Logo and hamburger are gone.'),
 ('L',595,'Fix · Navigation','Explore becomes Home.','A clear starting point.')])

def dec(n,t,before,after,bul):
    b=''.join('<li style="list-style:none;display:flex;gap:10px;font-size:16px;line-height:1.55;color:'+MUT+';padding:6px 0"><span style="color:'+GRN+';flex:none;font-weight:700">✓</span><span>'+x+'</span></li>' for x in bul)
    return ('<div style="display:flex;flex-wrap:wrap;gap:40px 72px;padding:48px 0;border-top:1px solid '+LINE+'">'
    '<div style="flex:1 1 360px;min-width:0"><div style="font-family:'+SERIF+';font-size:20px;color:'+ACC+';font-weight:600">Decision '+n+'</div><h3 style="margin:10px 0 0;font-family:'+SERIF+';font-weight:600;font-size:30px;line-height:1.15;letter-spacing:-.01em">'+t+'</h3>'
    '<div style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap"><div style="flex:1 1 200px;padding:16px 18px;border-radius:14px;border:1px solid '+LINE+';background:#fff"><div style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:'+MUT+'">Before</div><div style="font-size:15px;line-height:1.5;margin-top:6px">'+before+'</div></div>'
    '<div style="flex:1 1 200px;padding:16px 18px;border-radius:14px;background:'+INK+';color:#fff"><div style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#F3C9A8">After</div><div style="font-size:15px;line-height:1.5;margin-top:6px">'+after+'</div></div></div></div>'
    '<div style="flex:1 1 400px;min-width:0"><ul style="margin:0;padding:0">'+b+'</ul></div></div>')
B=lambda x:'<b style="color:'+INK+'">'+x+'</b> '

def td(t,w,extra=''):
    return '<td style="padding:24px 20px;vertical-align:top;border-top:1px solid '+LINE+';font-size:15px;line-height:1.55;color:'+MUT+';width:'+w+';'+extra+'">'+t+'</td>'
def th(t):
    return '<th style="text-align:left;padding:0 20px 14px;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:'+ACC+'">'+t+'</th>'
def drow(n,t,before,after,why):
    return ('<tr>'+td('<div style="font-family:'+SERIF+';font-size:20px;color:'+ACC+';font-weight:600">'+n+'</div><div style="font-family:'+SERIF+';font-size:22px;line-height:1.2;font-weight:600;color:'+INK+';margin-top:6px">'+t+'</div>','24%')
      +td(before,'18%')+td('<b style="color:'+INK+';font-weight:600">'+after+'</b>','22%')
      +td('<ul style="margin:0;padding:0">'+''.join('<li style="list-style:none;display:flex;gap:8px;padding:2px 0"><span style="color:'+GRN+';font-weight:700;flex:none">✓</span><span>'+x+'</span></li>' for x in why)+'</ul>','36%')+'</tr>')
dtable=('<table style="width:100%;min-width:900px;border-collapse:collapse"><thead><tr>'+th('Decision')+th('Before')+th('After')+th('Why it works')+'</tr></thead><tbody>'
 +drow('1','Location and date come first','A feed of villas from any city, no dates.','Home asks Where and When. Results show only that place and day.',
   [B('Relevant:')+'right area, free dates.',B('Less browsing:')+'no villas that cannot work.',B('Conversion:')+'real price and availability, fewer dead ends.',B('Trade-off:')+'one extra step, offset by the Goa rail.'])
 +drow('2','A floating AI assistant, with voice','Every search typed into fields and filters.','An \"Ask AI\" pill reads one sentence and runs the search.',
   [B('Less effort:')+'one sentence, not city, date and filters.',B('Voice:')+'faster on the go, mic in the message field.',B('Trust:')+'three chips show what it heard.',B('Unobtrusive:')+'compact pill, manual search stays default.'])
 +drow('3','Home, a profile icon, no logo','Explore label, logo, search pill, hamburger.','Home label, profile icon, headline. Nothing else on top.',
   [B('Clear start:')+'\"Home\" is where you begin.',B('Specific icon:')+'beats a hamburger hiding everything.',B('Room to breathe:')+'four top-bar items become one.'])
 +'</tbody></table>')
decs=sec(eyebrow('02','Design decisions')+h2('Each problem gets its own solution screen.')+lead('Tap through any phone below. Each one is the live prototype.')
+pblock(1,'Irrelevant results','Ask where and when before showing villas.','Search comes first. The guest picks a place and a date, and only villas free that day appear.',st1)
+pblock(2,'Too much typing','Say it once and let the assistant search.','A floating assistant reads one sentence, shows what it understood and runs the search.',st2)
+pblock(3,'No clear start','Home, a profile icon and a quiet header.','One label for the starting point, one icon for the account, nothing else competing.',st3))


def bphone(k=0.74):
    w=int(406*k);h=int(860*k)
    return ('<div style="flex:none;width:'+str(w)+'px;height:'+str(h)+'px"><div style="transform:scale('+str(k)+');transform-origin:top left;width:406px;padding:8px;box-sizing:border-box;border-radius:50px;background:#1D1713;box-shadow:0 30px 60px -20px rgba(43,33,27,.35)">'
    '<div style="border-radius:42px;overflow:hidden;width:390px;height:844px;background:#fff"><img src="'+BEFORE+'" alt="Current Spacez Explore page" style="display:block;width:100%;height:100%;object-fit:cover;object-position:top"></div></div></div>')
def tagp(t,c,bg):
    return '<div style="display:inline-block;height:30px;line-height:30px;padding:0 14px;border-radius:999px;background:'+bg+';color:'+c+';font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase">'+t+'</div>'
def pair(name,k=0.56):
    return ('<div style="display:flex;gap:20px;align-items:flex-start;justify-content:center;flex-wrap:nowrap">'
      '<div><div style="margin-bottom:14px;text-align:center">'+tagp('Before','#6B5F57','#EFE7DC')+'</div>'+bphone(k)+'</div>'
      '<div style="align-self:center;color:'+ACC+';font-size:26px;font-weight:700;margin-top:30px">→</div>'
      '<div><div style="margin-bottom:14px;text-align:center">'+tagp('After','#fff',GRN)+'</div>'+phone(name,'x',k)+'</div></div>')
def psec(n,title,problem,fixhead,fixbul,name,bg):
    b=''.join('<li style="list-style:none;display:flex;gap:10px;padding:4px 0;font-size:15px;line-height:1.45;color:'+MUT+'"><span style="color:'+GRN+';font-weight:700;flex:none">✓</span><span>'+x+'</span></li>' for x in fixbul)
    txt=('<div style="flex:1 1 380px;min-width:0"><div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+ACC+'">Problem '+str(n)+'</div>'
      '<h2 style="margin:12px 0 0;font-family:'+SERIF+';font-weight:600;font-size:clamp(30px,3.4vw,42px);line-height:1.1;letter-spacing:-.02em">'+title+'</h2>'
      '<p style="margin:14px 0 0;font-size:17px;line-height:1.55;color:'+MUT+'">'+problem+'</p>'
      '<div style="margin-top:24px;padding-top:20px;border-top:1px solid '+LINE+'"><div style="font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+GRN+'">The fix</div>'
      '<div style="font-family:'+SERIF+';font-size:22px;font-weight:600;line-height:1.2;margin-top:8px">'+fixhead+'</div><ul style="margin:10px 0 0;padding:0">'+b+'</ul></div></div>')
    return sec('<div style="display:flex;flex-wrap:wrap;gap:40px 56px;align-items:center;justify-content:space-between">'+txt+'<div style="flex:none;max-width:100%">'+pair(name)+'</div></div>',bg,'64px')
p1=psec(1,'Irrelevant results','The old feed opens on a villa in Anjuna, North Goa for everyone. A guest planning a weekend in Lonavala has to scroll past it, then search anyway.',
 'Ask where and when first.',['Autocomplete with matched letters highlighted','A calendar for the date, picked up front','A button that says \"View 18 available villas\"'],'Search',BG)
p2=psec(2,'Too much typing','To find a villa, guests tap \"Start your search\", then enter a city, dates and filters one by one. That is many steps for a request they could say in one line.',
 'Say it once, let the assistant search.',['Type or speak one sentence','Three chips show what the assistant understood','Top matches appear right in the chat'],'Assistant','#fff')
p3=psec(3,'No clear start','\"Explore\", a logo, a search pill and a hamburger menu all compete at the top. Nothing says where to begin, or where to come back to.',
 'Home, a profile icon and a quiet header.',['\"Explore\" becomes \"Home\", the clear starting point','A profile icon replaces the hamburger menu','The logo is gone, so the headline leads'],'Main',BG)

def psec2(n,title,problem,fix,flow,bg,label=None):
    head=('<div style="max-width:760px"><div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+ACC+'">'+(label or 'Problem '+str(n))+'</div>'
      '<h2 style="margin:12px 0 0;font-family:'+SERIF+';font-weight:600;font-size:clamp(30px,3.6vw,44px);line-height:1.08;letter-spacing:-.02em">'+title+'</h2>'
      +(('<p style="margin:16px 0 0;font-size:20px;line-height:1.4;font-weight:600;color:'+INK+'">'+problem[0]+'</p>'
         '<ul style="list-style:none;margin:14px 0 0;padding:0;display:flex;flex-direction:column;gap:10px">'
         +''.join('<li style="display:flex;gap:12px;font-size:17px;line-height:1.5;color:'+MUT+'"><span style="flex:none;width:6px;height:6px;border-radius:50%;background:'+ACC+';margin-top:10px"></span><span>'+b+'</span></li>' for b in problem[1])+'</ul>')
        if isinstance(problem,tuple) else '<p style="margin:14px 0 0;font-size:17px;line-height:1.55;color:'+MUT+'">'+problem+'</p>')+'</div>')
    demo='<div style="margin-top:32px"><dc-import name="Demo" flow="'+flow+'" hint-size="620px,550px"></dc-import></div>'
    return sec(head+demo,bg,'56px')
p1=psec2(1,'No clear start',('Guests open the app and do not know where to begin.',['The old feed opens on a villa in Anjuna, North Goa for everyone, before any place or date is chosen.','The top bar mixes four things: "Explore", a logo, a search pill and a hamburger menu.','Nothing says where to start searching, or where to come back to.']),'Ask where and when first, on a quiet Home.','search',BG,'Problem')
p2=psec2(2,'An AI search assistant','A floating assistant understands one plain sentence, such as "Show me private villas in Goa for January 1", and runs the search. Guests type or speak, and skip the fields and filters.','','assistant',BG,'New feature suggestion')
p3=psec2(2,'No clear start',('Guests open the app and do not know what to do first.',['The top bar mixes four things: "Explore", a logo, a search pill and a hamburger menu.','Nothing points to where to start searching.','There is no clear place to come back to.']),'Home, a profile icon and a quiet header.','home','#fff')
def shp(step,title,body,items,w,name,flip=False):
    return screen(step,title,body,items,w,name,flip)
sol=sec(eyebrow('01','Proposed solution')+h2('Four screens, one journey.')+lead('Guests reach the same results list by typing or by talking, and can switch between the two at any point.')
+shp('Screen 1 · Home','Start with where and when.','One headline, one search card, one clear action.',
[('Quiet top bar.','Profile icon only.'),('Search card.','Where, When and one terracotta button.'),('Goa rail.','Curated villas for the dates people are planning.'),('Ask AI pill.','Dark, bottom-right, above the nav.')],
'The guest knows what Spacez does and what to tap within seconds.','Main')
+shp('Screen 2 · Search','Place and date in one sheet.','Two quick choices, echoed back.',
[('Autocomplete.','Matched letters in terracotta, with a descriptor.'),('Calendar.','Clear selected day: Fri, 1 Jan 2027.'),('Outcome button.','\"View 18 available villas\" says what happens next.')],
'A result count on the button turns Search into a promise.','Search',flip=True)
+shp('Screen 3 · AI assistant','Say it once, get the search.','The guest types or speaks. The assistant does the rest.',
[('Welcome.','\"Tell me what you\'re planning.\"'),('Text and voice.','Message field with mic and send.'),('Three chips.','Private villa, Goa, Fri 1 Jan 2027.'),('Inline results.','Top matches in chat, plus \"View all 18 villas\".')],
'Showing what was understood builds trust, and no filter form is needed.','Assistant')
+shp('Screen 4 · Results','Results that explain themselves.','A summary of the request, then villas that are free.',
[('\"What I understood\".','Chips plus how results are ranked.'),('Availability badge.','\"Available 1 Jan\" on every photo.'),('Match ticks.','Private villa, Free 1 Jan, Goa.'),('Dated action.','\"Book 1 Jan\", priced per night.'),('Refine by chat.','Quick chips and a text or voice bar.')],
'Guests see why each villa appears, so they book with more confidence.','Results',flip=True))

def node(t,b,dark=False):
    bg=INK if dark else '#fff';c='#fff' if dark else INK;m='#F3C9A8' if dark else MUT
    return '<div style="flex:1 1 200px;min-width:0;padding:22px;border-radius:20px;background:'+bg+';border:1px solid '+(INK if dark else LINE)+'"><div style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:'+m+'">'+t+'</div><div style="font-size:16px;line-height:1.5;margin-top:10px;color:'+c+'">'+b+'</div></div>'
arr='<div style="flex:none;align-self:center;color:'+ACC+';font-size:24px;font-weight:700">→</div>'
slots=''.join('<div style="display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-top:1px solid '+LINE+';font-size:15px"><span style="color:'+MUT+'">'+k+'</span><b>'+v+'</b></div>' for k,v in [('Stay type','Private villa'),('Location','Goa'),('Date','Fri, 1 Jan 2027')])
ai=sec(eyebrow('01','How the assistant works')+h2('One sentence in, a finished search out.')+lead('It fills the same three fields as manual search, so both paths agree and the result is easy to check.')
+'<div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:48px;align-items:stretch">'
+node('The guest says','\"Show me private villas in Goa for January 1.\"')+arr
+'<div style="flex:1 1 240px;min-width:0;padding:22px;border-radius:20px;background:'+TINT+';border:1px solid '+LINE+'"><div style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:'+ACC+'">It understands</div><div style="margin-top:10px">'+slots+'</div></div>'+arr
+node('Search runs','Same availability check. No form.')+arr
+node('The guest sees','18 free villas, with reasons.',True)+'</div>'
+'<div style="display:flex;flex-wrap:wrap;gap:24px;margin-top:32px">'
+'<div style="flex:1 1 320px;padding:28px;border-radius:20px;border:1px solid '+LINE+';background:#fff"><div style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:'+MUT+'">Manual path · 7 steps</div><div style="font-size:16px;line-height:1.7;margin-top:12px">Open search · choose place · open calendar · pick date · choose stay type · apply filters · view results</div></div>'
+'<div style="flex:1 1 320px;padding:28px;border-radius:20px;background:'+ACC+';color:#fff"><div style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;opacity:.9">Assistant path · 3 steps</div><div style="font-size:16px;line-height:1.7;margin-top:12px">Speak or type one sentence · confirm the chips · view results</div></div></div>','#fff')

def cell(t,w=None,head=False,last=False,strong=False,col=INK,label=''):
    st='padding:14px 16px;text-align:left;vertical-align:top;font-size:'+('10px' if head else '14px')+';line-height:1.4;'
    if head: st+='font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:'+MUT+';'
    else: st+='color:'+col+';font-weight:400;'
    if not last: st+='border-bottom:1px solid '+LINE+';'
    return '<'+('th' if head else 'td')+(' data-label="'+label+'"' if label else '')+' style="'+st+'">'+t+'</'+('th' if head else 'td')+'>'
def row(change,guest,biz,metric,last=False):
    return ('<tr>'+cell('<span style="font-weight:500">'+change+'</span>',last=last,label='Change')
      +cell(guest,last=last,label='What goes wrong today')+cell(biz,last=last,strong=True,col=GRN,label='What we measure')+cell(metric,last=last,label='How we test it')+'</tr>')
def lab(t):
    return '<div style="font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:'+ACC+'">'+t+'</div>'
import base64 as _b64
_AB='data:image/svg+xml;base64,'+_b64.b64encode(open('lg/airbnb_clean.svg','rb').read()).decode()
LOGOS={'Airbnb':'<img src="'+_AB+'" alt="Airbnb" style="height:30px;width:auto;display:block">'}
hero=sec('<div class="cs-herogrid" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:56px;align-items:center">'
 +'<div>'+lab('Product design case study')
 +'<h1 style="margin:16px 0 0;font-family:'+SERIF+';font-weight:600;font-size:clamp(36px,5vw,64px);line-height:1.04;letter-spacing:-.025em;color:'+INK+'">A clearer way to <span style="color:'+ACC+';font-style:italic">find a villa</span>.</h1>'
 +'<p style="margin:20px 0 0;font-size:19px;line-height:1.6;color:'+MUT+';max-width:480px">Spacez asks where and when first, so every villa a guest sees is free on their dates. They can also just type or say what they want.</p>'
 +'<div style="margin-top:28px;display:flex;flex-wrap:wrap;gap:10px">'+''.join('<span style="display:inline-flex;align-items:center;height:34px;padding:0 14px;border-radius:999px;background:'+TINT+';color:'+ACC+';font-size:13px;font-weight:600">'+t+'</span>' for t in ['Spacez','Mobile app','Search and discovery'])+'</div></div>'
 +'<div style="position:relative"><div style="width:100%;aspect-ratio:4/3;overflow:hidden;border-radius:28px;box-shadow:0 30px 60px -24px rgba(43,33,27,.35)"><img src="/_blob/122f369308847ff52ec0b4450d07b87d" alt="A modern private villa with a pool at night" style="display:block;width:100%;height:100%;object-fit:cover;object-position:center"></div>'
 +'</div>'
 +'</div>',BG,'72px')
def brand(n):
    return '<div class="cs-brand" style="flex:1 1 160px;min-width:0;height:84px;display:flex;align-items:center;justify-content:center;border-radius:18px;background:#fff;border:1px solid '+LINE+';font-family:'+SANS+';font-size:22px;font-weight:700;letter-spacing:-.01em;color:'+INK+'">'+LOGOS.get(n,n)+'</div>'
def pt(n,t):
    return '<li style="display:flex;gap:14px;font-size:18px;line-height:1.55;color:'+MUT+'">'+num(n)+'<span>'+t+'</span></li>'
mr=sec(lab('Market research')+h2('How travel apps start a search.')
+'<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:36px">'+''.join(brand(n) for n in ['Goibibo','Airbnb','MakeMyTrip','Vrbo','redBus'])+'</div>'
+'<ul style="list-style:none;margin:36px 0 0;padding:0;display:flex;flex-direction:column;gap:14px;max-width:760px">'
+pt(1,"To see results, you have to pick a place and dates first. Airbnb is the odd one out, it shows homes on the first screen. We're skipping that.")
+pt(2,"Stay apps let you pick a start and end date, and they show how many nights. redBus is simpler, you just pick one day.")
+pt(3,"So in Spacez, you pick where and when first. Every villa you see is free on your dates.")
+'</ul>','#fff','72px')
imp=sec(lab('Business impact')+h2('Fewer dead ends, more bookings.')
+lead('The main goal is simple: more guests go from searching to booking. Each change targets one place where guests drop off.')
+'<div style="margin-top:28px;border-radius:18px;overflow:hidden;background:#fff;border:1px solid '+LINE+'"><table class="cs-tbl" style="width:100%;table-layout:fixed;border-collapse:collapse">'
+'<colgroup><col style="width:19%"><col style="width:27%"><col style="width:27%"><col style="width:27%"></colgroup><thead><tr>'+cell('Change',head=True)+cell('What goes wrong today',head=True)+cell('What we measure',head=True)+cell('How we test it',head=True)+'</tr></thead><tbody>'
+row('Where and when come first','Guests open villas that are already booked on their dates, then leave.','Booking starts per search. Searches that end with no free villa.','A/B test: old feed vs place and date first, on new guests.')
+row('An AI assistant','Too many fields and filters to fill before seeing a single villa.','Time from opening the app to the first result. Searches finished.','A/B test: assistant on vs off. Compare both numbers.')
+row('A clear Home','Guests are not sure where to start, so many never search.','Guests who tap into search on their first visit. Return visits.','Compare the new Home with the old one for two weeks.',True)
+'</tbody></table></div>',SAND)

footer='<footer class="cs-foot" style="background:'+BG+';padding:120px 32px 140px;text-align:center"><h2 style="margin:0;font-family:'+SERIF+';font-weight:600;font-size:clamp(48px,8vw,96px);line-height:1;letter-spacing:-.03em;color:'+INK+'">Thank you.</h2><p style="margin:20px auto 0;max-width:460px;font-size:18px;line-height:1.55;color:'+MUT+'">For taking the time to read this case study.</p></footer>'
body=hero+mr+p1+p2+imp+footer
html='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Spacez Case Study</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap">
<style>
body{margin:0;font-family:'DM Sans',system-ui,sans-serif;color:#2B211B}
@media (max-width:980px){.cs-brand{flex:1 1 calc(33.33% - 14px)!important}.cs-herogrid{grid-template-columns:minmax(0,1fr)!important;gap:36px!important}.cs-herocard{left:12px!important}}
@media (max-width:760px){
.cs-sec{padding-top:48px!important;padding-bottom:48px!important}
.cs-in{padding-left:20px!important;padding-right:20px!important}
.cs-foot{padding:72px 20px 80px!important}
.cs-brand{flex:1 1 calc(50% - 14px)!important;height:68px!important;font-size:19px!important}
.cs-tbl colgroup,.cs-tbl thead{display:none}
.cs-tbl,.cs-tbl tbody,.cs-tbl tr,.cs-tbl td{display:block;width:100%;box-sizing:border-box}
.cs-tbl tr{padding:10px 4px;border-bottom:1px solid #E8DFD3}
.cs-tbl tr:last-child{border-bottom:0}
.cs-tbl td{border:0!important;padding:8px 14px!important}
.cs-tbl td::before{content:attr(data-label);display:block;font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#6B5F57;margin-bottom:3px}
.cs-tbl td:first-child{font-size:17px!important}
.cs-tbl td:first-child::before{display:none}
}
</style>
</helmet>
<div style="width:100%;background:#FBF8F3;font-family:'DM Sans',system-ui,sans-serif;color:#2B211B;overflow:hidden">
'''+body+'''
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":9800}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>
'''
open('c/project/CaseStudy.dc.html','w').write(html)
c=json.load(open('c/project/canvas.json'))
c['boards']['CaseStudy.dc.html']={"x":0,"y":1000,"w":1440,"h":8200,"title":"Case study","expand":"fill"}
if 'CaseStudy.dc.html' not in c['order']: c['order'].append('CaseStudy.dc.html')
c['launch']={"view":"focused","file":"CaseStudy.dc.html"}
json.dump(c,open('c/project/canvas.json','w'),indent=1)
print(len(html))
