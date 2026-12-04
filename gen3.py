import re
exec(open('gen2.py').read())
def hr(b):
    for f in ['Main','Search','Assistant','Results']:
        b=b.replace('href="'+f+'.dc.html"','href="#"')
    return b
def layer(flag,b):
    return '<div style="position:absolute;left:0;top:0;width:390px;height:844px;overflow:hidden;background:'+BG+';font-family:'+SANS+';color:'+INK+';opacity:{{'+flag+'}};pointer-events:{{pe'+flag[2:]+'}};transition:opacity .45s ease;box-sizing:border-box">'+re.sub(r'<a href="#" onClick="\{\{(goSearch|goDate|goFind)\}\}"',r'<a class="nc" href="#" onClick="{{\1}}"',conv(fill(b)))+(DSHEET if flag=='opHome' else '')+'</div>'
BEF='/_blob/e1ef7204c467aad14decf3f4ec142790'
prob_layer='<div style="position:absolute;left:0;top:0;width:390px;height:844px;background:#fff;opacity:{{opProblem}};pointer-events:none;transition:opacity .45s ease"><img src="'+BEF+'" alt="Current Spacez Explore page" style="display:block;width:100%;height:100%;object-fit:cover;object-position:top"></div>'
layers=prob_layer+layer('opHome',BODIES['Main'])+layer('opSearch',BODIES['Search'])+layer('opAssistant',BODIES['Assistant'])+layer('opChat',BODIES['Chat'])+layer('opResults',BODIES['Results'])
K=0.64
W=int(406*K);H=int(860*K)
demo='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Spacez auto demo</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap">
<style>
body{margin:0;font-family:'DM Sans',system-ui,sans-serif;color:#2B211B}
a{text-decoration:none;color:inherit}
.sc::-webkit-scrollbar{display:none}
.fl-assistant a.nc{cursor:default}
@media (max-width:760px){.cs-demo{flex-direction:column!important;align-items:stretch!important;gap:24px!important}.cs-phone{align-self:center}.cs-steps{flex:none!important;width:100%}}
@keyframes fill{from{width:0}to{width:100%}}
@keyframes ripple{0%{transform:scale(.3);opacity:.9}100%{transform:scale(1.6);opacity:0}}
</style>
</helmet>
<div class="cs-demo" style="display:flex;align-items:center;gap:40px;flex-wrap:nowrap;width:100%;box-sizing:border-box">
<div class="{{phoneCls}}" style="flex:none;width:'''+str(W)+'''px;height:'''+str(H)+'''px"><div style="transform:scale('''+str(K)+''');transform-origin:top left;width:406px;padding:8px;box-sizing:border-box;border-radius:50px;background:#1D1713;box-shadow:0 30px 60px -20px rgba(43,33,27,.35)">
<div style="position:relative;border-radius:42px;overflow:hidden;width:390px;height:844px;background:'''+BG+'''">
'''+layers+'''
</div></div></div>
<div class="cs-steps" style="flex:1 1 260px;min-width:0;display:flex;flex-direction:column;gap:6px">
<sc-for list="{{steps}}" as="st" hint-placeholder-count="4">
<button onClick="{{st.pick}}" style="all:unset;box-sizing:border-box;display:flex;gap:14px;width:100%;padding:14px 16px;border-radius:16px;cursor:pointer;background:{{st.bg}};border:1px solid {{st.border}}">
<span style="flex:none;width:28px;height:28px;border-radius:50%;background:{{st.badgeBg}};color:{{st.badgeFg}};font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;font-family:'DM Sans',sans-serif">{{st.n}}</span>
<span style="flex:1;min-width:0;font-family:'DM Sans',sans-serif">
<span style="display:block;font-size:16px;font-weight:600;line-height:1.3;color:{{st.titleColor}}">{{st.title}}</span>
<sc-if value="{{st.active}}" hint-placeholder-val="{{ false }}"><span style="display:block;margin-top:6px;font-size:14px;line-height:1.5;color:#6B5F57">{{st.text}}</span><span style="display:block;margin-top:8px;font-size:13px;font-weight:700;color:#B4532A">{{st.hint}}</span></sc-if>
</span>
</button>
</sc-for>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"flow":{"editor":"enum","options":["search","assistant","home"],"default":"search"},"$preview":{"width":560,"height":560}}'>
class Component extends DCLogic {
constructor(props) {
  super(props);
  this.state = { screen: (props.flow === 'assistant') ? 'home' : 'problem', msg: 0, pick: this.shuffle(), place: null, date: null, out: null, awaitOut: false, mo: 0, dateOpen: false, from: 'home' };
}
shuffle() { const a = [0,1,2,3,4,5,6,7]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a.slice(0, 3); }
flows() {
  return {
    search: [
      { s: 'problem', t: 'The problem', x: 'The old feed opens on a villa in Anjuna for everyone, before any place or date is chosen.', h: 'Tap here to see the fix' },
      { s: 'home', t: 'Start with where and when', x: 'Home opens on one search card, with no random feed. Where opens a place list, When opens a calendar right here.', h: 'Tap Where' },
      { s: 'search', t: 'Pick a place, then a date', x: 'Choosing a place returns to Home and opens the date popover. After a date, Search villas shows that place.', h: 'Choose a place' },
      { s: 'results', t: 'Only free villas appear', x: 'The header shows the chosen place and date, and tapping it switches them. Villas are grouped by category.', h: 'Tap the place to switch' }
    ],
    assistant: [
      { s: 'home', t: 'Tap Ask AI', x: 'A compact pill floats above the navigation and never covers content.', h: 'Tap "Ask AI"' },
      { s: 'assistant', t: 'Get started', x: 'A friendly start. Guests type a plain sentence, or tap the mic and speak.', h: 'Type a message and press send' },
      { s: 'chat', t: 'It shows what it understood', x: 'Chips show what was heard and top matches appear in the chat. No filters needed.', h: 'Tap "View all 18 villas"' },
      { s: 'results', t: 'Open the full list', x: 'Results explain why each villa matches, and refining is one more sentence.', h: 'Tap the refine bar to ask again' }
    ],
    home: [
      { s: 'problem', t: 'The problem', x: '"Explore", a logo, a search pill and a hamburger menu all compete at the top. Nothing says where to start.', h: 'Tap here to see the fix' },
      { s: 'home', t: 'A quiet, clear Home', x: 'A profile icon replaces the hamburger, the logo is gone, the headline leads, and "Home" replaces "Explore".', h: 'Try the profile icon and the nav' }
    ]
  };
}
list() { return this.flows()[this.props.flow || 'search']; }
renderVals() {
  const list = this.list();
  const cur = this.state.screen;
  const msgs = ["Private villas in Goa for January 1.", "Villa with a private pool in Goa for January 1.", "Pet-friendly villa in Goa for January 1.", "Villa for 8 guests in Goa for January 1.", "Beachside villa in Goa for January 1.", "Villa with a chef in Goa for January 1.", "Villa under ₹15,000 in Goa for January 1.", "Villa with a lawn in Goa for January 1."];
  const extras = ["", "Private pool", "Pet-friendly", "8 guests", "Near the beach", "Chef included", "Under ₹15,000", "Lawn"];
  const go = (s, m) => (e) => { if (e && e.preventDefault) e.preventDefault(); const n = { screen: s, dateOpen: false }; if (s === 'results') n.from = cur; if (m !== undefined) n.msg = this.state.pick[m]; if (s === 'assistant') n.pick = this.shuffle(); this.setState(n); };
  const pk = this.state.pick;
__PRE__

  const send = (e) => { if (e && e.preventDefault) e.preventDefault(); const t = (this.draft || '').trim(); if (!t) return; this.draft = ''; this.setState({ screen: 'chat', msg: -1, sent: t }); };
  const mi = this.state.msg || 0;
  const on = (n) => (cur === n ? 1 : 0);
  const pe = (n) => (cur === n ? 'auto' : 'none');
  return {
__RET__    phoneCls: this.props.flow === 'assistant' ? 'cs-phone fl-assistant' : 'cs-phone', showAI: this.props.flow === 'assistant', opProblem: on('problem'), opHome: on('home'), opSearch: on('search'), opAssistant: on('assistant'), opChat: on('chat'), opResults: on('results'),
    peHome: pe('home'), peSearch: pe('search'), peAssistant: pe('assistant'), peChat: pe('chat'), peResults: pe('results'),
    userMsg: this.state.msg === -1 ? this.state.sent : msgs[mi], extraChip: this.state.msg === -1 ? '' : extras[mi], hasExtra: this.state.msg !== -1 && !!extras[mi],
    onDraft: (e) => { this.draft = e.target.value; },
    onKey: (e) => { if (e.key === 'Enter') send(e); },
    goSend: send,
    goVoice: (e) => { if (e && e.preventDefault) e.preventDefault(); this.setState({ screen: 'chat', msg: Math.floor(Math.random() * msgs.length) }); },
    goHome: go('home'), goSearch: go('search'), goAssistant: go('assistant'), goResults: go('results'),
    ...(this.props.flow === 'assistant' ? { goSearch: (e) => { if (e && e.preventDefault) e.preventDefault(); }, goDate: (e) => { if (e && e.preventDefault) e.preventDefault(); }, goFind: (e) => { if (e && e.preventDefault) e.preventDefault(); } } : {}),
    goChat: go('chat'), goChatA: go('chat', 0), goChatB: go('chat', 1), goChatC: go('chat', 2),
    qA: msgs[pk[0]].replace(' in Goa for January 1.', ''), qB: msgs[pk[1]].replace(' in Goa for January 1.', ''), qC: msgs[pk[2]].replace(' in Goa for January 1.', ''),
    steps: list.map((s, k) => {
      const active = s.s === cur;
      return {
        n: s.s === 'problem' ? '!' : (list[0].s === 'problem' ? k : k + 1), title: s.t, text: s.x, hint: s.h, active: active,
        bg: active ? '#FFFFFF' : 'transparent',
        border: active ? '#E8DFD3' : 'transparent',
        badgeBg: active ? (s.s === 'problem' ? '#2B211B' : '#B4532A') : '#EFE7DC',
        badgeFg: active ? '#FFFFFF' : '#6B5F57',
        titleColor: active ? '#2B211B' : '#6B5F57',
        pick: () => { this.setState({ screen: (active && s.s === 'problem') ? list[1].s : s.s }); }
      };
    })
  };
}
}
</script>
</body>
</html>
'''
import json as _j2
_P=_j2.load(open('jsparts.json'))
demo=demo.replace('__PRE__',_P['PRE']).replace('__RET__',_P['RET'])
open('c/project/Demo.dc.html','w').write(demo)
print(len(demo))
