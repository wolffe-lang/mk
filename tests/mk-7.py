from pathlib import Path
from runpy import run_path

equal = run_path(str(Path(__file__).with_name('mk_oracle.py')))['equal']
PROBE = 'all:\n\t@printf "<%s> %s %s\\n" "$(A)" "$(origin A)" "$(flavor A)"\n'


def simple(_cli, root, env, binary):
    equal(root, env, binary, 'A = file\n' + PROBE, args=('A:=yes',))


def append(_cli, root, env, binary):
    equal(root, env, binary, 'A = file\n' + PROBE, args=('A+=yes',))


def conditional(_cli, root, env, binary):
    equal(root, env, binary, PROBE, args=('A?=yes',))


def recursive(_cli, root, env, binary):
    equal(root, env, binary, 'A = file\n' + PROBE, args=('A=yes',))


CASES = {'cli-simple-assignment': simple, 'cli-append-assignment': append,
         'cli-conditional-assignment': conditional, 'cli-recursive-assignment': recursive}
