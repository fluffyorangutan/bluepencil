"""the release stamp · VERSION is the one place it is kept.

bluepencil.html opens from disk, and a browser will not read a plain file from disk.
so this tool writes version.js beside it. the page loads version.js with a script tag.

usage
    python3 -B tools/stamp.py           writes version.js from VERSION
    python3 -B tools/stamp.py --check   exits 1 when version.js and VERSION differ

bump VERSION in the release commit, then run this once.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'VERSION')
OUT = os.path.join(ROOT, 'version.js')


def made():
    with open(SRC, encoding='utf-8') as f:
        stamp = f.read().strip()
    if not stamp or '\n' in stamp:
        sys.exit('VERSION · one line · %r' % stamp)
    return ('// made by tools/stamp.py from VERSION, do not edit\n'
            'window.VERSION = %s;\n' % json.dumps(stamp, ensure_ascii=False)), stamp


def main():
    text, stamp = made()
    if '--check' in sys.argv:
        try:
            with open(OUT, encoding='utf-8') as f:
                now = f.read()
        except FileNotFoundError:
            now = ''
        if now != text:
            print('stale · version.js · run python3 -B tools/stamp.py')
            sys.exit(1)
        print('same · version.js · %s' % stamp)
        return
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote · version.js · %s' % stamp)


if __name__ == '__main__':
    main()
