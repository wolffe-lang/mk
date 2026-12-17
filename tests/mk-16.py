from pathlib import Path
from runpy import run_path

equal = run_path(str(Path(__file__).with_name('mk_oracle.py')))['equal']
MAIN = 'all:\n\t@printf "flags=<%s>\\n" "$(MAKEFLAGS)"\n\t@$(MAKE) -s -f sub.mk\n'
SUB = 'A = file\nall:\n\t@printf "sub=<%s> %s %s\\n" "$(A)" "$(origin A)" "$(flavor A)"\n'


def simple(_cli, root, env, binary):
    equal(root, env, binary, MAIN, args=('A:=word',), files={'sub.mk': SUB})


def spaced(_cli, root, env, binary):
    equal(root, env, binary, MAIN, args=('A=left right',), files={'sub.mk': SUB})


def append(_cli, root, env, binary):
    equal(root, env, binary, MAIN, args=('A=base', 'A+=tail'), files={'sub.mk': SUB})


CASES = {'makeflags-simple': simple, 'makeflags-escaped-space': spaced, 'makeflags-append': append}
