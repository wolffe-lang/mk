#!/usr/bin/env python3
"""Compare two build trees without following symlinks or joining file streams."""
import os
from pathlib import Path
import stat
import sys


def entries(root):
    found = {}
    pending = [root]
    while pending:
        directory = pending.pop()
        with os.scandir(directory) as children:
            for child in children:
                path = Path(child.path)
                kind = stat.S_IFMT(child.stat(follow_symlinks=False).st_mode)
                if kind == stat.S_IFDIR:
                    pending.append(path)
                elif kind not in (stat.S_IFREG, stat.S_IFLNK):
                    raise ValueError(f'unsupported file type: {path.relative_to(root)}')
                found[path.relative_to(root)] = kind
    return found


def compare(left, right):
    a, b = entries(left), entries(right)
    for rel in sorted(a.keys() | b.keys()):
        if a.get(rel) != b.get(rel):
            raise ValueError(f'missing or different entry type: {rel}')
        if a[rel] == stat.S_IFLNK and os.readlink(left / rel) != os.readlink(right / rel):
            raise ValueError(f'different link target: {rel}')
        if a[rel] == stat.S_IFREG:
            with (left / rel).open('rb') as lhs, (right / rel).open('rb') as rhs:
                while True:
                    chunk = lhs.read(65536)
                    if chunk != rhs.read(65536):
                        raise ValueError(f'different file bytes: {rel}')
                    if not chunk:
                        break


if __name__ == '__main__':
    try:
        compare(*map(Path, sys.argv[1:]))
    except (OSError, ValueError) as error:
        print(f'build trees differ: {error}', file=sys.stderr)
        sys.exit(1)
