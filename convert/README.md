# pdf to word · convert

**what it does.** turns a PDF into a .docx with real text boxes. saves it next to the PDF. opens it in Pages.

**how to use.**
1. double-click `pdf-to-word.command`.
2. pick one or more PDFs.
3. edit in Pages. export back to PDF from Pages when done.

**first run.** it installs the converter once. needs internet and a few minutes. after that it works offline.

**if it will not open.** right-click the file · Open · Open. macOS asks once.

**if it says python3 is missing.** run this in Terminal once, then try again:
```
xcode-select --install
```

**limits.**
- fonts from the typesetter are not in the .docx. Pages swaps them. line and page breaks can shift.
- scanned PDFs have no text. they are skipped. they need OCR first.
- the `.venv` folder next to the script is the installed converter. leave it there.
