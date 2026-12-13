"""5B sync, batch 4 (qualifications): assessment result and retake match the Role Assessment result: score + bar with pass mark beside the topics, in one card, no ring."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
RC = ('.ra-out:has(.ra-rc){max-width:920px}\n'
      '.ra-out .ra-rc{display:grid;grid-template-columns:280px minmax(0,1fr);gap:0;border-radius:22px;background:#FFFFFF;border:1.5px solid #E6EAF3;text-align:left;overflow:hidden}\n'
      '.ra-sco{display:flex;flex-direction:column;gap:4px;padding:26px 26px 20px 26px;background:linear-gradient(180deg,#F2FAF6,#FFFFFF)}\n'
      '.ra-sco.am{background:linear-gradient(180deg,#FFF8EA,#FFFFFF)}\n'
      '.ra-sco > small{font-size:13px;font-weight:500;color:#8A93AD}\n'
      '.ra-sco > b{font-size:56px;font-weight:600;line-height:1;letter-spacing:-0.03em;color:#0F6B45;font-variant-numeric:tabular-nums}\n'
      '.ra-sco > b span{font-size:20px;font-weight:500;letter-spacing:0;color:#8A93AD}\n'
      '.ra-sco.am > b{color:#B0730A}\n'
      '.ra-sb{position:relative;height:8px;margin:22px 0 40px 0;border-radius:999px;background:#EEF1F7}\n'
      '.ra-sb i{position:absolute;left:0;top:0;bottom:0;width:var(--s);border-radius:inherit;background:linear-gradient(90deg,#2BB673,#0F6B45)}\n'
      '.ra-sco.am .ra-sb i{background:linear-gradient(90deg,#F2B44B,#D68C14)}\n'
      ".ra-sb::after{content:'';position:absolute;left:var(--m);top:-5px;height:18px;border-left:2px solid #0B1433}\n"
      '.ra-sb span{position:absolute;left:var(--m);top:16px;transform:translateX(-50%);font-size:12px;font-weight:500;color:#3A4566;white-space:nowrap}\n'
      '.ra-sco dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin:auto 0 0 0;padding-top:16px;border-top:1.5px solid #E6EAF3}\n'
      '.ra-sco dl div + div{padding-left:16px;border-left:1.5px solid #E6EAF3}\n'
      '.ra-sco dt{font-size:12.5px;color:#8A93AD}\n'
      '.ra-sco dd{margin:2px 0 0 0;font-size:18px;font-weight:600;color:#0B1433}\n'
      '.ra-rc .ra-bd{border:0;border-radius:0;border-left:1.5px solid #F0F2F8;padding:18px 24px}\n'
      '.ra-rc .ra-bd li{display:flex;align-items:center;gap:12px;min-height:42px;padding:0}\n'
      '.ra-rc .ra-bt{flex:1;min-width:0;color:#0B1433}\n'
      '.ra-rc .ra-bd li .ds-tag{flex-shrink:0}\n'
      '@media (max-width: 760px){.ra-out .ra-rc{grid-template-columns:minmax(0,1fr)}.ra-sco{padding:20px 18px 16px 18px}.ra-sco > b{font-size:44px}'
      '.ra-rc .ra-bd{border-left:0;border-top:1.5px solid #F0F2F8;padding:12px 18px 14px 18px}.ra-rc .ra-bd li{flex-wrap:wrap;gap:2px 10px;padding:9px 0}.ra-rc .ra-bd li .ds-link{order:3;width:100%}}\n')
TAG = {'Strong': 'green', 'Good': 'blue', 'Review recommended': 'amber'}
def topics(t):
    return re.sub(r'<span class="ra-mtr" aria-hidden="true"><i></i><i></i><i></i></span><span class="ra-bw">([^<]+)</span>',
                  lambda m: '<span class="ds-tag %s">%s</span>' % (TAG[m.group(1)], m.group(1)), t)
s = open(D + 'QualExam.dc.html').read()
# passed
s, n = re.subn(r'<div class="id-oc"><div class="ra-sc2"><div class="vd-ring".*?</div></div></div>(<section class="ra-bd">.*?</section>)</div>',
               lambda m: '<div class="id-oc ra-rc"><div class="ra-sco"><small>Your score</small><b>86<span>/100</span></b><div class="ra-sb" style="--s:86%;--m:70%"><i></i><span>70 to pass</span></div><dl><div><dt>Practical</dt><dd>Passed</dd></div><div><dt>Attempt</dt><dd>1 of 3</dd></div></dl></div>' + topics(m.group(1)) + '</div>',
               s, count=1, flags=re.S)
assert n in (0, 1), n
# retake
s, k = re.subn(r'<div class="id-oc">(<section class="ra-bd"><div class="ra-bdh"><b>How you did by topic</b></div><ul><li class="l1">.*?</section>)</div>',
               lambda m: '<div class="id-oc ra-rc"><div class="ra-sco am"><small>Your score</small><b>64<span>/100</span></b><div class="ra-sb" style="--s:64%;--m:70%"><i></i><span>70 to pass</span></div><dl><div><dt>Retake from</dt><dd>4 Dec</dd></div><div><dt>Attempts left</dt><dd>2</dd></div></dl></div>' + topics(m.group(1)) + '</div>',
               s, count=1, flags=re.S)
assert k in (0, 1), k
s = s.replace('<li class="l1"><span class="ra-bt">Capital budgeting</span><span class="ds-tag amber">',
              '<li class="l1"><span class="ra-bt">Capital budgeting</span><a class="ds-link sm" href="#">Study guide</a><span class="ds-tag amber">')
s = css(s, RC)
open(D + 'QualExam.dc.html', 'w').write(s)
print('ok', n, k)
s = open(D + 'QualExam.dc.html').read()
s = s.replace('<p class="vd-sub">You need 70 to pass. You can retake from 4 Dec 2026 · attempt 2 of 3.</p>',
              '<p class="vd-sub">You need 70 to pass. Review capital budgeting, then retake from 4 December.</p>')
s = s.replace('<p class="id-links"><a href="#">Corporate Finance study guide</a><a href="QUAL-009-History.dc.html">Qualification history</a></p>',
              '<p class="id-links"><a href="QUAL-009-History.dc.html">Qualification history</a></p>')
open(D + 'QualExam.dc.html', 'w').write(s)
s = open(D + 'QualExam.dc.html').read()
s = s.replace('<span class="ds-tag blue">Good</span>', '<span class="ds-tag blue">Meets requirement</span>')
s = css(s, '.ds-tag.blue{background:#EAF0FF;color:#0E3BB8}\n')
open(D + 'QualExam.dc.html', 'w').write(s)
