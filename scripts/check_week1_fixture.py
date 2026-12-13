#!/usr/bin/env python3
"""Independent Week 1 reference arithmetic check; NOT app implementation.

Reads SYNTHETIC CSV fixtures and asserts outcomes defined by ChiEAC Project Brief v2.4.
Stdlib-only, so a nonprofit reviewer can run it without installing any dependencies.
"""
from pathlib import Path
import csv,json
from datetime import date

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'/'sample'
def readcsv(name):
    with (DATA/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

def main():
    exp=readcsv('expected_deliveries.csv')
    receipts=readcsv('actual_receipts.csv')
    spec=json.loads((DATA/'reference_expected.json').read_text(encoding='utf-8'))
    D=date.fromisoformat(spec['review_date'])
    planned={x['expected_line_id']: x for x in exp}
    assert len(planned)==len(exp), 'duplicate expected_line_id in reference fixture'
    assert len({r['receipt_line_id'] for r in receipts})==len(receipts), 'duplicate receipt_line_id in reference fixture'
    walkins=[]; unknown=[]; credited={k:0.0 for k in planned}; credited_dates={k:[] for k in planned}
    for r in receipts:
        eid=r['expected_line_id'].strip()
        if not eid:
            walkins.append(r['receipt_line_id']);continue
        if eid not in planned:
            unknown.append(r['receipt_line_id']);continue
        p=planned[eid]
        assert r['product_code']==p['product_code'] and r['unit_of_measure']==p['unit_of_measure'], 'mismatch in reference fixture'
        rd=date.fromisoformat(r['receipt_date'])
        if rd<=D:
            q=float(r['received_quantity'])
            credited[eid]+=q
            credited_dates[eid].append((rd,q))
    group=spec['group']
    eligible=[p for p in exp if p['commitment_status']=='confirmed' and p['expected_date'] and date.fromisoformat(p['expected_date'])<=D and p['product_code']==group['product_code'] and p['unit_of_measure']==group['unit_of_measure']]
    E=sum(float(p['expected_quantity']) for p in eligible)
    R=sum(min(float(p['expected_quantity']),credited[p['expected_line_id']]) for p in eligible)
    O=sum(max(float(p['expected_quantity'])-credited[p['expected_line_id']],0) for p in eligible)
    otc=0
    for p in eligible:
        events=sorted(credited_dates[p['expected_line_id']])
        running=0
        completion=None
        for when,q in events:
            running+=q
            if completion is None and running>=float(p['expected_quantity']):completion=when
        if completion is not None and completion<=date.fromisoformat(p['expected_date']):otc+=1
    assert len(eligible)==spec['confirmed_due_lines']
    assert (E,R,O)==(spec['confirmed_expected_quantity'],spec['valid_matched_received_quantity'],spec['confirmed_outstanding_quantity']),(E,R,O)
    assert abs(R/E-spec['due_line_fill_rate'])<1e-10
    assert otc==spec['on_time_complete_lines'] and len(eligible)==spec['on_time_complete_denominator']
    assert abs(otc/len(eligible)-spec['on_time_complete_rate'])<1e-10
    assert walkins==spec['unplanned_receipt_ids']
    assert unknown==spec['unknown_reference_receipt_ids']
    assert float(planned['DL-003']['expected_quantity'])==spec['pending_excluded_quantity']
    print('PASS — SYNTHETIC Week 1 reference fixture')
    print(f'As of {D} | {group["product_code"]} / {group["unit_of_measure"]}')
    print(f'Confirmed due lines: {len(eligible)}')
    print(f'Expected: {E:.0f}; valid matched received: {R:.0f}; outstanding: {O:.0f}')
    print(f'Due-line fill: {100*R/E:.2f}%; on-time-and-complete: {otc}/{len(eligible)} = {100*otc/len(eligible):.0f}%')
    print('Unplanned receipts:', ', '.join(walkins))
    print('Unknown reference receipts:', ', '.join(unknown))
    print('Pending pledge DL-003 excluded from due-line metrics.')

if __name__=='__main__':main()
