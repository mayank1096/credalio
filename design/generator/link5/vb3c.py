"""Link 5 · Batch 3: agreements and conflict of interest.

Agreements.dc.html  prop a: list | viewer | conflict | coi   (R-11, R-11b, R-11c, R-11d) — validator shell
The agreements match the sign-up consent: Validator Terms, Code of Conduct, Privacy Policy.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from v5kit import *
from l4kit import field, sel

BASE = kit.KIT_CSS + '\n' + dash.DASH_CSS + l4kit.BASE_CSS + SHELL_CSS + open(os.path.join(HERE, 'vb1.css')).read() + open(os.path.join(HERE, 'vb3.css')).read().replace('SCENE', SCENE).replace('.vf-main:has(.id-out){min-height:calc(100vh - 68px);box-sizing:border-box}', '').replace('.vf-root:has(.id-out) .vf-main{position:static}', '').replace('.vf-root:has(.id-out) .id-scene{height:min(18vh,14vw)}', '') + open(os.path.join(HERE, 'vb3b.css')).read().replace('.vf-root:has(.cw) .vf-main{position:static;min-height:calc(100vh - 68px);box-sizing:border-box}', '').replace('.vf-root:has(.cw) .id-scene{display:none}', '') + open(os.path.join(HERE, 'vb2.css')).read().replace('SCENE', SCENE) + open(os.path.join(HERE, 'vb3c.css')).read()
T = Toggles()
def tagv(t, tone=''):
    return '<span class="ds-tag %s">%s%s</span>' % (tone, ck(11) if tone == 'green' else '', t)

DOCS = [('quiz', 'Validator Terms', 'Includes confidentiality and how your AI Copilot is used'), ('valid', 'Code of Conduct', 'Independence, gifts and reporting'), ('lock', 'Privacy Policy', 'How we handle your data')]
AG = head('Readiness', 'Agreements &amp; declarations', 'What you agreed to at sign-up, and anything that could affect your independence.', '<span class="ds-tag green">%sComplete</span>' % ck(12))
def list_page():
    rows = ''.join('<li>%s<div class="ag-dt"><b>%s</b><small>%s</small></div><div class="ag-dr"><span class="ag-sig">%sSigned 20 Nov · v1.0</span>%s</div></li>' % (chip_ic(i), t, d, ck(11), ghost('View', 'R-11b-AgreementView.dc.html', 'xs')) for i, t, d in DOCS)
    return AG + '''
<div class="ag-grid ob-in2">
<section class="ds-card vd-card"><div class="vd-ch"><h3>Agreements</h3><span class="vd-k">Accepted at sign-up</span></div><ul class="ag-docs">%s</ul></section>
<section class="ds-card vd-card ag-coi"><div class="vd-ch"><h3>Conflict of interest%s</h3>%s</div>
<p class="ag-dl">%sYou won’t be offered cases from these organizations.</p>
<ul class="ag-cl"><li><span class="vd-cv">DP</span><div><b>DataPath Academy</b><small>Former employer · until 2024</small></div></li></ul>
<a class="ds-ghost sm ag-edit" href="R-11d-ConflictOfInterest.dc.html">Update declaration</a></section>
</div>
<div class="ev-foot ok ob-in3"><span class="ev-fn">%sAll agreements accepted and your declaration is up to date</span>%s</div>''' % (
        rows, tip('Update it any time. Changes apply to new offers only.'), tagv('1 declared · 20 Nov', 'green'), ic('valid', 15), ck(13), btn('Back to Readiness', 'R-01-Readiness.dc.html', 'sm2'))

LIST = list_page()

TERMS = [('Your role', 'You review independently, only within your approved roles and areas. Your recommendation is yours; the final decision is made by an authorised decision-maker.'),
         ('Confidentiality', 'Creator content and case data stay inside the secure workspace. You don’t copy, share or reuse them, during a case or after it.'),
         ('Conduct', 'You declare conflicts of interest before you accept a case, decline gifts from creators, and report anything that could affect a fair review.'),
         ('Your AI Copilot', 'Nova helps you understand and organise. It never makes or changes a validation decision, and it pauses during knowledge checks and assessments.'),
         ('Payment', 'Fees are set per case and shown before you accept. Earnings are paid out to your verified account; you’re responsible for your own taxes.')]
VIEWER = LIST + '''<a class="jn-scrim" href="R-11-Declarations.dc.html" aria-label="Close"></a>
<div class="jn-dlg doc" role="dialog" aria-modal="true" aria-label="Validator Terms">
<div class="jn-dh"><div class="jn-dtabs" role="tablist"><a class="on" role="tab" aria-selected="true" href="#">Validator Terms</a><a role="tab" aria-selected="false" href="#">Code of Conduct</a><a role="tab" aria-selected="false" href="#">Privacy Policy</a></div><a class="ds-x sm" href="R-11-Declarations.dc.html" aria-label="Close">%s</a></div>
<div class="jn-dbody"><div class="jn-doch"><h2>Validator Terms</h2><span class="vd-k">v1.0 · signed by you on 20 Nov 2026</span></div>
<ol class="jn-terms-l">%s</ol></div>
<div class="jn-dacts"><span class="jn-rd">%sSigned 20 Nov · 14:08 WAT</span><a class="ds-link sm" href="#">Download PDF</a>%s</div></div>''' % (
    ic('x', 16), ''.join('<li><b>%s</b><p>%s</p></li>' % r for r in TERMS), ck(12), ghost('Close', 'R-11-Declarations.dc.html', 'sm'))

KINDS = ['Former employer', 'Current employer', 'Shareholder or paid adviser', 'Family member or close friend', 'I built a competing course']
COUNTS = ['You work, or worked in the last 2 years, for the creator or their organisation', 'You own shares in it or are paid by it',
          'A close friend or family member created the course', 'You built a competing course on the same topic']
def coi_page():
    return ('<div class="id-wrap ag-fw"><div class="id-l ob-in"><span class="vd-k">Agreements &amp; declarations</span><h1 class="vd-h1">Conflict of interest</h1><p class="vd-sub">Tell us about ties to creators or organizations on Credalio, so you’re never offered their cases.%s</p>' % tip(
        'Creators and learners trust validations because validators are independent. Declaring a conflict doesn’t affect your approval.')) + ('''
<details class="ag-what" open><summary><b>What counts as a conflict</b>DOWN</summary><ul class="ag-cnt">%s</ul></details>
<p class="ag-ns">%s<span><b>Not sure?</b> Declare it anyway and we’ll check. You can update this any time.</span></p></div>
<section class="id-card ob-in2"><div class="cw-h"><h2>Your declaration</h2></div>
<p class="ag-qq">Do you work for, own, or have close ties to any creator or organisation on Credalio?</p>
<div class="cw-opts two">%s%s</div>
<ul class="ag-cl edit"><li><span class="vd-cv">DP</span><div><b>DataPath Academy</b><small>Former employer · until 2024</small></div><a class="ds-link sm" href="R-11c-ConflictForm.dc.html">Edit</a><a class="ds-link sm ag-rm" href="#">Remove</a></li></ul>
<a class="jn-add" href="R-11c-ConflictForm.dc.html">%s<span>Add another</span></a>
<p class="ag-note">%sChanges apply to new offers only.</p>
<div class="id-acts">%s<span style="flex-grow: 1"></span>%s</div></section>
</div>''').replace('DOWN', ic('down', 16)) % (''.join('<li><span class="vd-dot"></span><span>%s</span></li>' % c for c in COUNTS), ic('help', 16),
             T.opt('<span class="id-dt"><b>No conflicts</b><small>Nothing to declare</small></span>', False, 'coi'), T.opt('<span class="id-dt"><b>Yes, I have conflicts</b><small>Add each one below</small></span>', True, 'coi'),
             ic('plus', 15), ic('clock', 14), ghost('Back', 'R-11-Declarations.dc.html', 'sm'), btn('Confirm declaration', 'R-11-Declarations.dc.html', 'sm2'))

COI = coi_page()
FORM = COI + '''<a class="jn-scrim" href="R-11d-ConflictOfInterest.dc.html" aria-label="Close"></a>
<div class="jn-dlg ag-form" role="dialog" aria-modal="true" aria-label="Declare a conflict">
<div class="jn-dh"><b class="ag-ft">Declare a conflict</b><a class="ds-x sm" href="R-11d-ConflictOfInterest.dc.html" aria-label="Close">%s</a></div>
<div class="jn-dbody"><div class="ag-fs">%s%s<div class="jn-g2">%s%s</div>%s</div></div>
<div class="jn-dacts"><a class="ds-link sm cw-cancel" href="R-11d-ConflictOfInterest.dc.html">Cancel</a>%s</div></div>''' % (
    ic('x', 16), field('Creator or organization', '<input class="ds-in" value="DataPath Academy" aria-label="Creator or organization">', '', 'Start typing to find them on Credalio, or enter a name.'),
    field('Your relationship', sel('Former employer', 'Relationship')),
    field('From', '<input class="ds-in" value="2019" aria-label="From">'), field('Until', '<input class="ds-in" value="2024" aria-label="Until">'),
    field('Anything else we should know <i class="vq-opt">optional</i>', '<textarea class="ds-in cw-ta" rows="2" aria-label="Note" placeholder="For example: I left on good terms and still know two of their creators"></textarea>'),
    btn('Save conflict', 'R-11d-ConflictOfInterest.dc.html', 'sm2'))

STATES = [('list', LIST), ('viewer', VIEWER)]
JS = T.js() + SHELL_JS + '''var AS = %s;
class Component extends DCLogic {
  renderVals() {
    var a = this.props.a || 'list', v = togVals(this);
    AS.concat(['conflict', 'coi']).forEach(function (k) { v['a_'.concat(k)] = k === a; });
    v.a_shell = a === 'list' || a === 'viewer';
    v.tone = 'cb'; v.rootCls = 'v-app';
    shellVals(this, v);
    return v;
  }
}''' % json.dumps([k for k, _ in STATES])
SHELLED = shell('Readiness', {}, ''.join('<sc-if value="{{a_%s}}" hint-placeholder-val="{{ %s }}">%s</sc-if>' % (k, 'true' if k == 'list' else 'false', h) for k, h in STATES), 'Agreements')
FCOI = focus('Conflict of interest', 'Agreements &amp; declarations', '', COI, '', 'R-11-Declarations.dc.html')
FFORM = focus('Conflict of interest', 'Agreements &amp; declarations', '', FORM, '', 'R-11-Declarations.dc.html')
write('Agreements.dc.html', doc('Validator · agreements and declarations · shared source', BASE + FOCUS_CSS,
    '<sc-if value="{{a_shell}}" hint-placeholder-val="{{ true }}">%s</sc-if><sc-if value="{{a_coi}}" hint-placeholder-val="{{ false }}">%s</sc-if><sc-if value="{{a_conflict}}" hint-placeholder-val="{{ false }}">%s</sc-if>' % (SHELLED, FCOI, FFORM), JS, (1440, 1000)))

BOARDS = [('R-11-Declarations', 'Agreements and declarations', {'a': 'list'}),
          ('R-11b-AgreementView', 'Agreements · document viewer', {'a': 'viewer'}),
          ('R-11d-ConflictOfInterest', 'Conflict of interest', {'a': 'coi'}),
          ('R-11c-ConflictForm', 'Conflict of interest · declare a conflict', {'a': 'conflict'})]
H = json.load(open(os.path.join(HERE, 'vb3c_h.json'))) if os.path.exists(os.path.join(HERE, 'vb3c_h.json')) else {}
for code, title, props in BOARDS:
    write(code + '.dc.html', wrapper(title + ' · Desktop', 'Agreements', props, 1440, H.get(code + '.dc.html', 1000)))
    write(code + '-Mobile.dc.html', wrapper(title + ' · Mobile', 'Agreements', props, 390, H.get(code + '-Mobile.dc.html', 1500)))
json.dump([[c, t, p] for c, t, p in BOARDS], open(os.path.join(HERE, 'vb3c_boards.json'), 'w'))
print('ok', len(BOARDS) * 2 + 1, 'files')
