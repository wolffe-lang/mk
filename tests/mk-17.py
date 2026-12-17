from pathlib import Path
from runpy import run_path

equal = run_path(str(Path(__file__).with_name('mk_oracle.py')))['equal']
SHOW = 'all:\n\t@printf "[%s] %s %s [%s] %s\\n" "$(A)" "$(origin A)" "$(flavor A)" "$(B)" "$(origin B)"\n'


def file(_cli, root, env, binary):
    equal(root, env, binary, 'A = x\noverride A += y\nB := p\noverride B ?= q\n' + SHOW)


def command_line(_cli, root, env, binary):
    equal(root, env, binary, 'override A += mk\noverride B ?= default\n' + SHOW, args=('A:=cli', 'B=keep'))


def environment(_cli, root, env, binary):
    equal(root, env, binary, 'override A += mk\noverride B ?= default\n' + SHOW, extra={'A': 'env', 'B': 'keep'})


def direct(_cli, root, env, binary):
    equal(root, env, binary, 'override A = fixed\nB := ready\n' + SHOW, args=('A=cli',))


CASES = {'override-file-flavours': file, 'override-command-line-flavours': command_line,
         'override-environment-flavours': environment, 'override-basic-control': direct}
