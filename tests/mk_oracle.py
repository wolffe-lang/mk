"""Run both make programs over separate fixture directories, without user make flags."""
import os
from pathlib import Path
import subprocess


def pair(root, env, binary, makefile, args=(), files=None, setup=None, extra=None):
    gnu = Path(env['MK_ORACLE'])
    out = []
    controls = {k: v for k, v in env.items()
                if k not in ('MAKE', 'MAKEFLAGS', 'MFLAGS', 'GNUMAKEFLAGS', 'MAKELEVEL', 'MAKEOVERRIDES')}
    for name, tool in (('gnu', gnu), ('wolf', binary)):
        work = root / name
        work.mkdir(parents=True)
        shim = work / 'local-tools'
        shim.mkdir()
        (shim / 'mk').symlink_to(binary)
        (work / 'Makefile').write_text(makefile)
        for fname, text in (files or {}).items():
            (work / fname).write_text(text)
        if setup:
            setup(work)
        run_env = {**controls, 'PATH': f'{shim}:{controls["PATH"]}', 'LC_ALL': 'C', **(extra or {})}
        proc = subprocess.run([tool, '-s', *args], cwd=work, env=run_env,
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        out.append((proc, work))
    return tuple(out)


def equal(root, env, binary, makefile, args=(), files=None, extra=None):
    (g, _), (m, _) = pair(root, env, binary, makefile, args=args, files=files, extra=extra)
    assert g.returncode == 0 and not g.stderr, g
    mine = (m.returncode, m.stdout, m.stderr)
    want = (g.returncode, g.stdout, g.stderr)
    assert mine == want, {'args': args, 'make': want, 'mk': mine}
    return want[1]
