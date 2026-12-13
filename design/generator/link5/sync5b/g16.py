"""5B big review fixes 3: on mobile the swipeable tab row starts scrolled so the selected tab is in view."""
D = '/home/user/credalio/design/canvas5b/project/'
HOOK = ('  componentDidMount() {\n'
        '    this.tabT = setTimeout(function () {\n'
        "      document.querySelectorAll('.pf-tb,.vt-tb').forEach(function (t) {\n"
        "        var a = t.querySelector('a.on');\n"
        '        if (a && t.scrollWidth > t.clientWidth) t.scrollLeft = Math.max(0, a.offsetLeft - t.offsetLeft - (t.clientWidth - a.offsetWidth) / 2);\n'
        '      });\n'
        '    }, 60);\n'
        '  }\n'
        '  componentWillUnmount() { clearTimeout(this.tabT); }\n')
for f in ('Perf', 'PerfFb', 'PerfRv', 'Settings', 'Profile'):
    s = open(D + f + '.dc.html').read()
    if 'this.tabT' in s: continue
    assert 'componentDidMount' not in s, f
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + HOOK, 1)
    open(D + f + '.dc.html', 'w').write(s)
print('ok')
# question palette: current question scrolled into view on mobile
s = open(D + 'QualExam.dc.html').read()
if 'this.tabT' not in s:
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + HOOK.replace("'.pf-tb,.vt-tb'", "'.ra-grid'").replace("'a.on'", "'a.c'"), 1)
    open(D + 'QualExam.dc.html', 'w').write(s)
