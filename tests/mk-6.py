from pathlib import Path
from runpy import run_path

equal = run_path(str(Path(__file__).with_name('mk_oracle.py')))['equal']
SHOW = 'all:\n\t@printf "<%s><%s>\\n" "$$X" "$$Y"\n'


def export(_cli, root, env, binary):
    equal(root, env, binary, 'export X Y\nX = first\nY = second\n' + SHOW)


def unexport(_cli, root, env, binary):
    equal(root, env, binary, 'export X\nexport Y\nunexport X Y\n' + SHOW,
          extra={'X': 'first', 'Y': 'second'})


def unexport_assigned(_cli, root, env, binary):
    assigned = 'export X = first\nexport Y = second\n'
    assert equal(root / 'before', env, binary, assigned + SHOW) == b'<first><second>\n'
    assert equal(root / 'after', env, binary, assigned + 'unexport X Y\n' + SHOW) == b'<><>\n'


def assignment(_cli, root, env, binary):
    equal(root, env, binary, 'export X = first\nY = second\n' + SHOW)


CASES = {'export-name-list': export, 'unexport-name-list': unexport,
         'export-assignment-control': assignment, 'unexport-assigned-name-list': unexport_assigned}
