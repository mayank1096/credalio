"""5B sync, batch 2 review fixes: grey waiting emblems, flat summary tables and agreement row, expired invite CTA, declined link, no disabled Saved pill."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
s = open(D + 'Assignment.dc.html').read()
i = s.index('{{a_accepted}}'); j = s.index('</sc-if>', i); b = s[i:j]
b = b.replace('<div class="ko-emb ko-v cb"', '<div class="ko-emb ko-v gy"', 1).replace('<span class="ds-tag blue lg"><i class="vd-pul"></i>Awaiting team readiness', '<span class="ds-tag line lg"><i class="vd-pul gy"></i>Awaiting team readiness', 1)
s = s[:i] + b + s[j:]
s = s.replace('<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Continue to acceptance</span></span>',
              '<a class="ds-btn sm2" href="ASG-001b-Invitations.dc.html"><span>Back to Assignment Requests</span><span class="ob-arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg></span></a>', 1)
s = s.replace('<span>Back to Assignment Requests</span><span class="ob-arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg></span></a></div><p class="id-links"></p>',
              '<span>Back to Assignment Requests</span><span class="ob-arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg></span></a></div><p class="id-links"><a href="ASG-001-NewAssignment.dc.html">Back to dashboard</a></p>', 1)
assert 'Back to dashboard</a></p>' in s and 'Continue to acceptance</span></span>' not in s
FLAT = ('.as-sum .ra-kv,.vd-card .ra-kv{border:0;border-radius:0;padding:0;background:none}\n'
        '.as-ag{border:0;border-radius:0;padding:12px 0;border-top:1.5px solid #F0F2F8;border-bottom:1.5px solid #F0F2F8}\n')
s = css(s, FLAT)
open(D + 'Assignment.dc.html', 'w').write(s)
s = open(D + 'Meeting.dc.html').read()
i = s.index('{{s_sent}}'); j = s.index('</sc-if>', i); b = s[i:j]
s = s[:i] + b.replace('<div class="ko-emb ko-v cb"', '<div class="ko-emb ko-v gy"', 1) + s[j:]
open(D + 'Meeting.dc.html', 'w').write(s)
s = open(D + 'Calendar.dc.html').read()
s, n = re.subn(r'<span class="ds-btn sm2 ev-dis" aria-disabled="true"><span>Saved</span></span>', '', s); assert n == 1
open(D + 'Calendar.dc.html', 'w').write(s)
print('ok')
