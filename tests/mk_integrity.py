"""All data-integrity regressions, in dependency order."""
from pathlib import Path
from runpy import run_path

CASES = {}
for issue in (20, 10, 7, 16, 17, 6, 18):
    suite = run_path(str(Path(__file__).with_name(f'mk-{issue}.py')))['CASES']
    if CASES.keys() & suite.keys():
        raise ValueError('duplicate mk case')
    CASES.update(suite)
