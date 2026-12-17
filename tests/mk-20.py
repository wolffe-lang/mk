"""Exercise the corpus harness's actual B1 function with deterministic trees."""
import os
from pathlib import Path
import re
import shutil
import subprocess


def b1(root, env, left, right, expected, *, digest=False):
    repo = Path(__file__).resolve().parent.parent
    text = (repo / 'test.sh').read_text()
    function = re.search(r'^test_b1\(\) \{\n.*?^\}', text, re.M | re.S)
    assert function, 'B1 function not found'
    tools = root / 'bin'
    tools.mkdir()
    for name in ('ls', 'sort', 'cat', 'mktemp', 'cp', 'rm', 'python3', 'sha256sum', 'diff', 'cmp'):
        binary = shutil.which(name)
        if binary:
            (tools / name).symlink_to(binary)
    if digest:
        # A working streaming digest still cannot tell where one output file ends.
        (tools / 'md5').write_text('#!/bin/sh\nexec sha256sum\n')
        (tools / 'md5').chmod(0o700)
    work = root / 'copy'
    work.mkdir()
    for tool, lines in (('mk-fixture', left), ('make-fixture', right)):
        script = root / tool
        script.write_text('#!/bin/sh\ncd "$2" || exit 2\n' + lines + '\n')
        script.chmod(0o700)
    shell = '''set -euo pipefail
MK="$1"; MAKE="$2"; ROOT="$3"; PASS=0; FAIL=0
clean_copy() { rm -f -- "$1/a" "$1/b"; }
''' + function.group(0) + '''
test_b1 "$4" sample
printf 'TOTAL %s %s\n' "$PASS" "$FAIL"
'''
    p = subprocess.run(['/bin/bash', '-c', shell, 'b1', root / 'mk-fixture', root / 'make-fixture', repo, work],
                       cwd=root, env={**env, 'PATH': str(tools)}, capture_output=True, timeout=20)
    assert p.returncode == 0 and expected in p.stdout, p


def no_digest(_cli, root, env, _binary):
    b1(root, env, 'printf left > a', 'printf right > a', b'TOTAL 0 1')


def same_concat(_cli, root, env, _binary):
    b1(root, env, 'printf a > a; printf bc > b', 'printf ab > a; printf c > b', b'TOTAL 0 1', digest=True)


def failed_command(_cli, root, env, _binary):
    b1(root, env, 'exit 2', 'exit 2', b'TOTAL 0 1')


def matching(_cli, root, env, _binary):
    b1(root, env, 'printf same > a; : > b', 'printf same > a; : > b', b'TOTAL 1 0')


CASES = {'b1-missing-digest': no_digest, 'b1-same-concatenation': same_concat,
         'b1-failed-commands': failed_command, 'b1-matching-control': matching}
