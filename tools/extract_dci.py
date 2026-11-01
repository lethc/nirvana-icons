#!/usr/bin/env python3
"""Extract DCI v1 archives as ordinary files with safe local links.

The DCI archive layout is documented by Deepin's DDciFile implementation:
https://github.com/linuxdeepin/dtkcore/blob/master/src/dci/ddcifile.cpp
This reader uses Python's standard library. Pillow is optional for recovery.
"""
from __future__ import annotations

import argparse
import io
import json
import os
from pathlib import Path
import posixpath


def read_dci(data: bytes) -> dict[str, tuple[int, bytes | None]]:
    if len(data) < 8 or data[:4] != b'DCI\0' or data[4] != 1:
        raise ValueError('Unsupported DCI header/version')
    nodes = {}
    root_count = int.from_bytes(data[5:8], 'little')

    def walk(start: int, end: int, parent: str, depth: int = 0) -> int:
        if depth > 64:
            raise ValueError('Excessive nesting')
        count = 0
        while start < end:
            if end - start < 72:
                raise ValueError('Truncated entry header')
            kind = data[start]
            name = data[start + 1:start + 64].split(b'\0', 1)[0].decode('utf-8')
            length = int.from_bytes(data[start + 64:start + 72], 'little', signed=True)
            begin = start + 72
            stop = begin + length
            if (not name or name in ('.', '..') or '/' in name or '\\' in name
                    or length < 0 or stop > end):
                raise ValueError('Invalid entry name or payload bounds')
            path = parent + '/' + name
            if path in nodes:
                raise ValueError('Duplicate entry')
            if kind == 2:
                nodes[path] = (kind, None)
                walk(begin, stop, path, depth + 1)
            elif kind in (1, 3):
                nodes[path] = (kind, data[begin:stop])
            else:
                raise ValueError('Unknown entry type')
            start = stop
            count += 1
        return count

    if walk(8, len(data), '') != root_count:
        raise ValueError('Invalid root entry count')
    return nodes


def link_target(path: str, payload: bytes) -> str:
    target = payload.decode('utf-8')
    target = posixpath.normpath(target if target.startswith('/') else
                                posixpath.join(posixpath.dirname(path), target))
    if not target.startswith('/') or target == '/':
        raise ValueError('Invalid link destination')
    return target


def resolve_dci(nodes, path, seen=None):
    seen = set() if seen is None else seen
    if path in seen:
        raise ValueError('Cyclic link')
    seen.add(path)
    kind, payload = nodes[path]
    if kind == 3:
        target = link_target(path, payload)
        if target not in nodes:
            raise ValueError('Missing link target: ' + target)
        return resolve_dci(nodes, target, seen)
    return path, kind, payload


def recover_webp(data: bytes):
    """Recover complete, independently decodable RIFF/WebP chunks only."""
    from PIL import Image
    recovered = []
    offset = 0
    while True:
        pos = data.find(b'RIFF', offset)
        if pos < 0:
            break
        offset = pos + 4
        if data[pos + 8:pos + 12] != b'WEBP':
            continue
        size = int.from_bytes(data[pos + 4:pos + 8], 'little') + 8
        if size < 12 or pos + size > len(data):
            continue
        chunk = data[pos:pos + size]
        try:
            image = Image.open(io.BytesIO(chunk))
            image.load()
        except Exception:
            continue
        recovered.append((pos, chunk))
    if not recovered:
        raise ValueError('No complete decodable WebP payload found')
    return recovered


def extract_dci(source: Path, destination: Path, *, recover: bool = False):
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    data = source.read_bytes()
    try:
        nodes = read_dci(data)
    except ValueError as error:
        if not recover:
            raise
        chunks = recover_webp(data)
        destination.mkdir(parents=True)
        entries = []
        for number, (offset, chunk) in enumerate(chunks, 1):
            name = f'recovered/{number}.webp'
            target = destination / name
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(chunk)
            entries.append({'path': name, 'type': 'file', 'bytes': len(chunk),
                            'source_offset': offset})
        return {'recovered': True, 'reason': str(error), 'entries': entries}

    for path, (kind, payload) in nodes.items():
        if kind == 3:
            resolve_dci(nodes, path)
    destination.mkdir(parents=True)
    for path, (kind, payload) in nodes.items():
        target = destination / path.lstrip('/')
        target.parent.mkdir(parents=True, exist_ok=True)
        if kind == 2:
            target.mkdir(exist_ok=True)
        elif kind == 1:
            target.write_bytes(payload)
    entries = []
    for path, (kind, payload) in nodes.items():
        target = destination / path.lstrip('/')
        entry = {'path': path.lstrip('/'), 'type': {1: 'file', 2: 'directory', 3: 'link'}[kind]}
        if kind == 3:
            relative = os.path.relpath(destination / link_target(path, payload).lstrip('/'),
                                       target.parent)
            target.symlink_to(relative)
            entry['target'] = relative
        elif kind == 1:
            entry['bytes'] = len(payload)
        entries.append(entry)
    for path, (kind, _) in nodes.items():
        target = destination / path.lstrip('/')
        if kind == 3 and not target.exists():
            raise ValueError('Extracted link does not resolve: ' + path)
    return {'recovered': False, 'entries': entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--recover', action='store_true',
                        help='Recover verified WebP payloads if archive metadata is damaged')
    args = parser.parse_args()
    print(json.dumps(extract_dci(args.source, args.destination, recover=args.recover), indent=2))


if __name__ == '__main__':
    main()
