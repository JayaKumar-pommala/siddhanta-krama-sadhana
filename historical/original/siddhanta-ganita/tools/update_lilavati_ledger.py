"""Validate the research ledger and regenerate GitHub Markdown and CSV views.

Edit research/lilavati/ledger.json, retaining stable IDs and adding evidence for
any COMPLETE gate. A row is COMPLETE only if all applicable gates have evidence
and all recorded descendants are complete. N/A requires a reason, and is not
permitted for the root reading, witness, translation, source collation, prose
audit or proofreading. Missing access is BLOCKED, not N/A. This is a bookkeeping
check, not a judgement of Sanskrit accuracy. Run from any working directory:
    python tools/update_lilavati_ledger.py
"""
import csv
import json
from collections import Counter
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'research' / 'lilavati'
ALLOWED = {'PENDING', 'PARTIAL', 'IN_PROGRESS', 'BLOCKED', 'COMPLETE', 'N/A'}
REQUIRED = {'root_transcription','independent_witness_check','translation','detailed_meaning','early_commentary','direct_manuscript','variants','associated_prose_audit','independent_sanskrit_proofread'}

def validate(d):
    """Reject missing identifiers, undocumented closure and unresolved child closure."""
    assert [r['number'] for r in d['loci']] == list(range(1,273)), 'Numbered baseline must remain intact'
    kinds = ['loci','existing_groups','subjects','backlog','milestones','commentary_candidates','extra_inventory_tasks','child_items']
    records = [r for k in kinds for r in d[k]]
    ids = {r['id']:r for r in records}
    assert len(ids)==len(records), 'Duplicate IDs'
    for r in records:
        assert r['status'] in ALLOWED and r['status'] != 'N/A', r['id']
        if 'parent' in r: assert r['parent'] in ids, r['id']
        if r['status']=='COMPLETE' and 'gates' not in r:
            assert r.get('evidence','').strip(), 'Missing completion evidence: '+r['id']
        if r['status']=='COMPLETE':
            assert all(c['status']=='COMPLETE' for c in records if c.get('parent')==r['id']), 'Unfinished child: '+r['id']
            assert all(ids[x]['status']=='COMPLETE' for x in r.get('tasks',[])), 'Unfinished subject task: '+r['id']
    for r in d['loci']:
        assert set(r['gates'])==set(d['gate_definitions']), r['id']
        for name,g in r['gates'].items():
            assert g['status'] in ALLOWED
            if g['status'] in ('COMPLETE','N/A'): assert g['evidence'].strip(), (r['id'],name)
            if name in REQUIRED: assert g['status']!='N/A', (r['id'],name)
        done=all(g['status'] in ('COMPLETE','N/A') for g in r['gates'].values())
        children_done=all(c['status']=='COMPLETE' for c in records if c.get('parent')==r['id'])
        if r['status']=='COMPLETE': assert done and children_done, 'Open gates: '+r['id']
        if done and children_done: r['status']='COMPLETE'
    # A whole-treatise milestone may be marked complete only when its relevant gates are closed everywhere.
    milestone_gates={'L01':['root_transcription','independent_witness_check','associated_prose_audit'], 'L02':['root_transcription','associated_prose_audit','original_examples'], 'L03':['padaccheda','padartha','anvaya_or_procedure','independent_sanskrit_proofread'], 'L04':['translation','detailed_meaning','technical_terms'], 'L05':['formula_and_conditions'], 'L06':['proof_or_reasoning'], 'L07':['original_examples'], 'L08':['diagram_if_applicable'], 'L09':['native_algorithm','documented_implementation','tests_and_independent_validation'], 'L10':['early_commentary'], 'L11':['direct_manuscript','variants']}
    for m in d['milestones']:
        if m['status']=='COMPLETE':
            for r in d['loci']:
                assert all(r['gates'][g]['status'] in ('COMPLETE','N/A') for g in milestone_gates.get(m['id'],[])), (m['id'],r['id'])
            if m['id'] in ('L01','L02','L07','L08'):
                assert all(x['status']=='COMPLETE' for x in d['extra_inventory_tasks'] if x['id'] in ('X01','X02','X03','X05')), m['id']
            if m['id'] in ('L02','L07'):
                assert all(x['status']=='COMPLETE' for x in d['child_items']), m['id']
    return d

def cell(v):
    return str(v).replace('|','\\|').replace('\n',' ')

def table(lines,header,rows):
    lines.extend(['| '+' | '.join(map(cell,header))+' |','| '+' | '.join(['---']*len(header))+' |'])
    lines.extend('| '+' | '.join(map(cell,r))+' |' for r in rows)
    lines.append('')

