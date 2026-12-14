"""5B: QUAL-005b mobile header shows a short title and an icon-only Saved; QUAL-004b mobile action bar sits at the bottom edge."""
D = '/home/user/credalio/design/canvas5b/project/'


def css(s, add):
    if add not in s:
        i = s.find('</style>')
        s = s[:i] + add + s[i:]
    return s


p = D + 'Quals.dc.html'
s = open(p).read()
s = css(s, '@media (max-width: 760px){.ds-main:has(.qu-mb){flex:1;display:flex;flex-direction:column;min-height:100%;box-sizing:border-box}.ds-main:has(.qu-mb) > .as-dc{flex:1}.as-mb.qu-mb{margin-top:auto}}\n')
open(p, 'w').write(s)
p = D + 'QualExam.dc.html'
s = open(p).read()
s = s.replace('<div class="vf-t"><b>Corporate Finance competency assessment</b><small>Subject Matter Validator · Intermediate · attempt 1 of 3</small></div>',
              '<div class="vf-t"><b>Corporate Finance<span class="vf-dk"> competency assessment</span></b><small><span class="vf-dk">Subject Matter Validator · Intermediate · </span><span class="vf-mb">Assessment · </span>attempt 1 of 3</small></div>')
s = css(s, '.vf-mb{display:none}\n@media (max-width: 760px){.vf-dk{display:none}.vf-mb{display:inline}.ra-br .ra-sv{font-size:0;gap:0}}\n')
open(p, 'w').write(s)
print('ok')
