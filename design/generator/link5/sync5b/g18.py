"""5B big review fixes 5: "Ask Nova" buttons open the Nova panel instead of linking nowhere."""
D = '/home/user/credalio/design/canvas5b/project/'
for f, cls in (('Assistant', 'ds-ghost sm'), ('Support', 'ds-ghost xs')):
    s = open(D + f + '.dc.html').read()
    s = s.replace('<a class="%s" href="#">Ask Nova</a>' % cls, '<button type="button" class="%s" onClick="{{tAsk}}">Ask Nova</button>' % cls)
    open(D + f + '.dc.html', 'w').write(s)
print('ok')
