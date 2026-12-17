from pathlib import Path
from runpy import run_path

pair = run_path(str(Path(__file__).with_name('mk_oracle.py')))['pair']
SHOW = 'all:\n\t@printf "<%s><%s>\\n" "$(R)" "$(S)"\n'


def export_equal(root, env, binary, src):
    (gnu, _), (mk, _) = pair(root, env, binary, src)
    assert gnu.returncode == 0 and not gnu.stderr, ('oracle rejected fixture', gnu)
    if mk.returncode != 0 or mk.stderr:
        raise RuntimeError(f'mk rejected fixture before comparing exported inputs: {mk!r}')
    assert mk.stdout == gnu.stdout, ('missing exported input', mk.stdout, gnu.stdout)


def functions(_cli, root, env, binary):
    src = '''export X
X = first
R := $(shell printf '%s' "$$X")
S != echo "$$X"
'''
    export_equal(root, env, binary, src + SHOW)


def names_and_bare(_cli, root, env, binary):
    initial = '''X = first
Y = second
R := $(shell printf '%s:%s' "$$X" "$$Y")
S != echo "$$X:$$Y"
'''
    missing = []
    for i, directive in enumerate(('export X Y\n', 'export\n', 'export\nunexport Y\n')):
        try:
            export_equal(root / str(i), env, binary, directive + initial + SHOW)
        except AssertionError as exc:
            missing.append((directive, str(exc)))
    assert not missing, missing


def recursive_export(_cli, root, env, binary):
    src = '''export X = first
export X_IN_SHELL = $(shell printf '%s' "$$X")
R := $(shell printf '%s' "$$X_IN_SHELL")
S := $(X_IN_SHELL)
'''
    export_equal(root, env, binary, src + SHOW)


CASES = {'shell-and-bang-see-exports': functions, 'shell-bare-and-list-exports': names_and_bare,
         'shell-export-reentrancy': recursive_export}


def bang_percent_observation(_cli, root, env, binary):
    text = "R != printf '%s' example\nall: ; @echo $(R)\n"
    (gnu, _), (mk, _) = pair(root, env, binary, text)
    assert (gnu.returncode, gnu.stdout) == (0, b'example\n'), gnu
    assert mk.returncode == 2 and b'pattern rules are not supported' in mk.stderr, mk


# Separate observed refusal, not part of shell export parity.
CASES['known-bang-percent-refusal'] = bang_percent_observation
