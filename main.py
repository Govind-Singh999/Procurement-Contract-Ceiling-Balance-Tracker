"""Reconcile fictional contract ceiling, committed orders, releases and invoiced balances using exact integer cents."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x


def rows(x, limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def ident(s):
    require(isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_.:-]{1,128}',s)), 'invalid identifier')
    return s


def integer(x, low=0, high=10**12):
    require(type(x) is int and low<=x<=high, 'invalid integer')
    return x


def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        require(k not in d, 'duplicate JSON key')
        d[k]=v
    return d


def reject_constant(value):
    raise ValueError('nonfinite JSON constant')


def parse_json(text):
    return json.loads(text, object_pairs_hook=unique_pairs, parse_constant=reject_constant)

def analyze(p):
    fields(p,'ceiling_cents events'); ceiling=integer(p['ceiling_cents']); orders={}; peak=0; breaches=[]; used=0
    for i,row in enumerate(rows(p['events']),1):
        fields(row,'order kind cents'); key=ident(row['order']); n=integer(row['cents'],1); kind=row['kind']
        if kind=='commit':
            require(key not in orders); orders[key]=[n,0]; used+=n
        elif kind in ('invoice','release'):
            require(key in orders); committed,invoiced=orders[key]; require(n<=committed-invoiced,'insufficient open balance')
            if kind=='invoice': orders[key][1]+=n
            else: orders[key][0]-=n; used-=n
        else: raise ValueError('unknown event')
        peak=max(peak,used)
        if used>ceiling: breaches.append(i)
    invoiced=sum(v[1] for v in orders.values())
    return {'ceiling_cents':ceiling,'committed_cents':used,'invoiced_cents':invoiced,'open_commitment_cents':used-invoiced,'available_cents':ceiling-used,'peak_committed_cents':peak,'breach_event_indices':breaches}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(parse_json(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
