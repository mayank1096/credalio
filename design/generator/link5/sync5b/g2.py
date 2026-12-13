"""5B sync, batch 1 (workspace, case, practice): score and team in one card; hairline score strip on the final result; practice intro as a facts strip like the Role Assessment intro."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
OC = ('.oc1{background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:20px;padding:20px 24px;text-align:left}\n'
      '.oc1 .ra-sc2{padding:0;border:0;border-radius:0;background:none}\n'
      '.oc-sc{display:flex;flex-direction:column;gap:6px;min-width:150px;padding-right:28px;border-right:1.5px solid #F0F2F8}\n'
      '.oc-sc small{font-size:12.5px;color:#5B6582}\n'
      '.oc-sc b{font-size:30px;font-weight:600;letter-spacing:-0.01em;line-height:1.1}\n'
      '.oc-sc b span{font-size:15px;font-weight:500;color:#8A93AD}\n'
      '.oc1 .ws-t3{border:0;border-radius:0;padding:6px 0 0 0;margin-top:16px;border-top:1.5px solid #F0F2F8}\n'
      '@media (max-width: 760px){.oc1{padding:18px}.oc-sc{width:100%;padding:0 0 14px 0;border-right:0;border-bottom:1.5px solid #F0F2F8}}\n')
RING = re.compile(r'<div class="vd-ring" style="width: 112px; height: 112px"><svg.*?</svg><span class="vd-ring-c"><b>(\d+)/(\d+)</b><small>[^<]*</small></span></div>', re.S)
def ring(m):
    a, b = int(m.group(1)), int(m.group(2))
    return '<div class="oc-sc"><small>Your score</small><b>%d<span>/%d</span></b><i class="ws-sb"><i style="width: %d%%"></i></i></div>' % (a, b, round(100 * a / b))
# 1 · Case: submitted = one card with score strip and team
s = open(D + 'Case.dc.html').read()
i = s.index('{{c_submitted}}'); j = s.index('</sc-if>', i); b = s[i:j]
b2 = RING.sub(ring, b)
b2 = b2.replace('<div class="id-oc"><div class="ra-sc2">', '<div class="id-oc"><section class="oc1"><div class="ra-sc2">')
b2 = b2.replace('</span></li></ul></div><div class="id-cta">', '</span></li></ul></section></div><div class="id-cta">')
assert b2.count('oc1') == 1 and '</section></div><div class="id-cta">' in b2
s = s[:i] + b2 + s[j:]
# 2 · Case: final result tiles become hairline columns
s = css(s, OC + '.ws-s3 > div.hl{background:none;border-radius:0;padding:0 20px;border-left:1.5px solid #F0F2F8}\n'
        '.ws-s3 > div.hl:first-child{padding-left:0;border-left:0}\n'
        '.ws-s3 > div.hl.cmb{background:none}\n'
        '.ws-s3 > div.hl.cmb b{color:#1652F0}\n'
        '.ws-fcard .ws-nx{margin-top:18px;padding-top:16px;border-top:1.5px solid #F0F2F8}\n'
        '@media (max-width: 760px){.ws-s3{row-gap:18px}.ws-s3 > div.hl:nth-child(2n+1){padding-left:0;border-left:0}.ws-s3 > div.hl:nth-child(2n){padding:0 0 0 16px}}\n')
i = s.index('{{c_final}}'); j = s.index('</sc-if>', i); b = s[i:j]
b2 = re.sub(r'(<div class="ws-s3">)(.*?)(<ul class="ws-nx">)', lambda m: m.group(1) + m.group(2).replace('<div><small>', '<div class="hl"><small>').replace('<div class="cmb">', '<div class="hl cmb">') + m.group(3), b, flags=re.S)
assert b2.count('class="hl') == 4, b2.count('class="hl')
s = s[:i] + b2 + s[j:]
open(D + 'Case.dc.html', 'w').write(s)
# 3 · Practice: submitted card + intro facts strip
s = open(D + 'PracticeCase.dc.html').read()
s = css(s, OC + '.pc-k{display:block;margin-bottom:6px;font-size:13px;font-weight:500;color:#1652F0}\n'
        '.pc-sit{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:40px;padding:22px 26px;margin-bottom:20px;border-radius:22px}\n'
        '.pc-sf{display:flex;gap:36px;margin:0}\n'
        '.pc-sf div{display:flex;flex-direction:column;gap:2px}\n'
        '.pc-sf dt{font-size:12.5px;font-weight:500;color:#8A93AD}\n'
        '.pc-sf dd{margin:0;font-size:22px;font-weight:600;letter-spacing:-0.01em;white-space:nowrap}\n'
        '.pc-nl{display:flex;align-items:center;gap:14px;padding-left:32px;border-left:1.5px solid #F0F2F8}\n'
        '.pc-nl p{margin:0;font-size:14px;line-height:1.5;color:#3A4566}\n'
        '.pc-nl p b{color:#0B1433;font-weight:600}\n'
        '@media (max-width: 960px){.pc-sit{grid-template-columns:minmax(0,1fr);gap:18px}.pc-nl{padding:16px 0 0 0;border-left:0;border-top:1.5px solid #F0F2F8}}\n'
        '@media (max-width: 760px){.pc-sit{padding:18px}.pc-sf{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}\n')
i = s.index('{{c_submitted}}'); j = s.index('</sc-if>', i); b = s[i:j]
b2 = RING.sub(ring, b).replace('<div class="id-oc"><div class="ra-sc2">', '<div class="id-oc"><section class="oc1"><div class="ra-sc2">')
b2 = b2.replace('<small>Your score</small>', '<small>Course rating</small>')
b2 = re.sub(r'(<section class="oc1">.*?</div></div>)(</div><div class="id-cta">)', r'\1</section>\2', b2, count=1, flags=re.S)
assert '</section></div><div class="id-cta">' in b2
s = s[:i] + b2 + s[j:]
old_h = re.search(r'<div class="pc-ih ob-in">.*?</div>\n<div class="pc-g ob-in2">.*?</section></div>', s, re.S).group(0)
nova = re.search(r'<span class="nv-av lg" aria-hidden="true"><img src="([^"]+)"', old_h).group(1)
new_h = ('<div class="pc-ih ob-in"><span class="pc-k">Subject Matter Validator · practice</span><h1 class="vd-h1">Practise on a real-looking case</h1>'
         '<p class="vd-sub">Review a short practice course in the real workspace and see how your review compares with an expert’s.</p></div>\n'
         '<section class="ds-card pc-sit ob-in2"><dl class="pc-sf"><div><dt>Course</dt><dd>Business costs</dd></div><div><dt>Timer</dt><dd>None</dd></div><div><dt>Counts</dt><dd>No</dd></div><div><dt>Retries</dt><dd>Unlimited</dd></div></dl>'
         '<div class="pc-nl"><span class="nv-av" aria-hidden="true"><img src="%s" alt=""></span><p><b>Nova explains the content.</b> Finding what’s wrong is what the practice checks, so Nova won’t point issues out.</p></div></section>') % nova
s = s.replace(old_h, new_h)
open(D + 'PracticeCase.dc.html', 'w').write(s)
print('ok')
