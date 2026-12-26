"""Run fnirs_bids.convert with the bundled census inputs and a downloaded copy of the source release."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# file inventory of the source release (no per-recording entries: the config file selects HbDataLagBlink.mat)
meas = {'recordings': [], 'sidecars': [], 'participants': [], 'channels_tsv': [], 'events_types': {}, 'errors': [], 'exts': {'csv': 2, 'tsv': 1, '': 1, 'mat': 1}, 'n_files': 5, 'bytes': 141032302, 'bids_dirs': [], 'kind_counts': {'generic': 4}, 'generic_derivative_skipped': 0, 'generic_candidates': 3, 'state': 'measured'}
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
