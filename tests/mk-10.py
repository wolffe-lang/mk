import os
from pathlib import Path
from runpy import run_path

pair = run_path(str(Path(__file__).with_name('mk_oracle.py')))['pair']


def timestamp_case(root, env, binary, jobs, newer):
    makefile = 'out: change old equal | order\n\t@printf "%s\\n" "$?" > out\n'
    epoch = 1_700_000_000_000_000_000
    delta = {'change': 900_000 if newer else 100_000, 'old': 20_000,
             'equal': 100_000, 'order': 950_000, 'out': 100_000}

    def setup(work):
        for name, nanos in delta.items():
            path = work / name
            path.write_bytes(b'stale\n')
            wanted = epoch + nanos
            os.utime(path, ns=(wanted, wanted))
            assert path.stat().st_mtime_ns == wanted, (path, path.stat().st_mtime_ns, wanted)

    (g, gp), (m, mp) = pair(root, env, binary, makefile, args=(f'-j{jobs}', 'out'), setup=setup)
    oracle, actual = (gp / 'out').read_bytes(), (mp / 'out').read_bytes()
    assert g.returncode == 0 and oracle == (b'change\n' if newer else b'stale\n'), (g, oracle)
    assert m.returncode == 0 and actual == oracle, (jobs, m, actual, oracle)


def serial(_cli, root, env, binary):
    timestamp_case(root, env, binary, 1, True)


def parallel(_cli, root, env, binary):
    timestamp_case(root, env, binary, 4, True)


def equal_control(_cli, root, env, binary):
    timestamp_case(root, env, binary, 1, False)


CASES = {'mtime-serial-and-newer-list': serial, 'mtime-parallel-and-newer-list': parallel,
         'mtime-equal-older-order-only': equal_control}
