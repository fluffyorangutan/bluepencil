#!/bin/bash
# pdf-to-word · double-click this file. pick a PDF. a .docx appears next to it and opens in Pages.
# you can also run it from Terminal:  ./pdf-to-word.command file1.pdf file2.pdf

HERE="$(cd "$(dirname "$0")" && pwd)"
VENV="$HERE/.venv"

if [ ! -x "$VENV/bin/python" ]; then
  echo "first run · installing the converter. one time only. needs internet."
  python3 -m venv "$VENV" || { echo "python3 is missing. install Apple's command line tools: xcode-select --install"; read -r; exit 1; }
  "$VENV/bin/pip" install -q --upgrade pip
  "$VENV/bin/pip" install -q pdf2docx "PyMuPDF<1.25" || { echo "install failed. check internet and run again."; read -r; exit 1; }
  echo "installed."
fi

if [ $# -eq 0 ]; then
  # no files given · show a file picker
  PICKED=$(osascript \
    -e 'set fs to choose file of type {"pdf"} with prompt "Pick the PDF to turn into Word" with multiple selections allowed' \
    -e 'set out to ""' \
    -e 'repeat with f in fs' \
    -e 'set out to out & POSIX path of f & linefeed' \
    -e 'end repeat' \
    -e 'return out' 2>/dev/null)
  [ -z "$PICKED" ] && exit 0
  set -f; IFS=$'\n'; set -- $PICKED; set +f; unset IFS
fi

"$VENV/bin/python" "$HERE/convert.py" "$@"
STATUS=$?

echo
if [ $STATUS -eq 0 ]; then echo "done. you can close this window."; else echo "something failed. read the lines above."; fi
read -r -t 60
exit $STATUS
