#!/usr/bin/env python3
"""Check mechanical itinerary invariants; no network or booking actions."""
import json
import sys
from datetime import datetime, date
from decimal import Decimal

def validate(data):
    # Retain source timestamps with offsets: naive local times cannot be compared safely.
    issues, events, totals = [], [], {}
    days = data['days']
    if not isinstance(days, list) or not days:
        raise ValueError('days must be a nonempty array')
    seen_dates = set()
    for day in days:
        label = day['date']
        date.fromisoformat(label)
        if label in seen_dates:
            issues.append(f'Duplicate day: {label}')
        seen_dates.add(label)
        for meal in ('breakfast', 'lunch', 'dinner'):
            value = day.get('meals', {}).get(meal)
            if not isinstance(value, str) or not value.strip():
                issues.append(f'{label}: missing {meal}')
        for event in day.get('events', []):
            title = event['title']
            start = datetime.fromisoformat(event['start'])
            end = datetime.fromisoformat(event['end'])
            if start.utcoffset() is None or end.utcoffset() is None:
                raise ValueError(f'{title}: timestamps require offsets')
            if end <= start:
                issues.append(f'{title}: end must follow start')
            else:
                events.append((start, end, title))
    # Compare globally, including blocks assigned to different itinerary dates.
    events.sort()
    for i, (start, end, title) in enumerate(events):
        for other_start, other_end, other_title in events[i+1:]:
            if other_start >= end:
                break
            issues.append(f'Overlap: {title} / {other_title}')
    costs = data.get('costs', [])
    ids = [c['id'] for c in costs]
    if len(ids) != len(set(ids)):
        issues.append('Duplicate cost IDs')
    by_id = {c['id']: c for c in costs}
    for cost in costs:
        cid = cost['id']
        if not isinstance(cost['mandatory'], bool):
            raise ValueError(f'{cid}: mandatory must be boolean')
        currency = cost['currency']
        if not isinstance(currency, str) or len(currency) != 3 or not currency.isalpha() or currency != currency.upper():
            raise ValueError(f'{cid}: currency must be an uppercase three-letter code')
        amount = cost['amount']
        if amount is not None:
            if isinstance(amount, bool) or not isinstance(amount, (int, float)):
                raise ValueError(f'{cid}: amount must be numeric or null')
            amount = Decimal(str(amount))
            if not amount.is_finite() or amount < 0:
                raise ValueError(f'{cid}: amount must be finite and nonnegative')
        parent = cost.get('included_in')
        # Package children are descriptive breakdowns, never extra charges.
        if parent is not None:
            if parent not in by_id or parent == cid:
                issues.append(f'{cid}: invalid package parent')
            elif by_id[parent].get('included_in') is not None:
                issues.append(f'{cid}: nested/cyclic package parent unsupported')
            continue
        # Keep currencies separate; no implicit exchange rate or optional spend.
        if cost['mandatory']:
            if amount is None:
                issues.append(f'{cid}: unknown mandatory cost')
            else:
                totals[currency] = totals.get(currency, Decimal('0')) + amount
    return {'issues': issues, 'known_mandatory_subtotals': {k: str(v) for k, v in sorted(totals.items())}, 'scope': 'Mechanical checks only; not booking readiness'}

def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError('usage: validate-itinerary.py itinerary.json')
        with open(sys.argv[1]) as stream:
            result = validate(json.load(stream))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({'input_error': str(exc)}))
        return 2
    print(json.dumps(result, indent=2))
    return 1 if result['issues'] else 0

if __name__ == '__main__':
    sys.exit(main())
