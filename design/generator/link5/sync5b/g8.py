"""5B sync, batch 4b (career, qualifications): requirement tiles become a hairline grid inside the card; assessment facts become one card with hairline columns."""
D = '/home/user/credalio/design/canvas5b/project/'
def css(s, add):
    if add in s: return s
    return s.replace('</style>\n</helmet>', add + '</style>\n</helmet>', 1)
REQ = ('.cp-req{gap:0 !important}\n'
       '.cp-req li{background:none !important;border-radius:0 !important;padding:16px 0 !important;border-top:1.5px solid #F0F2F8}\n'
       '.cp-req li:nth-child(-n+2){border-top:0;padding-top:4px !important}\n'
       '.cp-req li:nth-child(2n+1){padding-right:24px !important;border-right:1.5px solid #F0F2F8}\n'
       '.cp-req li:nth-child(2n){padding-left:24px !important}\n'
       '.cp-req li:last-child:nth-child(2n+1){border-right:0}\n'
       '@media (max-width: 760px){.cp-req li,.cp-req li:nth-child(2n),.cp-req li:nth-child(2n+1){padding:14px 0 !important;border-right:0;border-top:1.5px solid #F0F2F8}.cp-req li:first-child{border-top:0;padding-top:2px !important}}\n'
       '.cp-req li:only-child{padding:4px 0 !important;border:0}\n')
FACTS = ('.ra-facts{background:#FFFFFF;border:1.5px solid #E6EAF3;border-radius:20px;padding:18px 22px;column-gap:0 !important}\n'
         '.ra-facts > div{background:none !important;border:0 !important;border-radius:0 !important;padding:0 20px !important;border-left:1.5px solid #F0F2F8 !important}\n'
         '.ra-facts > div:first-child{padding-left:0 !important;border-left:0 !important}\n'
         '@media (max-width: 760px){.ra-facts{padding:16px;row-gap:16px !important}.ra-facts > div:nth-child(2n+1){padding-left:0 !important;border-left:0 !important}.ra-facts > div:nth-child(2n){padding:0 0 0 16px !important}}\n')
s = open(D + 'Career.dc.html').read(); s = css(s, REQ); open(D + 'Career.dc.html', 'w').write(s)
s = open(D + 'Quals.dc.html').read(); s = css(s, FACTS); open(D + 'Quals.dc.html', 'w').write(s)
print('ok')