def write_csv(name,rows):
    if not rows:return
    with (FOLDER/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def render(d):
    counts=Counter(x['status'] for x in d['loci']); lines=['# लीलावती — Research and completion ledger','',f"**Project:** {d['project']} · **Baseline:** {d['as_of']}",'',d['scope_note'],'',d['policy'],'', 'The machine-readable [ledger.json](ledger.json) is the source of truth. Edit it, add evidence and run `python tools/update_lilavati_ledger.py` from the repo. Markdown and CSV are generated views. Do not manually promote an entire subject or milestone merely because a kernel works.','', '## Progress', '']
    table(lines,['Inventory','Count'], [('Numbered reference slots',len(d['loci'])),('Existing local passage groups',len(d['existing_groups'])),('Subject workstreams',len(d['subjects'])),('Detailed remaining subject tasks',len(d['backlog'])),('Known example groups/subcases (inventory leads)',len(d['child_items'])),('Milestones',len(d['milestones'])),('Commentary candidates',len(d['commentary_candidates'])),('Fully complete numbered slots',counts['COMPLETE']),('Partial numbered slots',counts['PARTIAL']),('Pending numbered slots',counts['PENDING']),('Blocked numbered slots',counts['BLOCKED']),('Completed individual example records',sum(x['status']=='COMPLETE' for x in d['child_items'])),('Completed individual research gates',sum(g['status']=='COMPLETE' for r in d['loci'] for g in r['gates'].values()))])
    lines += ['## Status and completion policy','','- `PENDING`: no item-level completion evidence. `PARTIAL`: existing material is incomplete or not yet audited. `IN_PROGRESS`: active research in a current pass. `BLOCKED`: named access or evidence blocker. `COMPLETE`: all applicable gates and descendants closed with evidence. `N/A`: gate only; requires an explicit reason.','- For each numbered slot, preserve the exact Sanskrit, witness locator, text layers and variants. Register every original example, subproblem, unnumbered passage, figure and table as a child item before closing its parent. No inferred source reading is counted as verified.','- A completed computational procedure is not a completed manuscript collation. Date uncertain commentary remains on hold, not authority. A blocked source cannot be marked N/A.','- In each completion update record the evidence path/URL, exact verse/page/folio, findings and test result where appropriate; append a dated change-log entry. Reopen an item when new evidence challenges its reading or computation.','', '## Milestones L01–L12','']
    table(lines,['ID','Milestone','Acceptance','Status'],[(r['id'],r['requirement'],r['acceptance'],r['status']) for r in d['milestones']])
    lines+=['## Subject survey and specific backlog','']
    table(lines,['ID','Subject','Existing coverage','Status'],[(r['id'],r['section'],r['prior_coverage'],r['status']) for r in d['subjects']])
    table(lines,['Task','Parent','Remaining work','Status'],[(r['id'],r['parent'],r['task'],r['status']) for r in d['backlog']])
    lines+=['## Numbered passage ledger — every slot from 1 to 272','','The ranges below are a planning crosswalk, not a claim that every line has been read. The source uses numbered half-verses and grouped material in addition to complete ślokas. Existing-group references are candidate correspondences, not proof of full textual coverage. Source examples not yet classified remain open for audit.','']
    table(lines,['ID','Edition locator','Subject','Role','Existing groups','Status'],[(r['id'],r['locator'],r['section'],r['role'],', '.join(r['existing_groups']) or '—',r['status']) for r in d['loci']])
    lines+=['## All 38 earlier passage groups','','These entries preserve the original witness-local references and links; their candidate concordances require exact clause checking.','']
    table(lines,['ID','Local reference','Existing document','Numbered candidates','Status'],[(r['id'],r['local_section']+' '+r['local_locus'],f"[{r['topic'] or r['anchor']}]({r['document']})",', '.join(str(x) for x in r['numbered_candidates']) or 'unmapped',r['status']) for r in d['existing_groups']])
    lines+=['## Original numerical example inventory (initial, not exhaustive)','','Each example group and known subcase is independently tracked. Add missing examples during the locus-by-locus audit.','']
    table(lines,['ID','Parent','Example or subcase','Status'],[(r['id'],r['parent'],r['description'],r['status']) for r in d['child_items']])
    lines+=['## Additional inventory and manuscript gates','']
    table(lines,['ID','Task','Status'],[(r['id'],r['task'],r['status']) for r in d['extra_inventory_tasks']])
    table(lines,['ID','Commentary','Author','Date / eligibility','Status'],[(r['id'],r['commentary'],r['author'],r['date_status']+'; '+r['eligibility'],r['status']) for r in d['commentary_candidates']])
    lines+=['## Per-locus gates','']+[f'- `{g}`' for g in d['gate_definitions']]+['','The detailed gate matrix, evidence fields and candidate mappings are in [ledger.json](ledger.json) and [verse_ledger.csv](verse_ledger.csv).','', '## Source registry','']
    for s in d['source_registry']:lines.append(f"- [{s['id']}]({s['url']}): {s['use']}. {s.get('credit','')}")
    lines+=['','## Update history','']+[f"- {x['date']}: {x['event']}" for x in d['change_log']]+['']
    (FOLDER/'LILAVATI_LEDGER.md').write_text('\n'.join(lines),encoding='utf-8')
    write_csv('verse_ledger.csv',[{**{k:r[k] for k in ('id','number','locator','source','section','subject','role','status')},'existing_groups':';'.join(r['existing_groups']),**{g:r['gates'][g]['status'] for g in d['gate_definitions']},**{g+'_evidence':r['gates'][g]['evidence'] for g in d['gate_definitions']}} for r in d['loci']])
    write_csv('milestone_ledger.csv',d['milestones']);write_csv('subject_backlog.csv',d['backlog']);write_csv('example_ledger.csv',d['child_items']);write_csv('existing_passage_crosswalk.csv',[{**r,'numbered_candidates':';'.join(map(str,r['numbered_candidates']))} for r in d['existing_groups']])

if __name__=='__main__':
    p=FOLDER/'ledger.json';d=validate(json.loads(p.read_text(encoding='utf-8')));p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');render(d);print('Validated:',len(d['loci']),'numbered slots;',len(d['child_items']),'example records;',len(d['milestones']),'milestones')
