"""5B sync, batch 3 review fixes (performance): mobile score tables keep their columns, right-aligned last headers, dimension ring -> number + bar, waiting emblems use a clock, before/after in one card, Try/Instead hairline columns, quiet mobile secondary links, design note removed."""
import re
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
CLOCK = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>'
COMMON = ('.ra-tb thead th:last-child{text-align:right}\n'
          '.id-out .vd-sub{text-wrap:balance}\n'
          '.id-oc:has(.pf-or){padding:20px 22px;border-radius:22px;background:#FFFFFF;border:1.5px solid #E6EAF3}\n'
          '.id-oc .pf-or{margin:0 0 4px 0;padding-bottom:16px;border-bottom:1.5px solid #F0F2F8}\n'
          '.id-oc .pf-or section{padding:0;border:0 !important;border-radius:0;background:none !important}\n'
          '.id-oc:has(.pf-or) .ra-kv{padding:0;border:0;border-radius:0}\n'
          '.vc-cmp{gap:0 !important}\n'
          '.vc-cmp > div{padding:2px 0 2px 20px !important;border:0 !important;border-radius:0 !important;background:none !important}\n'
          '.vc-cmp > div:first-child{padding-left:0 !important;padding-right:20px !important}\n'
          '.vc-cmp > div + div{border-left:1.5px solid #F0F2F8 !important}\n'
          '.vc-cmp .g .vd-k{color:#0F6B45}\n'
          '@media (max-width: 760px){.vc-cmp > div,.vc-cmp > div:first-child{padding:12px 0 0 0 !important}.vc-cmp > div:first-child{padding-top:0 !important}.vc-cmp > div + div{border-left:0 !important;border-top:1.5px solid #F0F2F8 !important;margin-top:12px}'
          '.ws-acts .ds-ghost{border:0;background:none;box-shadow:none;height:44px;color:#1652F0}'
          '.mv-fl{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.mv-fl .mv-sel{flex-shrink:0;white-space:nowrap}'
          '.id-oc .pf-or{grid-template-columns:minmax(0,1fr)}.id-oc .pf-or .pf-ar{display:none}.id-oc .pf-or section + section{padding-top:14px !important;border-top:1.5px solid #F0F2F8 !important}}\n')
AS = ('.mv-as{display:flex;flex-direction:column;gap:6px;min-width:150px;padding-right:28px;border-right:1.5px solid #F0F2F8}\n'
      '.mv-as small{font-size:12.5px;color:#5B6582}\n'
      '.mv-as b{font-size:30px;font-weight:600;letter-spacing:-0.01em;line-height:1.1}\n'
      '.mv-as b span{font-size:15px;font-weight:500;color:#8A93AD}\n'
      '.mv-as .ws-sb{display:block;height:5px;border-radius:5px;background:#E6EAF3;overflow:hidden}\n'
      '.mv-as .ws-sb i{display:block;height:100%;background:#1652F0;border-radius:5px}\n'
      '.pf-c small{white-space:nowrap}\n')
TB = ('@media (max-width: 760px){.pf-sc td:last-child,.pf-cmp td:last-child{grid-column:auto;text-align:right;margin-top:0}'
      '.pf-sc tr:has(> :nth-child(4)){grid-template-columns:minmax(0,1fr) 40px 44px 60px}'
      '.pf-cmp tr{grid-template-columns:minmax(0,1fr) 36px 36px 44px !important;gap:8px}'
      '.pf-sc tfoot tr,.pf-cmp tfoot tr{border-top:1.5px solid #E6EAF3}.pf-sc tfoot th,.pf-sc tfoot td,.pf-cmp tfoot th,.pf-cmp tfoot td{border-top:0 !important}'
      '.pf-cmp thead{display:table-header-group}.pf-cmp thead tr{padding:0 0 8px 0}.pf-cmp thead th{font-size:11.5px}.pf-cmp thead th:not(:first-child){text-align:right}.pf-cmp td{text-align:right}}\n')
for f in ('Perf', 'PerfFb', 'PerfRv'):
    s = open(D + f + '.dc.html').read()
    s = css(s, COMMON)
    s = re.sub(r'(<div class="ko-emb ko-v gy" aria-hidden="true"><span class="ko-halo"></span><span class="ko-disc">)<svg[^>]*><path d="M5 12h14"></path><path d="m13 6 6 6-6 6"></path></svg>', r'\1' + CLOCK, s)
    if f == 'Perf':
        s = css(s, AS + TB)
        s = re.sub(r'<div class="vd-ring" style="width: 130px; height: 130px"><svg.*?</svg><span class="vd-ring-c"><b>90.1</b><small>/ 100</small></span></div>',
                   '<div class="mv-as"><small>Dimension score</small><b>90.1<span>/100</span></b><i class="ws-sb"><i style="width: 90%"></i></i></div>', s, flags=re.S)
        s = s.replace('<span class="ds-tag blue lg">Corrected', '<span class="ds-tag green lg">Corrected')
    if f == 'PerfFb':
        s = s.replace('<div class="ko-emb ko-v cb" aria-hidden="true">', '<div class="ko-emb ko-v" aria-hidden="true">')
        s = s.replace('<span class="ds-tag blue lg">Audit overturned', '<span class="ds-tag green lg">Audit overturned')
    if f == 'PerfRv':
        s = re.sub(r'<p class="[^"]*"><svg[^>]*><circle cx="9" cy="8" r="3.5"></circle>.*?</svg><span>Example of another validator’s view: the same screen with different data\.</span></p>', '', s, flags=re.S)
    open(D + f + '.dc.html', 'w').write(s)
s = open(D + 'Perf.dc.html').read(); print('ring left', s.count('width: 130px')); print('note left', open(D + 'PerfRv.dc.html').read().count('Example of another'))
CMP = ('@media (max-width: 760px){.pf-cmp tr,.pf-cmp tbody tr,.pf-cmp tfoot tr{display:table-row !important;padding:0 !important;border:0 !important}'
       '.pf-cmp th,.pf-cmp td{display:table-cell !important;padding:10px 4px !important;border-bottom:1px solid #F0F2F8 !important;text-align:right;white-space:nowrap}'
       '.pf-cmp th:first-child{text-align:left;white-space:normal;padding-left:0 !important}.pf-cmp td:last-child{padding-right:0 !important}'
       '.pf-cmp thead th{border-bottom:1.5px solid #E6EAF3 !important}.pf-cmp tfoot th,.pf-cmp tfoot td{border-top:1.5px solid #E6EAF3 !important;border-bottom:0 !important}'
       '.mv-fl .mv-sel{flex:0 0 auto !important;width:auto !important;min-width:0}}\n')
for f in ('Perf', 'PerfFb'):
    s = open(D + f + '.dc.html').read(); s = css(s, CMP); open(D + f + '.dc.html', 'w').write(s)
s = open(D + 'PerfFb.dc.html').read(); s = s.replace('.pf-fi.un{border-left:3px solid #1652F0}', '.pf-fi.un{border-color:#CBD3E6}'); open(D + 'PerfFb.dc.html', 'w').write(s)
