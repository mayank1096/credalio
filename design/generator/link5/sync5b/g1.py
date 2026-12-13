"""5B sync, global pass: 5A outcome illustration on focus-shell outcome screens; info icon kept on the line with the last word."""
import re, glob, os
D = '/home/user/credalio/design/canvas5b/project/'
SCENE = '/_blob/abe738936e58d9555b7e74c447bf60ee'
CSS = ('.vf-main:has(.id-out){min-height:calc(100vh - 68px);box-sizing:border-box}\n'
       '.id-scene{display:none}\n'
       '.vf-root:has(.id-out) .id-scene{display:block;position:absolute;left:0;right:0;bottom:0;height:min(30vh,24vw);z-index:0;pointer-events:none;background:url(%s) 50%% 100%% / cover no-repeat #F7F9FD;background-blend-mode:multiply;opacity:.9}\n'
       '.vf-root:has(.id-out) .vf-main{position:static;padding-bottom:calc(min(30vh,24vw) * .8)}\n'
       '@media (max-width: 760px){.vf-root:has(.id-out) .vf-main{padding-bottom:32px}.vf-root:has(.id-out) .id-scene{display:none}}\n') % SCENE
TIP = r'<span class="tip" tabindex="0"'
n_tip = 0
for f in sorted(glob.glob(D + '*.dc.html')):
    s = open(f).read(); o = s
    b = os.path.basename(f)
    if re.match(r'[A-Z]+-\d', b):
        continue
    if 'vf-root' in s and 'id-out' in s and 'id-scene' not in s:
        s = s.replace('</style>\n</helmet>', CSS + '</style>\n</helmet>', 1)
        i = s.rfind('</main>'); s = s[:i] + '<div class="id-scene" aria-hidden="true"></div>\n' + s[i:]
    # word immediately followed by a tip: keep them together
    def rep(m):
        global n_tip
        n_tip += 1
        return '<span class="tip-nw">' + m.group(1) + m.group(2) + m.group(3) + '</span>'
    s = re.sub(r'(?<=[>\s])([^\s<>]+)( ?)(<span class="tip" tabindex="0"[^>]*><svg(?:(?!</svg>).)*</svg><span class="tip-b"[^>]*>(?:(?!</span>).)*</span></span>)', rep, s, flags=re.S)
    if '<span class="tip-nw">' in s and '.tip-nw{' not in s:
        s = s.replace('</style>\n</helmet>', '.tip-nw{white-space:nowrap}\n.tip-nw .tip-b{white-space:normal}\n</style>\n</helmet>', 1)
    if s != o:
        open(f, 'w').write(s); print('updated', b)
print('tips joined', n_tip)
