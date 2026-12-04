import re,glob
for f in glob.glob('c/project/*.dc.html'):
    s=open(f).read()
    n=re.sub(r'<a href="x-static"([^>]*)>(.*?)</a>',lambda m:'<div'+m.group(1)+'>'+m.group(2)+'</div>',s,flags=re.S)
    if n!=s: open(f,'w').write(n);print('fixed',f)
for f,subs in {'c/project/Main.dc.html':[('href="x-date"','href="Search.dc.html"'),('href="x-find"','href="Results.dc.html"')]}.items():
    s=open(f).read()
    for a,b in subs: s=s.replace(a,b)
    open(f,'w').write(s)
