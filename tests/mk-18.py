from pathlib import Path
from runpy import run_path

equal = run_path(str(Path(__file__).with_name('mk_oracle.py')))['equal']
SHOW = 'all:\n\t@printf "<%s><%s>\\n" "$(R)" "$(S)"\n'


def functions(_cli, root, env, binary):
    src = '''export X
X = first
R := $(shell printf '%s' "$$X")
S != printf '%s' "$$X"
'''
    equal(root, env, binary, src + SHOW)


def names_and_bare(_cli, root, env, binary):
    initial = '''X = first
Y = second
R := $(shell printf '%s:%s' "$$X" "$$Y")
S != printf '%s:%s' "$$X" "$$Y"
'''
    for i, directive in enumerate(('export X Y\n', 'export\n', 'export\nunexport Y\n')):
        equal(root / str(i), env, binary, directive + initial + SHOW)


def recursive_export(_cli, root, env, binary):
    src = '''export X = first
export X_IN_SHELL = $(shell printf '%s' "$$X")
R := $(shell printf '%s' "$$X_IN_SHELL")
S := $(X_IN_SHELL)
'''
    equal(root, env, binary, src + SHOW)


CASES = {'shell-and-bang-see-exports': functions, 'shell-bare-and-list-exports': names_and_bare,
         'shell-export-reentrancy': recursive_export}
